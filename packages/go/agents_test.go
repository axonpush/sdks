package axonpush

import (
	"context"
	"errors"
	"log/slog"
	"strings"
	"testing"
	"time"
)

func TestAgentRun(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	logs := NewLogHandler(c, nil)
	log := slog.New(logs)

	err := c.Agents.Run(context.Background(), "triage", func(ctx context.Context, run *AgentRun) error {
		log.InfoContext(ctx, "thinking")
		run.ModelCall(ctx, ModelCall{
			Model: "gpt-5", Provider: "openai", InputTokens: 12, OutputTokens: 30, CostUSD: 0.002,
			InputMessages: []map[string]any{{"role": "user", "content": "refund order 7, my api_key=ak_abcdefghijklmnopqrstu"}},
			Duration:      150 * time.Millisecond,
		})
		n, err := RunTool(ctx, run, "lookup_order", map[string]any{"id": 7}, func(ctx context.Context) (int, error) {
			if sc, ok := SpanFromContext(ctx); !ok || sc.TraceID != run.TraceID() {
				t.Error("tool context must carry the run's trace")
			}
			return 7, nil
		})
		if err != nil || n != 7 {
			t.Fatalf("tool returned %v %v", n, err)
		}
		run.SetOutput("refunded")
		return run.SubAgent(ctx, "refunds", func(ctx context.Context, sub *AgentRun) error {
			if sub.TraceID() != run.TraceID() {
				t.Error("sub-agent shares the trace")
			}
			return nil
		}, WithInput("order 7"))
	}, WithInput(map[string]any{"ticket": 1}))
	if err != nil {
		t.Fatal(err)
	}
	_ = logs.Close(context.Background())

	starts := rec.byType(EventAgentStart)
	ends := rec.byType(EventAgentEnd)
	spans := rec.byType(EventAppSpan)
	handoffs := rec.byType(EventAgentHandoff)
	if len(starts) != 2 || len(ends) != 2 || len(spans) != 2 || len(handoffs) != 1 {
		t.Fatalf("starts=%d ends=%d spans=%d handoffs=%d", len(starts), len(ends), len(spans), len(handoffs))
	}
	var root, child recorded
	for _, s := range starts {
		if s.Body["agentId"] == "triage" {
			root = s
		} else {
			child = s
		}
	}
	trace := root.Body["traceId"].(string)
	if !hex32.MatchString(trace) || root.Body["metadata"].(map[string]any)["gen_ai.agent.name"] != "triage" {
		t.Errorf("root %v", root.Body)
	}
	if child.Body["traceId"] != trace || child.Body["parentSpanId"] != root.Body["spanId"] {
		t.Errorf("child run is nested: %v", child.Body)
	}
	for _, s := range spans {
		p := s.Body["payload"].(map[string]any)
		a := p["attributes"].(map[string]any)
		if p["parentSpanId"] != root.Body["spanId"] || p["traceId"] != trace {
			t.Errorf("span parent %v", p)
		}
		switch a["gen_ai.operation.name"] {
		case "chat":
			if a["gen_ai.request.model"] != "gpt-5" || a["gen_ai.usage.input_tokens"] != float64(12) || a["gen_ai.usage.cost"] != 0.002 {
				t.Errorf("model span %v", a)
			}
			msgs := a["gen_ai.input.messages"].(string)
			if !strings.Contains(msgs, "refund order 7") || strings.Contains(msgs, "ak_abcdefghijklmnopqrstu") {
				t.Errorf("content kept in full with credentials masked: %s", msgs)
			}
		case "execute_tool":
			if a["gen_ai.tool.name"] != "lookup_order" || a["gen_ai.tool.call.arguments"] != `{"id":7}` || a["gen_ai.tool.call.result"] != float64(7) {
				t.Errorf("tool span %v", a)
			}
		default:
			t.Errorf("unexpected span %v", a)
		}
	}
	for _, e := range ends {
		if e.Body["agentId"] == "triage" && e.Body["payload"].(map[string]any)["output"] != "refunded" {
			t.Errorf("output %v", e.Body["payload"])
		}
	}
	logged := rec.byType(EventAppLog)
	if len(logged) != 1 || logged[0].Body["traceId"] != trace || logged[0].Body["spanId"] != root.Body["spanId"] {
		t.Errorf("logs inside the run join its span: %+v", logged)
	}
}

var errDeclined = errors.New("card declined")

func TestAgentRunErrorsReportedOnce(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	err := c.Agents.Run(context.Background(), "outer", func(ctx context.Context, run *AgentRun) error {
		return run.SubAgent(ctx, "inner", func(ctx context.Context, sub *AgentRun) error {
			_, err := sub.Tool(ctx, "charge", nil, func(context.Context) (any, error) { return nil, errDeclined })
			return err
		})
	})
	if !errors.Is(err, errDeclined) {
		t.Fatalf("err = %v", err)
	}
	if n := len(rec.byType(EventAgentError)); n != 0 {
		t.Errorf("a tool error is recorded on its span, not as agent.error: %d", n)
	}
	failed := 0
	for _, e := range rec.byType(EventAgentEnd) {
		if e.Body["payload"].(map[string]any)["status"].(map[string]any)["code"] == float64(2) {
			failed++
		}
	}
	if failed != 2 {
		t.Errorf("both runs end failed, got %d", failed)
	}
	span := rec.byType(EventAppSpan)[0].Body["payload"].(map[string]any)
	if span["status"].(map[string]any)["code"] != float64(2) || len(span["events"].([]any)) != 1 {
		t.Errorf("tool span %v", span)
	}

	rec.reset()
	_ = c.Agents.Run(context.Background(), "solo", func(ctx context.Context, run *AgentRun) error { return errDeclined })
	if n := len(rec.byType(EventAgentError)); n != 1 {
		t.Errorf("agent.error sent %d times", n)
	}
}

func TestAgentRunPanics(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	defer func() {
		if recover() == nil {
			t.Fatal("panic swallowed")
		}
		time.Sleep(50 * time.Millisecond)
		if len(rec.byType(EventAgentError)) != 1 {
			t.Error("panic not recorded")
		}
	}()
	_ = c.Agents.Run(context.Background(), "boom", func(context.Context, *AgentRun) error { panic("bad") })
}

func TestAgentRunJoinsActiveTrace(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	active := SpanContext{TraceID: NewTraceID(), SpanID: NewSpanID()}
	_ = c.Agents.Run(ContextWithSpan(context.Background(), active), "a", func(context.Context, *AgentRun) error { return nil })
	start := rec.byType(EventAgentStart)[0].Body
	if start["traceId"] != active.TraceID || start["parentSpanId"] != active.SpanID {
		t.Errorf("start %v", start)
	}
}

func TestAgentTelemetryNeverFailsTheAgent(t *testing.T) {
	c, _ := testClient(t, "http://127.0.0.1:1", WithFailOpen(false), WithMaxRetries(0))
	err := c.Agents.Run(context.Background(), "a", func(ctx context.Context, run *AgentRun) error {
		run.ModelCall(ctx, ModelCall{Model: "m"})
		return nil
	})
	if err != nil {
		t.Fatal(err)
	}
}
