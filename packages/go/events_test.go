package axonpush

import (
	"context"
	"reflect"
	"regexp"
	"testing"
	"time"
)

var hex32 = regexp.MustCompile(`^[0-9a-f]{32}$`)
var hex16 = regexp.MustCompile(`^[0-9a-f]{16}$`)

func TestPublishBody(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL, WithChannelID("ch_default"), WithRedactKeys("ssn"))
	occurred := time.Date(2026, 1, 2, 3, 4, 5, 0, time.UTC)
	_, err := c.Events.Publish(context.Background(), PublishParams{
		Identifier:      "checkout",
		Payload:         map[string]any{"authorization": "Bearer abc", "ssn": "123", "note": "keep all of this text"},
		AgentID:         "agent_1",
		AgentName:       "support",
		PromptID:        "p1",
		PromptVersionID: "v2",
		ParentEventID:   "ev_0",
		Metadata:        map[string]any{"k": "v"},
		OccurredAt:      occurred,
	})
	if err != nil {
		t.Fatal(err)
	}
	r := rec.all()[0]
	b := r.Body
	if r.Method != "POST" || r.Path != "/event" {
		t.Fatalf("%s %s", r.Method, r.Path)
	}
	if b["identifier"] != "checkout" || b["channel_id"] != "ch_default" || b["agentId"] != "agent_1" || b["eventType"] != "custom" {
		t.Errorf("body %v", b)
	}
	if !hex32.MatchString(b["traceId"].(string)) || !hex16.MatchString(b["spanId"].(string)) {
		t.Errorf("ids must be W3C: %v %v", b["traceId"], b["spanId"])
	}
	if b["dedupKey"] == "" || b["occurredAt"] != "2026-01-02T03:04:05Z" {
		t.Errorf("dedup/occurred %v %v", b["dedupKey"], b["occurredAt"])
	}
	p := b["payload"].(map[string]any)
	if p["authorization"] != Redacted || p["ssn"] != Redacted || p["note"] != "keep all of this text" {
		t.Errorf("payload %v", p)
	}
	m := b["metadata"].(map[string]any)
	if m["gen_ai.agent.name"] != "support" || m["gen_ai.prompt.id"] != "p1" || m["gen_ai.prompt.version"] != "v2" || m["axonpush.parent_event_id"] != "ev_0" || m["k"] != "v" {
		t.Errorf("metadata %v", m)
	}
	if _, ok := b["parentSpanId"]; ok {
		t.Error("no active span, so no parent")
	}
}

func TestPublishWithoutChannelUsesServerDefault(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	if _, err := c.Events.Publish(context.Background(), PublishParams{Identifier: "x"}); err != nil {
		t.Fatal(err)
	}
	if _, ok := rec.all()[0].Body["channel_id"]; ok {
		t.Error("channel_id must be omitted so the server picks the default channel")
	}
}

func TestPublishJoinsActiveSpan(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	active := SpanContext{TraceID: NewTraceID(), SpanID: NewSpanID()}
	ctx := ContextWithSpan(context.Background(), active)
	_, _ = c.Events.Publish(ctx, PublishParams{Identifier: "child"})
	_, _ = c.Events.Publish(ctx, PublishParams{Identifier: "log", EventType: EventAppLog})
	_, _ = c.Events.Publish(ctx, PublishParams{Identifier: "explicit", TraceID: "550E8400-E29B-41D4-A716-446655440000"})
	all := rec.all()
	child, log, explicit := all[0].Body, all[1].Body, all[2].Body
	if child["traceId"] != active.TraceID || child["parentSpanId"] != active.SpanID || child["spanId"] == active.SpanID {
		t.Errorf("child %v", child)
	}
	if log["traceId"] != active.TraceID || log["spanId"] != active.SpanID {
		t.Errorf("logs take the active span: %v", log)
	}
	if explicit["traceId"] != "550e8400e29b41d4a716446655440000" {
		t.Errorf("explicit trace id normalized: %v", explicit["traceId"])
	}
	if _, ok := explicit["parentSpanId"]; ok {
		t.Error("an event in another trace is not a child of the active span")
	}
}

func TestTraceSource(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	src := SpanContext{TraceID: NewTraceID(), SpanID: NewSpanID()}
	c, _ := testClient(t, srv.URL, WithTraceSource(func(context.Context) (SpanContext, bool) { return src, true }))
	_, _ = c.Events.Publish(context.Background(), PublishParams{Identifier: "x"})
	r := rec.all()[0]
	if r.Body["traceId"] != src.TraceID || r.Body["parentSpanId"] != src.SpanID {
		t.Errorf("body %v", r.Body)
	}
	if r.Header.Get("X-Axonpush-Trace-Id") != src.TraceID || !regexp.MustCompile(`^00-`+src.TraceID+`-[0-9a-f]{16}-01$`).MatchString(r.Header.Get("traceparent")) {
		t.Errorf("trace headers %v", r.Header)
	}
}

func TestNormalizeTraceID(t *testing.T) {
	if got := NormalizeTraceID("ABCDEF0123456789ABCDEF0123456789"); got != "abcdef0123456789abcdef0123456789" {
		t.Error(got)
	}
	a, b := NormalizeTraceID("run-42"), NormalizeTraceID("run-42")
	if a != b || !hex32.MatchString(a) {
		t.Errorf("hashed ids must be stable W3C ids: %s %s", a, b)
	}
	if NormalizeTraceID("00000000000000000000000000000000") == "00000000000000000000000000000000" {
		t.Error("the all-zero trace id is invalid")
	}
}

func TestPublishRequiresIdentifier(t *testing.T) {
	c, _ := testClient(t, "http://127.0.0.1:1")
	if _, err := c.Events.Publish(context.Background(), PublishParams{}); err == nil {
		t.Fatal("expected an error")
	}
}

func TestEvidenceRunSeq(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	r := NewEvidenceRecorder(c.Events, "ch", "agent")
	err := r.Task(context.Background(), "refund", func(ctx context.Context, id string) error {
		if _, err := c.Events.Publish(ctx, PublishParams{Identifier: "work"}); err != nil {
			return err
		}
		return r.Decision(ctx, DecisionApproved, "span1", "ops@example.com", "fine")
	})
	if err != nil {
		t.Fatal(err)
	}
	var seqs []float64
	for _, x := range rec.all() {
		m, _ := x.Body["metadata"].(map[string]any)
		seq, ok := m["axonpush.run_seq"].(float64)
		if !ok {
			t.Fatalf("event %v missing run_seq: %v", x.Body["identifier"], m)
		}
		seqs = append(seqs, seq)
	}
	want := []float64{1, 2, 3, 4}
	if !reflect.DeepEqual(seqs, want) {
		t.Fatalf("run_seq %v, want %v", seqs, want)
	}
}

func TestPublishDoesNotAdvanceRunSeqWhenMetadataHasIt(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	r := NewEvidenceRecorder(c.Events, "ch", "agent")
	err := r.Task(context.Background(), "refund", func(ctx context.Context, id string) error {
		meta := map[string]any{}
		for k, v := range taskMetadata(ctx) {
			meta[k] = v
		}
		if _, err := c.Events.Publish(ctx, PublishParams{Identifier: "work", Metadata: meta}); err != nil {
			return err
		}
		return nil
	})
	if err != nil {
		t.Fatal(err)
	}
	var seqs []float64
	for _, x := range rec.all() {
		m, _ := x.Body["metadata"].(map[string]any)
		seqs = append(seqs, m["axonpush.run_seq"].(float64))
	}
	want := []float64{1, 2, 3}
	if !reflect.DeepEqual(seqs, want) {
		t.Fatalf("run_seq %v, want %v", seqs, want)
	}
}

func TestEvidenceRecorder(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	r := NewEvidenceRecorder(c.Events, "ch", "agent")
	var outer, inner string
	err := r.Task(context.Background(), "refund", func(ctx context.Context, id string) error {
		outer = id
		_ = r.Task(ctx, "lookup", func(ctx context.Context, id string) error {
			inner = id
			_, err := c.Events.Publish(ctx, PublishParams{Identifier: "work"})
			return err
		})
		return r.Decision(ctx, DecisionApproved, "span1", "ops@example.com", "fine")
	})
	if err != nil {
		t.Fatal(err)
	}
	var sawWork bool
	for _, x := range rec.all() {
		m, _ := x.Body["metadata"].(map[string]any)
		if x.Body["identifier"] == "work" {
			sawWork = true
			if m["axonpush.task_id"] != inner || m["axonpush.parent_task_id"] != outer {
				t.Errorf("task linkage %v", m)
			}
		}
		if x.Body["identifier"] == "agent.task.start" && (m["axonpush.evidence.version"] != float64(1) || m["axonpush.evidence.origin"] != "sdk_reported") {
			t.Errorf("evidence metadata %v", m)
		}
	}
	if !sawWork || len(rec.all()) != 6 {
		t.Fatalf("published %d events", len(rec.all()))
	}
}
