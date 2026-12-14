package axonpushotel_test

import (
	"context"
	"log"

	axonpush "github.com/axonpush/sdks/packages/go"
	axonpushotel "github.com/axonpush/sdks/packages/go/otel"
)

func Example() {
	ctx := context.Background()
	client, err := axonpush.New(axonpush.WithTraceSource(axonpushotel.TraceSource))
	if err != nil {
		log.Fatal(err)
	}
	tel, err := axonpushotel.Install(ctx, axonpushotel.Config{Client: client, ServiceName: "support-agent"})
	if err != nil {
		log.Fatal(err)
	}
	defer tel.Shutdown(ctx)

	ctx, span := axonpushotel.StartGenAISpan(ctx, tel.Tracer(""), axonpushotel.GenAISpan{
		Operation: "chat", RequestModel: "gpt-5", Provider: "openai",
	})
	axonpushotel.RecordContent(span, axonpushotel.Content{
		InputMessages: []map[string]string{{"role": "user", "content": "Where is my refund?"}},
	}, client.RedactKeys()...)
	axonpushotel.RecordResponse(span, axonpushotel.Response{InputTokens: 12, OutputTokens: 40})
	span.End()

	// Events published with ctx join the span's trace.
	_, _ = client.Events.Publish(ctx, axonpush.PublishParams{Identifier: "refund.checked"})
}
