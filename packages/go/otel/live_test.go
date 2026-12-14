//go:build live

package axonpushotel

import (
	"context"
	"os"
	"testing"
	"time"

	axonpush "github.com/axonpush/sdks/packages/go"
	sdktrace "go.opentelemetry.io/otel/sdk/trace"
)

// AXONPUSH_API_KEY=... AXONPUSH_BASE_URL=http://localhost:8080 go test -tags live -run Live -v
func TestLiveOTLP(t *testing.T) {
	if os.Getenv("AXONPUSH_API_KEY") == "" {
		t.Skip("AXONPUSH_API_KEY not set")
	}
	ctx, cancel := context.WithTimeout(context.Background(), time.Minute)
	defer cancel()
	client, err := axonpush.New(axonpush.WithTraceSource(TraceSource), axonpush.WithFailOpen(false))
	if err != nil {
		t.Fatal(err)
	}
	tel, err := Install(ctx, Config{Client: client, TracerProvider: sdktrace.NewTracerProvider()})
	if err != nil {
		t.Fatal(err)
	}
	sctx, span := StartGenAISpan(ctx, tel.Tracer(""), GenAISpan{Operation: "chat", RequestModel: "gpt-5-mini", Provider: "openai", AgentName: "go-otel-live"})
	RecordContent(span, Content{InputMessages: []map[string]string{{"role": "user", "content": "hello from go"}}})
	RecordResponse(span, Response{InputTokens: 3, OutputTokens: 4})
	if _, err := client.Events.Publish(sctx, axonpush.PublishParams{Identifier: "go.otel.live"}); err != nil {
		t.Fatal(err)
	}
	span.End()
	if err := tel.Shutdown(ctx); err != nil {
		t.Fatalf("export: %v", err)
	}
	traceID := span.SpanContext().TraceID().String()
	for i := 0; i < 30; i++ {
		page, err := client.Traces.Get(ctx, traceID, nil)
		if err == nil && page != nil && len(page.Spans) >= 2 {
			for _, s := range page.Spans {
				t.Logf("span %s %s tokens=%v", s.EventType, s.OperationName, deref(s.InputTokens))
			}
			return
		}
		time.Sleep(time.Second)
	}
	t.Fatalf("OTLP span and event not found in trace %s", traceID)
}

func deref(p *int64) int64 {
	if p == nil {
		return 0
	}
	return *p
}
