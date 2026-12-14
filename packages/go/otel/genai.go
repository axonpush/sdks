package axonpushotel

import (
	"context"
	"encoding/json"
	"fmt"

	axonpush "github.com/axonpush/sdks/packages/go"
	"go.opentelemetry.io/otel/attribute"
	"go.opentelemetry.io/otel/trace"
)

// GenAISpan describes a GenAI operation for StartGenAISpan.
type GenAISpan struct {
	// Operation is gen_ai.operation.name, e.g. "chat" or "execute_tool".
	Operation string
	// RequestModel is gen_ai.request.model.
	RequestModel string
	// Provider is recorded as gen_ai.provider.name and gen_ai.system.
	Provider string
	// AgentName is gen_ai.agent.name.
	AgentName string
	// Name overrides the span name, which defaults to "{Operation} {RequestModel}".
	Name string
}

// StartGenAISpan starts a client span for a GenAI operation, named per the
// semantic conventions. The caller ends it.
func StartGenAISpan(ctx context.Context, tracer trace.Tracer, s GenAISpan) (context.Context, trace.Span) {
	name := s.Name
	if name == "" {
		name = s.Operation + " " + s.RequestModel
	}
	attrs := []attribute.KeyValue{
		attribute.String("gen_ai.operation.name", s.Operation),
		attribute.String("gen_ai.request.model", s.RequestModel),
	}
	if s.Provider != "" {
		attrs = append(attrs, attribute.String("gen_ai.system", s.Provider), attribute.String("gen_ai.provider.name", s.Provider))
	}
	if s.AgentName != "" {
		attrs = append(attrs, attribute.String("gen_ai.agent.name", s.AgentName))
	}
	return tracer.Start(ctx, name, trace.WithSpanKind(trace.SpanKindClient), trace.WithAttributes(attrs...))
}

// Response holds GenAI response and usage attributes. Zero fields are skipped.
type Response struct {
	ResponseModel    string
	FinishReasons    []string
	InputTokens      int64
	OutputTokens     int64
	ReasoningTokens  int64
	CacheReadTokens  int64
	CacheWriteTokens int64
}

// RecordResponse sets response and usage attributes on span.
func RecordResponse(span trace.Span, r Response) {
	var attrs []attribute.KeyValue
	if r.ResponseModel != "" {
		attrs = append(attrs, attribute.String("gen_ai.response.model", r.ResponseModel))
	}
	if len(r.FinishReasons) > 0 {
		attrs = append(attrs, attribute.StringSlice("gen_ai.response.finish_reasons", r.FinishReasons))
	}
	for k, v := range map[string]int64{
		"gen_ai.usage.input_tokens":                r.InputTokens,
		"gen_ai.usage.output_tokens":               r.OutputTokens,
		"gen_ai.usage.reasoning.output_tokens":     r.ReasoningTokens,
		"gen_ai.usage.cache_read.input_tokens":     r.CacheReadTokens,
		"gen_ai.usage.cache_creation.input_tokens": r.CacheWriteTokens,
	} {
		if v != 0 {
			attrs = append(attrs, attribute.Int64(k, v))
		}
	}
	span.SetAttributes(attrs...)
}

// Content holds GenAI content. Strings are recorded as given; other values
// are JSON-encoded. Nil fields are skipped.
type Content struct {
	InputMessages      any
	OutputMessages     any
	SystemInstructions any
	ToolDefinitions    any
	ToolCallArguments  any
	ToolCallResult     any
}

// RecordContent records content on span in full under the semantic
// convention attribute names (gen_ai.input.messages, gen_ai.output.messages,
// gen_ai.system_instructions, gen_ai.tool.definitions,
// gen_ai.tool.call.arguments, gen_ai.tool.call.result). Only credentials are
// masked; redactKeys names extra keys to mask.
func RecordContent(span trace.Span, c Content, redactKeys ...string) {
	for _, f := range []struct {
		key string
		val any
	}{
		{"gen_ai.input.messages", c.InputMessages},
		{"gen_ai.output.messages", c.OutputMessages},
		{"gen_ai.system_instructions", c.SystemInstructions},
		{"gen_ai.tool.definitions", c.ToolDefinitions},
		{"gen_ai.tool.call.arguments", c.ToolCallArguments},
		{"gen_ai.tool.call.result", c.ToolCallResult},
	} {
		if f.val == nil {
			continue
		}
		masked := axonpush.MaskCredentials(f.val, redactKeys...)
		if s, ok := masked.(string); ok {
			span.SetAttributes(attribute.String(f.key, s))
			continue
		}
		b, err := json.Marshal(masked)
		if err != nil {
			span.SetAttributes(attribute.String(f.key, fmt.Sprint(masked)))
			continue
		}
		span.SetAttributes(attribute.String(f.key, string(b)))
	}
}

func attributeOf(k string, v any) attribute.KeyValue {
	switch t := v.(type) {
	case string:
		return attribute.String(k, t)
	case bool:
		return attribute.Bool(k, t)
	case int:
		return attribute.Int(k, t)
	case int64:
		return attribute.Int64(k, t)
	case float64:
		return attribute.Float64(k, t)
	}
	b, err := json.Marshal(v)
	if err != nil {
		return attribute.String(k, fmt.Sprint(v))
	}
	return attribute.String(k, string(b))
}
