package axonpushotel

import (
	"compress/gzip"
	"context"
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"sync"
	"sync/atomic"
	"testing"

	axonpush "github.com/axonpush/sdks/packages/go"
	"go.opentelemetry.io/otel"
	sdktrace "go.opentelemetry.io/otel/sdk/trace"
	collectortrace "go.opentelemetry.io/proto/otlp/collector/trace/v1"
	commonpb "go.opentelemetry.io/proto/otlp/common/v1"
	tracepb "go.opentelemetry.io/proto/otlp/trace/v1"
	"google.golang.org/protobuf/proto"
)

type capture struct {
	mu      sync.Mutex
	headers []http.Header
	spans   []*tracepb.Span
	events  []map[string]any
}

func newCollector(t *testing.T) (*httptest.Server, *capture) {
	t.Helper()
	c := &capture{}
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		c.mu.Lock()
		defer c.mu.Unlock()
		switch r.URL.Path {
		case "/v1/traces":
			c.headers = append(c.headers, r.Header.Clone())
			var body io.Reader = r.Body
			if r.Header.Get("Content-Encoding") == "gzip" {
				gz, err := gzip.NewReader(r.Body)
				if err != nil {
					t.Error(err)
					return
				}
				body = gz
			}
			raw, _ := io.ReadAll(body)
			var req collectortrace.ExportTraceServiceRequest
			if err := proto.Unmarshal(raw, &req); err != nil {
				t.Error(err)
				return
			}
			for _, rs := range req.ResourceSpans {
				for _, ss := range rs.ScopeSpans {
					c.spans = append(c.spans, ss.Spans...)
				}
			}
			w.Header().Set("Content-Type", "application/x-protobuf")
		case "/event":
			var m map[string]any
			_ = json.NewDecoder(r.Body).Decode(&m)
			c.events = append(c.events, m)
			_, _ = io.WriteString(w, `{}`)
		}
	}))
	t.Cleanup(srv.Close)
	return srv, c
}

func attrs(s *tracepb.Span) map[string]*commonpb.AnyValue {
	out := map[string]*commonpb.AnyValue{}
	for _, kv := range s.Attributes {
		out[kv.Key] = kv.Value
	}
	return out
}

func TestExportGenAISpan(t *testing.T) {
	srv, got := newCollector(t)
	client, err := axonpush.New(axonpush.WithoutEnvironmentVariables(), axonpush.WithAPIKey("ak_test"), axonpush.WithBaseURL(srv.URL),
		axonpush.WithChannelID("ch_1"), axonpush.WithEnvironment("prod"), axonpush.WithTraceSource(TraceSource))
	if err != nil {
		t.Fatal(err)
	}
	tp := sdktrace.NewTracerProvider()
	tel, err := Install(context.Background(), Config{Client: client, TracerProvider: tp})
	if err != nil {
		t.Fatal(err)
	}
	ctx, err := axonpush.WithRequestContext(context.Background(), axonpush.RequestContext{WorkspaceID: "ws", Environment: "prod", Subjects: map[string]string{"user": "u1"}})
	if err != nil {
		t.Fatal(err)
	}
	ctx, span := StartGenAISpan(ctx, tel.Tracer(""), GenAISpan{Operation: "chat", RequestModel: "gpt-5", Provider: "openai", AgentName: "support"})
	RecordResponse(span, Response{ResponseModel: "gpt-5-2026", FinishReasons: []string{"stop"}, InputTokens: 10, OutputTokens: 20, CacheReadTokens: 4})
	RecordContent(span, Content{
		InputMessages:      []map[string]string{{"role": "user", "content": "my card is 4111 and token Bearer abc.def"}},
		SystemInstructions: "be kind",
		ToolCallArguments:  map[string]any{"city": "Leeds", "api_key": "sk-live", "ssn": "1"},
	}, "ssn")
	if _, err := client.Events.Publish(ctx, axonpush.PublishParams{Identifier: "inside"}); err != nil {
		t.Fatal(err)
	}
	span.End()
	if err := tel.Flush(context.Background()); err != nil {
		t.Fatal(err)
	}
	if err := tel.Shutdown(context.Background()); err != nil {
		t.Fatal(err)
	}

	got.mu.Lock()
	defer got.mu.Unlock()
	if len(got.spans) != 1 || len(got.headers) == 0 {
		t.Fatalf("spans %d", len(got.spans))
	}
	h := got.headers[0]
	if h.Get("x-axonpush-api-key") != "ak_test" || h.Get("X-Axonpush-Channel") != "ch_1" || h.Get("Content-Encoding") != "gzip" || h.Get("Content-Type") != "application/x-protobuf" {
		t.Errorf("headers %v", h)
	}
	s := got.spans[0]
	a := attrs(s)
	if s.Name != "chat gpt-5" || s.Kind != tracepb.Span_SPAN_KIND_CLIENT {
		t.Errorf("span %s %v", s.Name, s.Kind)
	}
	checks := map[string]string{
		"gen_ai.operation.name":      "chat",
		"gen_ai.request.model":       "gpt-5",
		"gen_ai.provider.name":       "openai",
		"gen_ai.agent.name":          "support",
		"gen_ai.response.model":      "gpt-5-2026",
		"gen_ai.input.messages":      `[{"content":"my card is 4111 and token [REDACTED]","role":"user"}]`,
		"gen_ai.system_instructions": "be kind",
		"gen_ai.tool.call.arguments": `{"api_key":"[REDACTED]","city":"Leeds","ssn":"[REDACTED]"}`,
		"axonpush.workspace_id":      "ws",
		"user.id":                    "u1",
		"axonpush.subject.user":      "u1",
	}
	for k, want := range checks {
		if a[k] == nil || a[k].GetStringValue() != want {
			t.Errorf("%s = %v, want %q", k, a[k], want)
		}
	}
	if a["gen_ai.usage.input_tokens"].GetIntValue() != 10 || a["gen_ai.usage.cache_read.input_tokens"].GetIntValue() != 4 {
		t.Errorf("usage %v", a)
	}
	if len(got.events) != 1 {
		t.Fatalf("events %d", len(got.events))
	}
	ev := got.events[0]
	traceID := hexOf(s.TraceId)
	if ev["traceId"] != traceID || ev["parentSpanId"] != hexOf(s.SpanId) {
		t.Errorf("event must join the OTel span: %v (trace %s)", ev, traceID)
	}
}

func hexOf(b []byte) string {
	const digits = "0123456789abcdef"
	out := make([]byte, len(b)*2)
	for i, v := range b {
		out[i*2], out[i*2+1] = digits[v>>4], digits[v&0xf]
	}
	return string(out)
}

func TestExporterDoesNotFollowRedirects(t *testing.T) {
	var leaked atomic.Int32
	target := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { leaked.Add(1) }))
	defer target.Close()
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		http.Redirect(w, r, target.URL+"/v1/traces", http.StatusTemporaryRedirect)
	}))
	defer srv.Close()
	tp := sdktrace.NewTracerProvider()
	tel, err := Install(context.Background(), Config{BaseURL: srv.URL, APIKey: "ak_test", TracerProvider: tp})
	if err != nil {
		t.Fatal(err)
	}
	_, span := tel.Tracer("t").Start(context.Background(), "op")
	span.End()
	_ = tel.Flush(context.Background())
	_ = tel.Shutdown(context.Background())
	if leaked.Load() != 0 {
		t.Fatal("exporter followed a redirect with credentials")
	}
}

func TestInstallRequiresAPIKey(t *testing.T) {
	t.Setenv("AXONPUSH_API_KEY", "")
	if _, err := Install(context.Background(), Config{BaseURL: "http://localhost"}); err == nil {
		t.Fatal("expected an error")
	}
}

func TestTraceSourceWithoutSpan(t *testing.T) {
	if _, ok := TraceSource(context.Background()); ok {
		t.Fatal("no span in context")
	}
}

func TestInstallCreatesGlobalProvider(t *testing.T) {
	srv, got := newCollector(t)
	tel, err := Install(context.Background(), Config{BaseURL: srv.URL, APIKey: "ak_test", ServiceName: "svc", Environment: "prod"})
	if err != nil {
		t.Fatal(err)
	}
	if otel.GetTracerProvider() != tel.Provider {
		t.Fatal("a new provider is registered globally")
	}
	_, span := otel.Tracer("x").Start(context.Background(), "work")
	span.End()
	if err := tel.Shutdown(context.Background()); err != nil {
		t.Fatal(err)
	}
	got.mu.Lock()
	defer got.mu.Unlock()
	if len(got.spans) != 1 || got.headers[0].Get("X-Axonpush-Environment") != "prod" {
		t.Fatalf("spans %d headers %v", len(got.spans), got.headers)
	}
}
