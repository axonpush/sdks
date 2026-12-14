package axonpush

import (
	"context"
	"crypto/rand"
	"crypto/sha256"
	"encoding/hex"
	"strings"
)

// SpanContext identifies a W3C trace (32 lowercase hex characters) and a
// span within it (16 lowercase hex characters).
type SpanContext struct {
	TraceID string
	SpanID  string
}

// Valid reports whether both ids are well-formed and non-zero.
func (s SpanContext) Valid() bool { return validHex(s.TraceID, 32) && validHex(s.SpanID, 16) }

// TraceSource returns the span active in ctx, if any. The otel module provides
// one that reads the active OpenTelemetry span.
type TraceSource func(ctx context.Context) (SpanContext, bool)

type spanKey struct{}

// ContextWithSpan returns a context in which sc is the active span. Events,
// logs and API calls made with it join sc's trace.
func ContextWithSpan(ctx context.Context, sc SpanContext) context.Context {
	return context.WithValue(ctx, spanKey{}, sc)
}

// SpanFromContext returns the span set by ContextWithSpan or an agent run.
func SpanFromContext(ctx context.Context) (SpanContext, bool) {
	sc, ok := ctx.Value(spanKey{}).(SpanContext)
	return sc, ok && validHex(sc.TraceID, 32)
}

// activeTrace returns the span set on ctx by this SDK, else the one reported
// by the configured TraceSource.
func (c *Client) activeTrace(ctx context.Context) (SpanContext, bool) {
	if sc, ok := SpanFromContext(ctx); ok {
		return sc, true
	}
	if c != nil && c.traceSource != nil {
		if sc, ok := c.traceSource(ctx); ok && validHex(sc.TraceID, 32) {
			return sc, true
		}
	}
	return SpanContext{}, false
}

// NewTraceID returns a random W3C trace id.
func NewTraceID() string { return randomHex(16) }

func newSpanID() string { return randomHex(8) }

// NewSpanID returns a random W3C span id.
func NewSpanID() string { return newSpanID() }

func randomHex(n int) string {
	b := make([]byte, n)
	for {
		_, _ = rand.Read(b)
		for _, v := range b {
			if v != 0 {
				return hex.EncodeToString(b)
			}
		}
	}
}

func validHex(s string, n int) bool {
	if len(s) != n || strings.Trim(s, "0") == "" {
		return false
	}
	for _, r := range s {
		if (r < '0' || r > '9') && (r < 'a' || r > 'f') {
			return false
		}
	}
	return true
}

// NormalizeTraceID converts a trace id to the W3C form. UUIDs and upper-case
// hex are compacted; any other string is hashed to a stable 32-hex id.
func NormalizeTraceID(id string) string {
	compact := strings.ToLower(strings.ReplaceAll(id, "-", ""))
	if validHex(compact, 32) {
		return compact
	}
	sum := sha256.Sum256([]byte(id))
	return hex.EncodeToString(sum[:16])
}
