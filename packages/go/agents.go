package axonpush

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"runtime/debug"
	"strconv"
	"sync"
	"time"
)

// Agents records agent runs as GenAI-convention events: the run
// (agent.start / agent.end), its model calls and tool calls (app.span
// spans), sub-agent handoffs and failures. Obtain it from Client.Agents.
//
// Runs and tool calls become the active span of the context they pass on,
// so events and logs inside them join their trace. Events are published in
// the background; telemetry failures never fail the agent.
type Agents struct{ c *Client }

// RunOption configures an agent run.
type RunOption func(*runOptions)

type runOptions struct {
	input     any
	channelID string
}

// WithInput records the run's input on agent.start.
func WithInput(v any) RunOption { return func(o *runOptions) { o.input = v } }

// WithRunChannel publishes the run's events to a specific channel.
func WithRunChannel(id string) RunOption { return func(o *runOptions) { o.channelID = id } }

// AgentRun is one running agent. It is passed to the function given to
// Agents.Run and is safe for concurrent use.
type AgentRun struct {
	name       string
	traceID    string
	spanID     string
	parentSpan string
	channelID  string
	c          *Client
	tree       *runTree

	mu     sync.Mutex
	output any
}

type runTree struct {
	wg       sync.WaitGroup
	mu       sync.Mutex
	recorded []error
}

// markRecorded reports whether err is seen for the first time in this run
// tree, so agent.error is sent once, by the agent it was raised in.
func (t *runTree) markRecorded(err error) bool {
	t.mu.Lock()
	defer t.mu.Unlock()
	for _, prev := range t.recorded {
		if errors.Is(err, prev) {
			return false
		}
	}
	t.recorded = append(t.recorded, err)
	return true
}

// Name returns the agent name.
func (r *AgentRun) Name() string { return r.name }

// TraceID returns the run's W3C trace id.
func (r *AgentRun) TraceID() string { return r.traceID }

// SpanID returns the run's span id; model and tool calls are its children.
func (r *AgentRun) SpanID() string { return r.spanID }

// SetOutput sets the output recorded on agent.end.
func (r *AgentRun) SetOutput(v any) {
	r.mu.Lock()
	r.output = v
	r.mu.Unlock()
}

// Run runs fn as the agent name. The run joins the trace active in ctx, if
// any, else starts a new one. An error returned by fn (or a panic) is
// recorded as agent.error and returned (or re-panicked) unchanged. Run
// returns after the run's events have been sent or ctx is done.
func (a *Agents) Run(ctx context.Context, name string, fn func(ctx context.Context, run *AgentRun) error, opts ...RunOption) error {
	if name == "" {
		return errors.New("axonpush: agent run requires a name")
	}
	tree := &runTree{}
	err := a.c.runAgent(ctx, tree, nil, name, fn, opts)
	done := make(chan struct{})
	go func() {
		tree.wg.Wait()
		close(done)
	}()
	select {
	case <-done:
	case <-ctx.Done():
	}
	return err
}

// SubAgent hands off to the sub-agent name: it records agent.handoff and
// runs fn as a child run in the same trace.
func (r *AgentRun) SubAgent(ctx context.Context, name string, fn func(ctx context.Context, run *AgentRun) error, opts ...RunOption) error {
	if name == "" {
		return errors.New("axonpush: sub-agent requires a name")
	}
	r.publish(ctx, EventAgentHandoff, r.name, newSpanID(), r.spanID, map[string]any{
		"gen_ai.agent.name": r.name,
		"from":              r.name,
		"to":                name,
	}, time.Time{})
	return r.c.runAgent(ContextWithSpan(ctx, SpanContext{TraceID: r.traceID, SpanID: r.spanID}), r.tree, r, name, fn, opts)
}

func (c *Client) runAgent(ctx context.Context, tree *runTree, parent *AgentRun, name string, fn func(context.Context, *AgentRun) error, opts []RunOption) (err error) {
	var o runOptions
	for _, opt := range opts {
		opt(&o)
	}
	run := &AgentRun{name: name, c: c, tree: tree, spanID: newSpanID(), channelID: o.channelID}
	if parent != nil && run.channelID == "" {
		run.channelID = parent.channelID
	}
	if sc, ok := c.activeTrace(ctx); ok {
		run.traceID = sc.TraceID
		if validHex(sc.SpanID, 16) {
			run.parentSpan = sc.SpanID
		}
	} else {
		run.traceID = NewTraceID()
	}
	runCtx := ContextWithSpan(ctx, SpanContext{TraceID: run.traceID, SpanID: run.spanID})
	run.publish(ctx, EventAgentStart, name, run.spanID, run.parentSpan, map[string]any{
		"gen_ai.operation.name": "invoke_agent",
		"gen_ai.agent.name":     name,
		"input":                 content(o.input),
	}, time.Time{})

	defer func() {
		if p := recover(); p != nil {
			perr := fmt.Errorf("panic: %v", p)
			payload := exceptionAttributes(perr, "panic")
			payload["exception.stacktrace"] = string(debug.Stack())
			payload["gen_ai.agent.name"] = name
			payload["status"] = status(2, perr.Error())
			run.publish(ctx, EventAgentError, name, run.spanID, run.parentSpan, payload, time.Time{})
			run.publish(ctx, EventAgentEnd, name, run.spanID, run.parentSpan, payload, time.Time{})
			panic(p)
		}
	}()

	err = fn(runCtx, run)
	if err != nil {
		payload := exceptionAttributes(err, "")
		payload["gen_ai.agent.name"] = name
		payload["status"] = status(2, err.Error())
		if tree.markRecorded(err) {
			run.publish(ctx, EventAgentError, name, run.spanID, run.parentSpan, payload, time.Time{})
		}
		run.publish(ctx, EventAgentEnd, name, run.spanID, run.parentSpan, payload, time.Time{})
		return err
	}
	run.mu.Lock()
	out := run.output
	run.mu.Unlock()
	run.publish(ctx, EventAgentEnd, name, run.spanID, run.parentSpan, map[string]any{
		"gen_ai.agent.name": name,
		"output":            content(out),
		"status":            status(1, ""),
	}, time.Time{})
	return nil
}

// ModelCall describes a finished model call for AgentRun.ModelCall.
type ModelCall struct {
	// Model is the requested model. Required.
	Model string
	// Provider is the GenAI provider, e.g. "openai" or "anthropic".
	Provider string
	// ResponseModel defaults to Model.
	ResponseModel string
	// Operation defaults to "chat".
	Operation        string
	InputTokens      int64
	OutputTokens     int64
	CacheReadTokens  int64
	CacheWriteTokens int64
	ReasoningTokens  int64
	CostUSD          float64
	// InputMessages, OutputMessages and SystemInstructions are recorded in
	// full under the GenAI semantic-convention attribute names. Only
	// credentials are masked.
	InputMessages      any
	OutputMessages     any
	SystemInstructions any
	FinishReasons      []string
	// StartedAt and Duration place the span; both default to an instant now.
	StartedAt time.Time
	Duration  time.Duration
	// Err marks the call as failed.
	Err error
}

// ModelCall records a finished model call as a chat span under this run.
func (r *AgentRun) ModelCall(ctx context.Context, m ModelCall) {
	if m.Model == "" {
		return
	}
	op := m.Operation
	if op == "" {
		op = "chat"
	}
	resp := m.ResponseModel
	if resp == "" {
		resp = m.Model
	}
	attrs := map[string]any{
		"gen_ai.operation.name": op,
		"gen_ai.agent.name":     r.name,
		"gen_ai.request.model":  m.Model,
		"gen_ai.response.model": resp,
	}
	if m.Provider != "" {
		attrs["gen_ai.provider.name"] = m.Provider
		attrs["gen_ai.system"] = m.Provider
	}
	setInt := func(k string, v int64) {
		if v != 0 {
			attrs[k] = v
		}
	}
	setInt("gen_ai.usage.input_tokens", m.InputTokens)
	setInt("gen_ai.usage.output_tokens", m.OutputTokens)
	setInt("gen_ai.usage.cache_read.input_tokens", m.CacheReadTokens)
	setInt("gen_ai.usage.cache_creation.input_tokens", m.CacheWriteTokens)
	setInt("gen_ai.usage.reasoning.output_tokens", m.ReasoningTokens)
	if m.CostUSD != 0 {
		attrs["gen_ai.usage.cost"] = m.CostUSD
	}
	if len(m.FinishReasons) > 0 {
		attrs["gen_ai.response.finish_reasons"] = m.FinishReasons
	}
	setContent(attrs, "gen_ai.input.messages", m.InputMessages)
	setContent(attrs, "gen_ai.output.messages", m.OutputMessages)
	setContent(attrs, "gen_ai.system_instructions", m.SystemInstructions)
	end := time.Now()
	start := end.Add(-m.Duration)
	if !m.StartedAt.IsZero() {
		start, end = m.StartedAt, m.StartedAt.Add(m.Duration)
	}
	if m.Err != nil {
		r.tree.markRecorded(m.Err)
	}
	r.publishSpan(ctx, op+" "+m.Model, newSpanID(), start, end, attrs, m.Err)
}

// ToolOption configures a tool call.
type ToolOption func(*toolOptions)

type toolOptions struct{ callID string }

// WithToolCallID sets gen_ai.tool.call.id. Defaults to "call_" + span id.
func WithToolCallID(id string) ToolOption { return func(o *toolOptions) { o.callID = id } }

// Tool runs call as an execute_tool span under this run and records its
// arguments and result. The context passed to call has the tool span active.
// An error from call marks the span failed and is returned unchanged.
func (r *AgentRun) Tool(ctx context.Context, name string, args any, call func(ctx context.Context) (any, error), opts ...ToolOption) (any, error) {
	return RunTool(ctx, r, name, args, call, opts...)
}

// RunTool is the generic form of AgentRun.Tool.
func RunTool[T any](ctx context.Context, r *AgentRun, name string, args any, call func(ctx context.Context) (T, error), opts ...ToolOption) (T, error) {
	var o toolOptions
	for _, opt := range opts {
		opt(&o)
	}
	span := newSpanID()
	if o.callID == "" {
		o.callID = "call_" + span
	}
	attrs := map[string]any{
		"gen_ai.operation.name": "execute_tool",
		"gen_ai.agent.name":     r.name,
		"gen_ai.tool.name":      name,
		"gen_ai.tool.call.id":   o.callID,
	}
	setContent(attrs, "gen_ai.tool.call.arguments", args)
	start := time.Now()
	result, err := call(ContextWithSpan(ctx, SpanContext{TraceID: r.traceID, SpanID: span}))
	if err != nil {
		r.tree.markRecorded(err)
	} else {
		setContent(attrs, "gen_ai.tool.call.result", result)
	}
	r.publishSpan(ctx, "execute_tool "+name, span, start, time.Now(), attrs, err)
	return result, err
}

func (r *AgentRun) publishSpan(ctx context.Context, name, spanID string, start, end time.Time, attrs map[string]any, err error) {
	payload := map[string]any{
		"traceId":           r.traceID,
		"spanId":            spanID,
		"parentSpanId":      r.spanID,
		"name":              name,
		"kind":              3,
		"startTimeUnixNano": nanos(start),
		"endTimeUnixNano":   nanos(end),
		"attributes":        attrs,
	}
	if err != nil {
		payload["status"] = status(2, err.Error())
		payload["events"] = []any{map[string]any{
			"name":         "exception",
			"timeUnixNano": nanos(end),
			"attributes":   exceptionAttributes(err, ""),
		}}
	} else {
		payload["status"] = status(0, "")
	}
	r.publish(ctx, EventAppSpan, name, spanID, r.spanID, payload, start)
}

func (r *AgentRun) publish(ctx context.Context, typ EventType, identifier, spanID, parent string, payload map[string]any, at time.Time) {
	if at.IsZero() {
		at = time.Now()
	}
	for k, v := range payload {
		if v == nil {
			delete(payload, k)
		}
	}
	body, env, err := r.c.prepareEvent(ctx, PublishParams{
		Identifier:   identifier,
		ChannelID:    r.channelID,
		AgentID:      r.name,
		AgentName:    r.name,
		EventType:    typ,
		TraceID:      r.traceID,
		SpanID:       spanID,
		ParentSpanID: parent,
		OccurredAt:   at,
		Payload:      payload,
	})
	if err != nil {
		return
	}
	sendCtx := context.WithoutCancel(ctx)
	r.tree.wg.Add(1)
	go func() {
		defer r.tree.wg.Done()
		if _, err := r.c.sendEvent(sendCtx, body, env); err != nil {
			r.c.logger.WarnContext(sendCtx, "axonpush agent event lost", "event", identifier, "error", err)
		}
	}()
}

func exceptionAttributes(err error, typ string) map[string]any {
	if typ == "" {
		typ = fmt.Sprintf("%T", err)
	}
	return map[string]any{
		"exception.type":    typ,
		"exception.message": err.Error(),
	}
}

func status(code int, msg string) map[string]any {
	s := map[string]any{"code": code}
	if msg != "" {
		s["message"] = msg
	}
	return s
}

func nanos(t time.Time) string { return strconv.FormatInt(t.UnixNano(), 10) }

func setContent(attrs map[string]any, key string, v any) {
	if c := content(v); c != nil {
		attrs[key] = c
	}
}

// content keeps scalars as they are and JSON-encodes anything else, so
// structured content is recorded in full.
func content(v any) any {
	switch t := v.(type) {
	case nil:
		return nil
	case string, bool, int, int32, int64, float32, float64:
		return t
	case fmt.Stringer:
		if _, isErr := v.(error); !isErr {
			if b, err := json.Marshal(v); err == nil && string(b) != "{}" {
				return string(b)
			}
			return t.String()
		}
	case error:
		return t.Error()
	}
	b, err := json.Marshal(v)
	if err != nil {
		return fmt.Sprint(v)
	}
	return string(b)
}
