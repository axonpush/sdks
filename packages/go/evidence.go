package axonpush

import (
	"context"
	"errors"
	"strings"
	"sync/atomic"
)

type evidenceTask struct {
	id, parent string
	runSeq     *atomic.Int64
}

type evidenceKey struct{}

func taskMetadata(ctx context.Context) map[string]any {
	t, ok := ctx.Value(evidenceKey{}).(evidenceTask)
	if !ok {
		return nil
	}
	m := map[string]any{"axonpush.task_id": t.id, "axonpush.run_seq": t.runSeq.Add(1)}
	if t.parent != "" {
		m["axonpush.parent_task_id"] = t.parent
	}
	return m
}

// TaskID returns the evidence task id bound to ctx by EvidenceRecorder.Task.
func TaskID(ctx context.Context) (string, bool) {
	t, ok := ctx.Value(evidenceKey{}).(evidenceTask)
	return t.id, ok
}

// OversightDecision is the outcome of a human review.
type OversightDecision string

// Oversight decisions.
const (
	DecisionApproved  OversightDecision = "approved"
	DecisionOverrode  OversightDecision = "overrode"
	DecisionStopped   OversightDecision = "stopped"
	DecisionEscalated OversightDecision = "escalated"
)

// EvidenceRecorder publishes passive, customer-reported evidence events
// (evidence format version 1). Recording an approval does not authenticate
// its actor or enforce a policy.
type EvidenceRecorder struct {
	events    *EventsService
	channelID string
	agentID   string
}

// NewEvidenceRecorder returns a recorder that publishes through events.
func NewEvidenceRecorder(events *EventsService, channelID, agentID string) *EvidenceRecorder {
	return &EvidenceRecorder{events: events, channelID: channelID, agentID: agentID}
}

// Task runs fn as a declared task with the given goal, publishing
// agent.task.start and agent.task.end. Events published with the context
// passed to fn carry axonpush.task_id (and axonpush.parent_task_id when
// nested). fn's error is returned unchanged; a failure to record the task end
// never replaces it.
func (r *EvidenceRecorder) Task(ctx context.Context, goal string, fn func(ctx context.Context, taskID string) error) error {
	if strings.TrimSpace(goal) == "" {
		return errors.New("axonpush: a declared task requires a goal")
	}
	t := evidenceTask{id: newUUID(), runSeq: new(atomic.Int64)}
	if parent, ok := ctx.Value(evidenceKey{}).(evidenceTask); ok {
		t.parent = parent.id
	}
	ctx = context.WithValue(ctx, evidenceKey{}, t)
	if err := r.emit(ctx, "agent.task.start", map[string]any{"goal": goal}); err != nil {
		return err
	}
	if err := fn(ctx, t.id); err != nil {
		_ = r.emit(ctx, "agent.task.end", map[string]any{"outcome": "failed"})
		return err
	}
	return r.emit(ctx, "agent.task.end", map[string]any{"outcome": "succeeded"})
}

// Decision records an oversight decision about the span targetSpanID.
func (r *EvidenceRecorder) Decision(ctx context.Context, decision OversightDecision, targetSpanID, actor, reason string) error {
	return r.emit(ctx, "oversight.decision", map[string]any{"decision": string(decision), "target_span_id": targetSpanID, "actor": actor, "reason": reason})
}

// Denied records a policy denial. mode is "shadow" or "enforce".
func (r *EvidenceRecorder) Denied(ctx context.Context, rule, tool, mode, reason string) error {
	return r.emit(ctx, "policy.denied", map[string]any{"rule": rule, "tool": tool, "mode": mode, "reason": reason})
}

// NoticeShown records that a notice was shown to an audience.
func (r *EvidenceRecorder) NoticeShown(ctx context.Context, noticeID, audience, channel string) error {
	return r.emit(ctx, "notice.shown", map[string]any{"notice_id": noticeID, "audience": audience, "channel": channel})
}

func (r *EvidenceRecorder) emit(ctx context.Context, kind string, payload map[string]any) error {
	_, err := r.events.Publish(ctx, PublishParams{
		ChannelID:  r.channelID,
		AgentID:    r.agentID,
		Identifier: kind,
		EventType:  EventCustom,
		Payload:    payload,
		Metadata: map[string]any{
			"axonpush.evidence.version": 1,
			"axonpush.evidence.kind":    kind,
			"axonpush.evidence.origin":  "sdk_reported",
		},
	})
	return err
}
