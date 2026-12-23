package axonpush

import (
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"sync"
	"testing"
	"time"
)

type recorded struct {
	Method string
	Path   string
	Query  string
	Header http.Header
	Body   map[string]any
}

type recorder struct {
	mu       sync.Mutex
	requests []recorded
}

func (r *recorder) add(req *http.Request) recorded {
	raw, _ := io.ReadAll(req.Body)
	rec := recorded{Method: req.Method, Path: req.URL.Path, Query: req.URL.RawQuery, Header: req.Header.Clone()}
	if len(raw) > 0 {
		_ = json.Unmarshal(raw, &rec.Body)
	}
	r.mu.Lock()
	r.requests = append(r.requests, rec)
	r.mu.Unlock()
	return rec
}

func (r *recorder) reset() {
	r.mu.Lock()
	r.requests = nil
	r.mu.Unlock()
}

func (r *recorder) all() []recorded {
	r.mu.Lock()
	defer r.mu.Unlock()
	return append([]recorded(nil), r.requests...)
}

// byType lists published events of type t, whether sent alone or in a batch.
func (r *recorder) byType(t EventType) []recorded {
	var out []recorded
	for _, rec := range r.all() {
		for _, body := range eventsIn(rec) {
			if body["eventType"] == string(t) {
				one := rec
				one.Body = body
				out = append(out, one)
			}
		}
	}
	return out
}

func eventsIn(rec recorded) []map[string]any {
	list, ok := rec.Body["events"].([]any)
	if !ok {
		return []map[string]any{rec.Body}
	}
	out := make([]map[string]any, 0, len(list))
	for _, e := range list {
		out = append(out, e.(map[string]any))
	}
	return out
}

// newTestServer serves handler (or a 200 {} responder) and records requests.
func newTestServer(t *testing.T, handler func(w http.ResponseWriter, r *http.Request, rec recorded)) (*httptest.Server, *recorder) {
	t.Helper()
	rec := &recorder{}
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		got := rec.add(r)
		if handler != nil {
			handler(w, r, got)
			return
		}
		w.Header().Set("Content-Type", "application/json")
		_, _ = io.WriteString(w, `{}`)
	}))
	t.Cleanup(srv.Close)
	return srv, rec
}

func noEnv(string) (string, bool) { return "", false }

func testClient(t *testing.T, url string, opts ...Option) (*Client, *[]time.Duration) {
	t.Helper()
	var sleeps []time.Duration
	var mu sync.Mutex
	base := []Option{withLookupEnv(noEnv), WithAPIKey("ak_test_key_0123456789abcdef"), WithBaseURL(url)}
	c, err := New(append(base, opts...)...)
	if err != nil {
		t.Fatal(err)
	}
	c.sleep = func(d time.Duration) <-chan time.Time {
		mu.Lock()
		sleeps = append(sleeps, d)
		mu.Unlock()
		ch := make(chan time.Time, 1)
		ch <- time.Now()
		return ch
	}
	return c, &sleeps
}

func readFixture(t *testing.T, name string, v any) {
	t.Helper()
	raw, err := readContract("fixtures/" + name)
	if err != nil {
		t.Fatal(err)
	}
	if err := json.Unmarshal(raw, v); err != nil {
		t.Fatal(err)
	}
}
