package axonpush

import (
	"context"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"strings"
	"sync/atomic"
	"testing"
	"time"
)

func TestRetriesFollowLadder(t *testing.T) {
	var calls atomic.Int32
	srv, _ := newTestServer(t, func(w http.ResponseWriter, r *http.Request, _ recorded) {
		if calls.Add(1) < 4 {
			w.WriteHeader(http.StatusServiceUnavailable)
			return
		}
		_, _ = io.WriteString(w, `{"apps":[{"appId":"a1","name":"one"}]}`)
	})
	c, sleeps := testClient(t, srv.URL, WithMaxRetries(5))
	apps, err := c.Apps.List(context.Background())
	if err != nil {
		t.Fatal(err)
	}
	if len(apps) != 1 || apps[0].Name != "one" {
		t.Fatalf("apps = %+v", apps)
	}
	want := []time.Duration{250 * time.Millisecond, 500 * time.Millisecond, time.Second}
	if len(*sleeps) != len(want) {
		t.Fatalf("sleeps %v", *sleeps)
	}
	for i := range want {
		if (*sleeps)[i] != want[i] {
			t.Errorf("sleep %d = %v, want %v", i, (*sleeps)[i], want[i])
		}
	}
}

func TestRetryLadderClampsAndStops(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusBadGateway)
	})
	c, sleeps := testClient(t, srv.URL, WithMaxRetries(7))
	_, err := c.Apps.List(context.Background())
	if !errors.Is(err, ErrServer) {
		t.Fatalf("err = %v", err)
	}
	if n := len(rec.all()); n != 8 {
		t.Fatalf("attempts = %d, want 8", n)
	}
	if last := (*sleeps)[len(*sleeps)-1]; last != 4*time.Second {
		t.Errorf("ladder should clamp to 4s, got %v", last)
	}
}

func TestRetryAfterHonoured(t *testing.T) {
	var calls atomic.Int32
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		if calls.Add(1) == 1 {
			w.Header().Set("Retry-After", "2")
			w.WriteHeader(http.StatusTooManyRequests)
			return
		}
		_, _ = io.WriteString(w, `{}`)
	})
	c, sleeps := testClient(t, srv.URL)
	if _, err := c.Capabilities.Get(context.Background()); err != nil {
		t.Fatal(err)
	}
	if len(*sleeps) != 1 || (*sleeps)[0] != 2*time.Second {
		t.Fatalf("sleeps %v", *sleeps)
	}
}

func TestNonIdempotentWritesAreNotRetried(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusServiceUnavailable)
	})
	c, _ := testClient(t, srv.URL)
	_, err := c.Apps.Create(context.Background(), &CreateAppInputBody{Name: "x"})
	if !errors.Is(err, ErrServer) || len(rec.all()) != 1 {
		t.Fatalf("err=%v attempts=%d", err, len(rec.all()))
	}
}

func TestPublishIsRetriedWithStableDedupKey(t *testing.T) {
	var calls atomic.Int32
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		if calls.Add(1) == 1 {
			w.WriteHeader(http.StatusInternalServerError)
			return
		}
		_, _ = io.WriteString(w, `{"identifier":"x","queued":true}`)
	})
	c, _ := testClient(t, srv.URL)
	if _, err := c.Events.Publish(context.Background(), PublishParams{Identifier: "x"}); err != nil {
		t.Fatal(err)
	}
	all := rec.all()
	if len(all) != 2 || all[0].Body["dedupKey"] != all[1].Body["dedupKey"] || all[0].Body["dedupKey"] == "" {
		t.Fatalf("retries must reuse the dedup key: %+v", all)
	}
}

func TestObservationsRetryOnlyWithSourceIDs(t *testing.T) {
	if observationsRetrySafe(&WorkspaceIngestInputBody{Observations: []ActivityObservation{{SourceEventID: ""}}}) {
		t.Error("missing source_event_id must not be retried")
	}
	if !observationsRetrySafe(&WorkspaceIngestInputBody{Observations: []ActivityObservation{{SourceEventID: "a"}}}) {
		t.Error("stable ids are retry safe")
	}
}

func TestRedirectsAreNotFollowed(t *testing.T) {
	var leaked atomic.Int32
	target := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		leaked.Add(1)
		if r.Header.Get("x-axonpush-api-key") != "" || r.Header.Get("X-Public-Token") != "" {
			t.Error("credential forwarded to redirect target")
		}
	}))
	defer target.Close()
	srv, _ := newTestServer(t, func(w http.ResponseWriter, r *http.Request, _ recorded) {
		http.Redirect(w, r, target.URL+"/apps", http.StatusTemporaryRedirect)
	})
	for _, hc := range []*http.Client{nil, {Timeout: time.Second}} {
		opts := []Option{}
		if hc != nil {
			opts = append(opts, WithHTTPClient(hc))
		}
		c, _ := testClient(t, srv.URL, opts...)
		_, err := c.Apps.List(context.Background())
		var apiErr *Error
		if !errors.As(err, &apiErr) || !errors.Is(err, ErrRedirect) || apiErr.Location != target.URL+"/apps" {
			t.Fatalf("err = %v", err)
		}
		if apiErr.Retryable() {
			t.Error("redirects are not retryable")
		}
	}
	if leaked.Load() != 0 {
		t.Fatalf("redirect target was called %d times", leaked.Load())
	}
}

func TestProblemDetailsMapping(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.Header().Set("Content-Type", "application/problem+json")
		w.Header().Set("X-Request-Id", "req_1")
		w.WriteHeader(http.StatusUnprocessableEntity)
		_, _ = io.WriteString(w, `{"title":"Unprocessable Entity","status":422,"detail":"validation failed","errors":[{"location":"body.name","message":"expected length >= 1"}]}`)
	})
	c, _ := testClient(t, srv.URL)
	_, err := c.Apps.Create(context.Background(), &CreateAppInputBody{})
	var e *Error
	if !errors.As(err, &e) || !errors.Is(err, ErrValidation) {
		t.Fatalf("err = %v", err)
	}
	if e.Message != "validation failed" || e.RequestID != "req_1" || len(e.Errors) != 1 || e.Errors[0].Location != "body.name" || e.Operation != "apps.create" {
		t.Fatalf("error = %+v", e)
	}
	if !strings.Contains(e.Error(), "422") {
		t.Errorf("Error() = %s", e.Error())
	}
}

func TestLegacyEnvelopeMapping(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusForbidden)
		_, _ = io.WriteString(w, `{"code":"scope_missing","message":["needs","apps:manage"],"hint":"mint a key","requestId":"r9"}`)
	})
	c, _ := testClient(t, srv.URL)
	_, err := c.Apps.Delete(context.Background(), "a1")
	var e *Error
	if !errors.As(err, &e) || !errors.Is(err, ErrForbidden) || e.Code != "scope_missing" || e.Hint != "mint a key" || e.RequestID != "r9" || e.Message != "needs; apps:manage" {
		t.Fatalf("err = %+v", e)
	}
}

func TestConnectionErrorsAndFailOpen(t *testing.T) {
	srv := httptest.NewServer(http.NotFoundHandler())
	url := srv.URL
	srv.Close()

	c, sleeps := testClient(t, url)
	out, err := c.Events.Publish(context.Background(), PublishParams{Identifier: "x"})
	if err != nil || out != nil {
		t.Fatalf("fail-open publish returned %v, %v", out, err)
	}
	if len(*sleeps) != 3 {
		t.Errorf("publish should be retried 3 times, slept %v", *sleeps)
	}
	if _, err := c.Apps.List(context.Background()); !errors.Is(err, ErrConnection) {
		t.Fatalf("management calls never fail open: %v", err)
	}

	closed, _ := testClient(t, url, WithFailOpen(false), WithMaxRetries(0))
	if _, err := closed.Events.Publish(context.Background(), PublishParams{Identifier: "x"}); !errors.Is(err, ErrConnection) || !IsRetryable(err) {
		t.Fatalf("fail-closed publish err = %v", err)
	}
}

func TestFailOpenDoesNotSwallowAuthErrors(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusUnauthorized)
	})
	c, _ := testClient(t, srv.URL)
	if _, err := c.Events.Publish(context.Background(), PublishParams{Identifier: "x"}); !errors.Is(err, ErrAuthentication) {
		t.Fatalf("err = %v", err)
	}
}

func TestTimeoutBudgetCoversRetries(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, r *http.Request, _ recorded) {
		select {
		case <-time.After(2 * time.Second):
		case <-r.Context().Done():
		}
	})
	c, err := New(withLookupEnv(noEnv), WithAPIKey("ak_x"), WithBaseURL(srv.URL), WithTimeout(100*time.Millisecond))
	if err != nil {
		t.Fatal(err)
	}
	start := time.Now()
	_, err = c.Apps.List(context.Background())
	if !errors.Is(err, ErrConnection) {
		t.Fatalf("err = %v", err)
	}
	if time.Since(start) > time.Second {
		t.Fatalf("timeout not enforced: %v", time.Since(start))
	}
}

func TestCallerCancellation(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, r *http.Request, _ recorded) {
		<-r.Context().Done()
	})
	c, _ := testClient(t, srv.URL)
	ctx, cancel := context.WithCancel(context.Background())
	go func() { time.Sleep(20 * time.Millisecond); cancel() }()
	if _, err := c.Events.Publish(ctx, PublishParams{Identifier: "x"}); !errors.Is(err, context.Canceled) {
		t.Fatalf("err = %v", err)
	}
}

func TestMissingAPIKey(t *testing.T) {
	c, err := New(withLookupEnv(noEnv))
	if err != nil {
		t.Fatal(err)
	}
	if _, err := c.Apps.List(context.Background()); !errors.Is(err, ErrMissingAPIKey) || !errors.Is(err, ErrAuthentication) {
		t.Fatalf("err = %v", err)
	}
}

func TestQueryAndPathEncoding(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		_, _ = io.WriteString(w, `{"traceId":"t","hasMore":false}`)
	})
	c, _ := testClient(t, srv.URL+"/api/")
	_, err := c.Traces.List(context.Background(), &TracesListParams{Limit: 5, ErrorsOnly: Ptr(false), Model: []string{"gpt", "claude"}, Q: "a b"})
	if err != nil {
		t.Fatal(err)
	}
	if _, err := c.Traces.Get(context.Background(), "a/b c", nil); err != nil {
		t.Fatal(err)
	}
	all := rec.all()
	if all[0].Path != "/api/traces" || all[0].Query != "errorsOnly=false&limit=5&model=gpt%2Cclaude&q=a+b" {
		t.Errorf("list request %s?%s", all[0].Path, all[0].Query)
	}
	if all[1].Path != "/api/traces/a/b c" {
		t.Errorf("get path %q", all[1].Path)
	}
}

func TestUserAgentAndEnvironmentOverride(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL, WithEnvironment("prod"), WithUserAgent("myapp/1"))
	if _, err := c.Events.Publish(context.Background(), PublishParams{Identifier: "x", Environment: "staging"}); err != nil {
		t.Fatal(err)
	}
	h := rec.all()[0].Header
	if h.Get("X-Axonpush-Environment") != "staging" {
		t.Errorf("environment header %q", h.Get("X-Axonpush-Environment"))
	}
	if h.Get("User-Agent") != "axonpush-go/"+Version+" myapp/1" {
		t.Errorf("user agent %q", h.Get("User-Agent"))
	}
	if h.Get("x-tenant-id") != "" {
		t.Error("tenant id is optional and must not be sent unless configured")
	}
}
