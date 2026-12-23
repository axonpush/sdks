package axonpush

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"log/slog"
	"net/http"
	"strings"
	"sync"
	"testing"
	"time"
)

// batchServer answers POST /events/batch with the status decide returns for
// each event body.
func batchServer(t *testing.T, decide func(body string) string) (*Client, *recorder) {
	t.Helper()
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, got recorded) {
		type result struct {
			Index     int    `json:"index"`
			Status    string `json:"status"`
			ErrorCode string `json:"errorCode,omitempty"`
		}
		var out struct {
			Results []result `json:"results"`
		}
		for i, e := range eventsIn(got) {
			s := decide(e["payload"].(map[string]any)["body"].(string))
			r := result{Index: i, Status: s}
			if s != "accepted" {
				r.ErrorCode = "code_" + s
			}
			out.Results = append(out.Results, r)
		}
		w.WriteHeader(http.StatusAccepted)
		_ = json.NewEncoder(w).Encode(out)
	})
	c, _ := testClient(t, srv.URL)
	return c, rec
}

func bodies(rec recorded) []string {
	var out []string
	for _, e := range eventsIn(rec) {
		out = append(out, e["payload"].(map[string]any)["body"].(string))
	}
	return out
}

func TestLogHandlerSendsBatches(t *testing.T) {
	c, rec := batchServer(t, func(string) string { return "accepted" })
	h := NewLogHandler(c, &LogHandlerOptions{FlushInterval: time.Minute})
	log := slog.New(h)
	for i := range 120 {
		log.Info(fmt.Sprintf("line %d", i))
	}
	start := time.Now()
	if err := h.Flush(context.Background()); err != nil {
		t.Fatal(err)
	}
	if d := time.Since(start); d > 5*time.Second {
		t.Errorf("Flush waited %v for the linger interval", d)
	}
	seen := 0
	for _, r := range rec.all() {
		if r.Path != "/events/batch" {
			t.Fatalf("sent to %s", r.Path)
		}
		events := eventsIn(r)
		if len(events) > maxBatchEvents {
			t.Errorf("batch of %d", len(events))
		}
		for _, e := range events {
			if e["dedupKey"] == "" || e["dedupKey"] == nil {
				t.Error("batched event has no dedup key")
			}
			if got := e["payload"].(map[string]any)["body"]; got != fmt.Sprintf("line %d", seen) {
				t.Errorf("event %d is %v", seen, got)
			}
			seen++
		}
	}
	if seen != 120 || len(rec.all()) > 4 {
		t.Errorf("sent %d events in %d requests", seen, len(rec.all()))
	}
	if h.Failed() != 0 || h.Dropped() != 0 {
		t.Errorf("failed %d, dropped %d", h.Failed(), h.Dropped())
	}
	_ = h.Close(context.Background())
}

func TestLogHandlerSendsAfterTheFlushInterval(t *testing.T) {
	c, rec := batchServer(t, func(string) string { return "accepted" })
	h := NewLogHandler(c, &LogHandlerOptions{FlushInterval: 10 * time.Millisecond})
	defer h.Close(context.Background())
	slog.New(h).Info("alone")
	for deadline := time.Now().Add(5 * time.Second); len(rec.all()) == 0; {
		if time.Now().After(deadline) {
			t.Fatal("a lone record was never sent")
		}
		time.Sleep(5 * time.Millisecond)
	}
}

func TestBatchRetriesOnlyRetryableEvents(t *testing.T) {
	var mu sync.Mutex
	tries := map[string]int{}
	c, rec := batchServer(t, func(body string) string {
		mu.Lock()
		defer mu.Unlock()
		tries[body]++
		switch {
		case body == "bad":
			return "rejected"
		case body == "flaky" && tries[body] < 3, body == "down":
			return "retryable"
		}
		return "accepted"
	})
	h := NewLogHandler(c, &LogHandlerOptions{FlushInterval: time.Minute})
	log := slog.New(h)
	for _, b := range []string{"good", "bad", "flaky", "down"} {
		log.Info(b)
	}
	if err := h.Close(context.Background()); err != nil {
		t.Fatal(err)
	}
	if tries["good"] != 1 || tries["bad"] != 1 || tries["flaky"] != 3 || tries["down"] != 1+defaultMaxRetries {
		t.Errorf("tries %v", tries)
	}
	if h.Failed() != 2 || h.Dropped() != 0 {
		t.Errorf("failed %d, dropped %d", h.Failed(), h.Dropped())
	}
	if last := rec.all()[len(rec.all())-1]; len(bodies(last)) != 1 {
		t.Errorf("last retry carried %v", bodies(last))
	}
}

func TestRefusedBatchIsSplit(t *testing.T) {
	var mu sync.Mutex
	stored := map[string]bool{}
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, got recorded) {
		mu.Lock()
		defer mu.Unlock()
		list := bodies(got)
		for _, b := range list {
			if b == "poison" {
				w.WriteHeader(http.StatusUnprocessableEntity)
				_, _ = io.WriteString(w, `{"detail":"validation failed"}`)
				return
			}
		}
		for _, b := range list {
			stored[b] = true
		}
		_, _ = io.WriteString(w, `{}`)
	})
	c, _ := testClient(t, srv.URL)
	h := NewLogHandler(c, &LogHandlerOptions{FlushInterval: time.Minute})
	log := slog.New(h)
	for i := range 9 {
		log.Info(fmt.Sprint(i))
	}
	log.Info("poison")
	if err := h.Close(context.Background()); err != nil {
		t.Fatal(err)
	}
	if len(stored) != 9 || h.Failed() != 1 {
		t.Errorf("stored %d, failed %d", len(stored), h.Failed())
	}
}

func TestBatchesRespectTheByteLimitAndEnvironment(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	h := NewLogHandler(c, &LogHandlerOptions{FlushInterval: time.Minute})
	log := slog.New(h)
	for range 5 {
		log.Info(strings.Repeat("x", 300<<10))
	}
	staging, err := WithRequestContext(context.Background(), RequestContext{WorkspaceID: "ws", Environment: "staging"})
	if err != nil {
		t.Fatal(err)
	}
	log.InfoContext(staging, "elsewhere")
	if err := h.Close(context.Background()); err != nil {
		t.Fatal(err)
	}
	total := 0
	for _, r := range rec.all() {
		raw, _ := json.Marshal(r.Body)
		if len(raw) > 1<<20 {
			t.Errorf("request of %d bytes", len(raw))
		}
		list := bodies(r)
		total += len(list)
		if list[0] == "elsewhere" != (r.Header.Get("X-Axonpush-Environment") == "staging") {
			t.Errorf("environment header %q for %d events", r.Header.Get("X-Axonpush-Environment"), len(list))
		}
	}
	if total != 6 {
		t.Errorf("sent %d events", total)
	}
}

func TestOutageIsCountedAndReported(t *testing.T) {
	var out strings.Builder
	c, _ := testClient(t, "http://127.0.0.1:1", WithLogger(slog.New(slog.NewTextHandler(&out, nil))))
	h := NewLogHandler(c, nil)
	for range 60 {
		slog.New(h).Info("lost")
	}
	if err := h.Close(context.Background()); err != nil {
		t.Fatal(err)
	}
	if h.Failed() != 60 {
		t.Errorf("failed %d", h.Failed())
	}
	if n := strings.Count(out.String(), "log records lost"); n != 1 {
		t.Errorf("reported %d times:\n%s", n, out.String())
	}
}

func TestCloseIsBoundedWhenTheServerHangs(t *testing.T) {
	release := make(chan struct{})
	srv, _ := newTestServer(t, func(http.ResponseWriter, *http.Request, recorded) { <-release })
	t.Cleanup(func() { close(release) })
	c, _ := testClient(t, srv.URL)
	h := NewLogHandler(c, &LogHandlerOptions{ShutdownTimeout: 100 * time.Millisecond, FlushInterval: time.Millisecond})
	for range 70 {
		slog.New(h).Info("stuck")
	}
	start := time.Now()
	if err := h.Flush(context.Background()); !errors.Is(err, context.DeadlineExceeded) {
		t.Errorf("Flush returned %v", err)
	}
	if err := h.Close(context.Background()); !errors.Is(err, context.DeadlineExceeded) {
		t.Errorf("Close returned %v", err)
	}
	if d := time.Since(start); d > 2*time.Second {
		t.Errorf("shutdown took %v", d)
	}
	if h.Dropped() != 70 || h.Failed() != 0 {
		t.Errorf("dropped %d, failed %d", h.Dropped(), h.Failed())
	}
	slog.New(h).Info("late")
	if err := h.Handle(context.Background(), slog.NewRecord(time.Now(), slog.LevelInfo, "late", 0)); err != nil || h.Dropped() != 71 {
		t.Errorf("record after Close: %v, dropped %d", err, h.Dropped())
	}
}

func TestErrorTextIncludesFieldErrors(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusUnprocessableEntity)
		_, _ = io.WriteString(w, `{"detail":"validation failed","errors":[{"location":"body.name","message":"expected length >= 1","value":"s3cret"},{"message":"bad"}]}`)
	})
	c, _ := testClient(t, srv.URL)
	_, err := c.Apps.Get(context.Background(), "app")
	const want = "axonpush apps.get: 422: validation failed: body.name: expected length >= 1; bad"
	if err == nil || err.Error() != want {
		t.Errorf("got  %v\nwant %s", err, want)
	}
}

func TestAnySuccessStatusIsDecoded(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusAccepted)
		_, _ = io.WriteString(w, `{"receipts":[{"id":"r1"}],"dropCount":2}`)
	})
	c, _ := testClient(t, srv.URL)
	out, err := c.Observations.Accept(context.Background(), "ws", &WorkspaceIngestInputBody{})
	if err != nil || out == nil || len(out.Receipts) != 1 || out.DropCount == nil || *out.DropCount != 2 {
		t.Errorf("202 decoded as %+v, %v", out, err)
	}
}
