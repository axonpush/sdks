//go:build live

package axonpush

import (
	"context"
	"errors"
	"log/slog"
	"os"
	"testing"
	"time"
)

// Run against a real backend:
//
//	AXONPUSH_API_KEY=... AXONPUSH_BASE_URL=http://localhost:8080 go test -tags live -run Live -v
func TestLive(t *testing.T) {
	if os.Getenv("AXONPUSH_API_KEY") == "" {
		t.Skip("AXONPUSH_API_KEY not set")
	}
	c, err := New(WithFailOpen(false))
	if err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 2*time.Minute)
	defer cancel()

	caps, err := c.Capabilities.Get(ctx)
	if err != nil {
		t.Fatalf("capabilities: %v", err)
	}
	t.Logf("server version %s", caps.Version)

	apps, err := c.Apps.List(ctx)
	if err != nil {
		t.Fatalf("apps: %v", err)
	}
	t.Logf("%d apps", len(apps))
	envs, err := c.Environments.List(ctx)
	if err != nil {
		t.Fatalf("environments: %v", err)
	}
	t.Logf("%d environments", len(envs))

	trace := NewTraceID()
	tctx := ContextWithSpan(ctx, SpanContext{TraceID: trace, SpanID: NewSpanID()})
	out, err := c.Events.Publish(tctx, PublishParams{Identifier: "go.sdk.live", AgentName: "go-live", Payload: map[string]any{"ok": true, "authorization": "Bearer x"}})
	if err != nil || out == nil {
		t.Fatalf("publish: %v", err)
	}

	logs := NewLogHandler(c, nil)
	slog.New(logs).InfoContext(tctx, "go sdk live log", "step", 1)
	if err := logs.Close(ctx); err != nil {
		t.Fatal(err)
	}

	var runTrace string
	err = c.Agents.Run(ctx, "go-live-agent", func(ctx context.Context, run *AgentRun) error {
		runTrace = run.TraceID()
		run.ModelCall(ctx, ModelCall{Model: "gpt-5-mini", Provider: "openai", InputTokens: 10, OutputTokens: 5, InputMessages: "hello", OutputMessages: "hi"})
		_, err := run.Tool(ctx, "lookup", map[string]any{"id": 1}, func(context.Context) (any, error) { return "found", nil })
		run.SetOutput("done")
		return err
	}, WithInput("hello"))
	if err != nil {
		t.Fatalf("agent run: %v", err)
	}

	var found bool
	for i := 0; i < 30 && !found; i++ {
		page, err := c.Events.Search(ctx, &EventsSearchParams{TraceID: trace, Limit: 50})
		if err != nil {
			t.Fatalf("search: %v", err)
		}
		types := map[string]bool{}
		for _, e := range page.Events {
			types[e.EventType] = true
			if e.EventType == "custom" && !found {
				full, err := c.Telemetry.Content(ctx, e.EventID)
				if err != nil {
					t.Fatalf("content: %v", err)
				}
				p, _ := full.Payload.(map[string]any)
				if p["authorization"] != Redacted || e.AgentName != "go-live" {
					t.Errorf("stored event payload %v agent %q", full.Payload, e.AgentName)
				}
			}
		}
		found = types["custom"] && types["app.log"]
		if !found {
			time.Sleep(time.Second)
		}
	}
	if !found {
		t.Errorf("published event and log not found in trace %s", trace)
	}

	var spans int
	for i := 0; i < 30 && spans < 4; i++ {
		spans = 0
		for span, err := range c.Traces.AllSpans(ctx, runTrace, &TracesGetParams{Limit: 2}) {
			if err != nil {
				if errors.Is(err, ErrNotFound) {
					break
				}
				t.Fatalf("trace: %v", err)
			}
			spans++
			t.Logf("  %s %s %s tool=%s parent=%s", span.EventType, span.OperationName, span.SpanID, span.ToolName, span.ParentSpanID)
		}
		if spans < 4 {
			time.Sleep(time.Second)
		}
	}
	t.Logf("agent trace %s has %d spans", runTrace, spans)
	if spans < 4 {
		t.Errorf("agent run trace has %d spans", spans)
	}

	if _, err := c.Apps.Get(ctx, "app_does_not_exist"); !errors.Is(err, ErrNotFound) {
		t.Errorf("missing app: %v", err)
	}
	if _, err := c.Errors.List(ctx, &ErrorsListParams{Limit: 5}); err != nil {
		t.Errorf("errors: %v", err)
	}
	if _, err := c.Analytics.Overview(ctx, nil); err != nil {
		t.Errorf("analytics: %v", err)
	}
	if _, err := c.Datasets.List(ctx); err != nil {
		t.Errorf("datasets: %v", err)
	}
}
