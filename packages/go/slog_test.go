package axonpush

import (
	"bytes"
	"context"
	"errors"
	"log/slog"
	"net/http"
	"strings"
	"testing"
	"time"
)

func TestLogHandler(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	var console bytes.Buffer
	h := NewLogHandler(c, &LogHandlerOptions{AddSource: true, ChannelID: "logs", Next: slog.NewTextHandler(&console, nil)})
	log := slog.New(h).With("service", "billing").WithGroup("req")

	active := SpanContext{TraceID: NewTraceID(), SpanID: NewSpanID()}
	ctx := ContextWithSpan(context.Background(), active)
	log.InfoContext(ctx, "charged", "amount", 42, "token", "Bearer secret-value", slog.Group("card", "brand", "visa"))
	log.ErrorContext(ctx, "failed", "err", errors.New("card declined"))
	log.Debug("hidden")

	if err := h.Close(context.Background()); err != nil {
		t.Fatal(err)
	}
	all := rec.byType(EventAppLog)
	if len(all) != 2 {
		t.Fatalf("published %d logs", len(all))
	}
	info := all[0].Body
	if info["traceId"] != active.TraceID || info["spanId"] != active.SpanID || info["channel_id"] != "logs" {
		t.Errorf("log joins the active span: %v", info)
	}
	p := info["payload"].(map[string]any)
	attrs := p["attributes"].(map[string]any)
	if p["severityText"] != "INFO" || p["severityNumber"] != float64(9) || p["body"] != "charged" {
		t.Errorf("payload %v", p)
	}
	if attrs["service"] != "billing" || attrs["req.amount"] != float64(42) || attrs["req.card.brand"] != "visa" || attrs["req.token"] != Redacted {
		t.Errorf("attributes %v", attrs)
	}
	if attrs["code.function"] == nil || !strings.HasSuffix(attrs["code.filepath"].(string), "slog_test.go") {
		t.Errorf("source %v", attrs)
	}
	errAttrs := all[1].Body["payload"].(map[string]any)["attributes"].(map[string]any)
	if errAttrs["exception.message"] != "card declined" || errAttrs["exception.type"] != "*errors.errorString" {
		t.Errorf("error attributes %v", errAttrs)
	}
	if !strings.Contains(console.String(), "msg=charged") || !strings.Contains(console.String(), "req.amount=42") {
		t.Errorf("console handler not forwarded: %s", console.String())
	}
	log.Info("after close")
	if len(rec.byType(EventAppLog)) != 2 {
		t.Error("records after Close must not be published")
	}
}

func TestLogHandlerWithoutSpanStartsTrace(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	h := NewLogHandler(c, &LogHandlerOptions{Level: slog.LevelWarn, EventType: EventAgentLog})
	slog.New(h).Info("ignored")
	slog.New(h).Warn("kept")
	ctx, cancel := context.WithTimeout(context.Background(), 2*time.Second)
	defer cancel()
	if err := h.Flush(ctx); err != nil {
		t.Fatal(err)
	}
	all := rec.byType(EventAgentLog)
	if len(all) != 1 || !hex32.MatchString(all[0].Body["traceId"].(string)) {
		t.Fatalf("logs %+v", all)
	}
	_ = h.Close(ctx)
}

func TestLogHandlerDoesNotLoopOnFailOpen(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		conn, _, err := w.(http.Hijacker).Hijack()
		if err == nil {
			_ = conn.Close()
		}
	})
	c, _ := testClient(t, srv.URL, WithMaxRetries(0))
	h := NewLogHandler(c, nil)
	c.logger = slog.New(h)
	slog.New(h).Info("one")
	_ = h.Close(context.Background())
	if n := len(rec.all()); n != 1 {
		t.Fatalf("sent %d requests; the handler must not log its own failures", n)
	}
}

func TestSeverity(t *testing.T) {
	cases := map[slog.Level]string{slog.LevelDebug - 4: "TRACE", slog.LevelDebug: "DEBUG", slog.LevelInfo: "INFO", slog.LevelWarn: "WARN", slog.LevelError: "ERROR", slog.LevelError + 4: "FATAL"}
	for l, want := range cases {
		if _, got := severity(l); got != want {
			t.Errorf("severity(%v) = %s, want %s", l, got, want)
		}
	}
	if n, _ := severity(slog.LevelError); n != 17 {
		t.Errorf("error severity number %d", n)
	}
}
