package axonpush

import (
	"context"
	"crypto/rand"
	"fmt"
	"net/http"
	"time"
)

// EventType discriminates published events.
type EventType string

// Event types understood by the events API.
const (
	EventCustom             EventType = "custom"
	EventAppSpan            EventType = "app.span"
	EventAppLog             EventType = "app.log"
	EventAgentStart         EventType = "agent.start"
	EventAgentEnd           EventType = "agent.end"
	EventAgentError         EventType = "agent.error"
	EventAgentMessage       EventType = "agent.message"
	EventAgentHandoff       EventType = "agent.handoff"
	EventAgentLLMToken      EventType = "agent.llm.token"
	EventAgentLog           EventType = "agent.log"
	EventAgentToolCallStart EventType = "agent.tool_call.start"
	EventAgentToolCallEnd   EventType = "agent.tool_call.end"
	EventUserFeedback       EventType = "user.feedback"
)

// PublishParams describes one event for EventsService.Publish. Only
// Identifier is required.
type PublishParams struct {
	// Identifier is the operation name or event identifier.
	Identifier string
	// Payload is the free-form JSON body. Credentials are masked before sending.
	Payload map[string]any
	// ChannelID routes the event. Defaults to the client's channel, then to
	// the organization's default channel.
	ChannelID string
	// AgentID names the logical agent that produced the event.
	AgentID string
	// AgentName is sent as the gen_ai.agent.name metadata attribute.
	AgentName string
	// EventType defaults to EventCustom.
	EventType EventType
	// TraceID joins the event to a trace. Defaults to the active span's trace
	// in ctx, else a new W3C trace id. Non-W3C ids are normalized.
	TraceID string
	// SpanID defaults to the active span for logs, else a new child span.
	SpanID string
	// ParentSpanID defaults to the active span when the event joins its trace.
	ParentSpanID string
	// ParentEventID models hand-offs; sent as axonpush.parent_event_id metadata.
	ParentEventID string
	// Metadata is free-form metadata. Credentials are masked before sending.
	Metadata map[string]any
	// PromptID is sent as gen_ai.prompt.id metadata.
	PromptID string
	// PromptVersionID is sent as gen_ai.prompt.version metadata.
	PromptVersionID string
	// Environment overrides the client environment for this event.
	Environment string
	// DedupKey collapses duplicates and makes the publish safe to retry.
	// Defaults to a random UUID.
	DedupKey string
	// OccurredAt is the original source time. Retries preserve it.
	OccurredAt time.Time
	// ExpiresAt is the original content expiry; the server may shorten it.
	ExpiresAt time.Time
}

// Publish sends one event. It calls POST /event (operation createEvent).
//
// Publishing is retried on transient failures because every event carries a
// dedup key. With fail-open enabled (the default) a connection failure
// returns a nil result and a nil error.
func (s *EventsService) Publish(ctx context.Context, p PublishParams) (*EventOutputBody, error) {
	body, env, err := s.c.prepareEvent(ctx, p)
	if err != nil {
		return nil, err
	}
	return s.c.sendEvent(ctx, body, env)
}

func (c *Client) sendEvent(ctx context.Context, body *EventBody, env string) (*EventOutputBody, error) {
	req := &request{method: http.MethodPost, path: "/event", op: "createEvent", body: body, retrySafe: true, failOpen: true}
	if env != "" {
		req.header = http.Header{"X-Axonpush-Environment": {env}}
	}
	out := new(EventOutputBody)
	if err := c.do(ctx, req, out); err != nil {
		return nil, err
	}
	if req.failedOpen {
		return nil, nil
	}
	return out, nil
}

// prepareEvent binds p to the ambient context (request context, evidence
// task, active span) and builds the wire body.
func (c *Client) prepareEvent(ctx context.Context, p PublishParams) (*EventBody, string, error) {
	if p.Identifier == "" {
		return nil, "", fmt.Errorf("axonpush: publish requires an identifier")
	}
	p, err := applyRequestContext(ctx, p)
	if err != nil {
		return nil, "", err
	}
	if p.EventType == "" {
		p.EventType = EventCustom
	}
	if p.ChannelID == "" {
		p.ChannelID = c.channelID
	}
	active, hasActive := c.activeTrace(ctx)
	traceID := p.TraceID
	if traceID == "" {
		if hasActive {
			traceID = active.TraceID
		} else {
			traceID = NewTraceID()
		}
	} else {
		traceID = NormalizeTraceID(traceID)
	}
	inActive := hasActive && traceID == active.TraceID && validHex(active.SpanID, 16)
	spanID, parent := p.SpanID, p.ParentSpanID
	if spanID == "" {
		if inActive && (p.EventType == EventAppLog || p.EventType == EventAgentLog) {
			spanID = active.SpanID
		} else {
			spanID = newSpanID()
			if parent == "" && inActive {
				parent = active.SpanID
			}
		}
	}
	meta := map[string]any{}
	if _, explicit := p.Metadata["axonpush.run_seq"]; !explicit {
		for k, v := range taskMetadata(ctx) {
			meta[k] = v
		}
	}
	for k, v := range p.Metadata {
		meta[k] = v
	}
	if p.AgentName != "" {
		meta["gen_ai.agent.name"] = p.AgentName
	}
	if p.PromptID != "" {
		meta["gen_ai.prompt.id"] = p.PromptID
	}
	if p.PromptVersionID != "" {
		meta["gen_ai.prompt.version"] = p.PromptVersionID
	}
	if p.ParentEventID != "" {
		meta["axonpush.parent_event_id"] = p.ParentEventID
	}
	payload := p.Payload
	if payload == nil {
		payload = map[string]any{}
	}
	body := &EventBody{
		Identifier:   p.Identifier,
		Payload:      maskMap(payload, c.redactKeys),
		ChannelID:    p.ChannelID,
		AgentID:      p.AgentID,
		EventType:    string(p.EventType),
		TraceID:      traceID,
		SpanID:       spanID,
		ParentSpanID: parent,
		DedupKey:     p.DedupKey,
	}
	if body.DedupKey == "" {
		body.DedupKey = newUUID()
	}
	if len(meta) > 0 {
		body.Metadata = maskMap(meta, c.redactKeys)
	}
	if !p.OccurredAt.IsZero() {
		t := p.OccurredAt.UTC()
		body.OccurredAt = &t
	}
	if !p.ExpiresAt.IsZero() {
		t := p.ExpiresAt.UTC()
		body.ExpiresAt = &t
	}
	return body, p.Environment, nil
}

func newUUID() string {
	var b [16]byte
	_, _ = rand.Read(b[:])
	b[6] = b[6]&0x0f | 0x40
	b[8] = b[8]&0x3f | 0x80
	return fmt.Sprintf("%x-%x-%x-%x-%x", b[0:4], b[4:6], b[6:8], b[8:10], b[10:16])
}
