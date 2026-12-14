package axonpush_test

import (
	"context"
	"errors"
	"fmt"
	"log"
	"log/slog"
	"os"
	"time"

	axonpush "github.com/axonpush/sdks/packages/go"
)

func Example() {
	client, err := axonpush.New(axonpush.WithAPIKey("ak_..."), axonpush.WithEnvironment("production"))
	if err != nil {
		log.Fatal(err)
	}
	_, err = client.Events.Publish(context.Background(), axonpush.PublishParams{
		Identifier: "order.refunded",
		AgentName:  "support",
		Payload:    map[string]any{"order": "o_42", "amount": 19.99},
	})
	if err != nil {
		log.Print(err)
	}
}

func ExampleAgents_Run() {
	client, _ := axonpush.New()
	ctx := context.Background()
	err := client.Agents.Run(ctx, "support", func(ctx context.Context, run *axonpush.AgentRun) error {
		start := time.Now()
		reply := "Your refund is on its way."
		run.ModelCall(ctx, axonpush.ModelCall{
			Model:          "gpt-5",
			Provider:       "openai",
			InputTokens:    120,
			OutputTokens:   18,
			InputMessages:  []map[string]string{{"role": "user", "content": "Where is my refund?"}},
			OutputMessages: []map[string]string{{"role": "assistant", "content": reply}},
			StartedAt:      start,
			Duration:       time.Since(start),
		})
		order, err := axonpush.RunTool(ctx, run, "lookup_order", map[string]any{"id": "o_42"},
			func(ctx context.Context) (string, error) { return "shipped", nil })
		if err != nil {
			return err
		}
		run.SetOutput(reply + " Order is " + order + ".")
		return nil
	}, axonpush.WithInput("Where is my refund?"))
	if err != nil {
		log.Print(err)
	}
}

func ExampleNewLogHandler() {
	client, _ := axonpush.New()
	handler := axonpush.NewLogHandler(client, &axonpush.LogHandlerOptions{
		Next: slog.NewTextHandler(os.Stderr, nil),
	})
	defer handler.Close(context.Background())
	logger := slog.New(handler)
	logger.InfoContext(context.Background(), "refund issued", "order", "o_42")
}

func ExampleError() {
	client, _ := axonpush.New()
	_, err := client.Apps.Get(context.Background(), "app_missing")
	var apiErr *axonpush.Error
	switch {
	case errors.Is(err, axonpush.ErrNotFound):
		fmt.Println("no such app")
	case errors.As(err, &apiErr):
		fmt.Println(apiErr.StatusCode, apiErr.Message, apiErr.RequestID)
	}
}

func ExampleTracesService_AllSpans() {
	client, _ := axonpush.New()
	for span, err := range client.Traces.AllSpans(context.Background(), "4bf92f3577b34da6a3ce929d0e0e4736", nil) {
		if err != nil {
			log.Print(err)
			break
		}
		fmt.Println(span.EventType, span.OperationName)
	}
}

func ExampleClient_Observe() {
	client, _ := axonpush.New()
	ctx, err := axonpush.WithRequestContext(context.Background(), axonpush.RequestContext{
		WorkspaceID: "ws_1",
		Environment: "production",
		Subjects:    map[string]string{"user": "u_7"},
	})
	if err != nil {
		log.Fatal(err)
	}
	_, err = client.Observe(ctx, "ws_1", axonpush.Observation{
		Event:      "ticket.resolved",
		Refs:       map[string]string{"ticket": "t_42"},
		Attributes: map[string]any{"resolution": "refund"},
	})
	if err != nil {
		log.Print(err)
	}
}

func ExampleVerifyWebhookV2() {
	body := []byte(`{"hello":"world"}`)
	ts := fmt.Sprint(time.Now().Unix())
	sig := axonpush.SignWebhookV2("whsec_test", ts, body)
	fmt.Println(axonpush.VerifyWebhookV2("whsec_test", ts, body, sig, 5*time.Minute))
	// Output: <nil>
}

func ExampleMaskCredentials() {
	masked := axonpush.MaskCredentials(map[string]any{
		"api_key": "sk-live",
		"note":    "call me back, Authorization: Bearer abc.def",
	})
	fmt.Println(masked)
	// Output: map[api_key:[REDACTED] note:call me back, Authorization: [REDACTED]]
}
