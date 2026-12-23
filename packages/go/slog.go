package axonpush

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"log/slog"
	"runtime"
	"strconv"
	"sync"
	"sync/atomic"
	"time"
)

// LogHandlerOptions configures a LogHandler.
type LogHandlerOptions struct {
	// Level is the minimum level published. Default: slog.LevelInfo.
	Level slog.Leveler
	// ChannelID routes log events. Defaults to the client's channel.
	ChannelID string
	// AgentID is set on every log event.
	AgentID string
	// EventType defaults to EventAppLog. Use EventAgentLog for agent logs.
	EventType EventType
	// QueueSize bounds records waiting to be sent. When full, new records are
	// dropped. Default: 1024.
	QueueSize int
	// FlushInterval is how long a record may wait for others to share its
	// request. Default: 200ms.
	FlushInterval time.Duration
	// ShutdownTimeout bounds Flush and Close when their context has no
	// deadline. Default: 5s.
	ShutdownTimeout time.Duration
	// AddSource records code.filepath, code.lineno and code.function.
	AddSource bool
	// Next, when set, also receives every record, e.g. a console handler.
	Next slog.Handler
}

// LogHandler is a slog.Handler that publishes records as app.log events.
// Records are bound to the active span of the context they are logged with
// (so they appear in that trace) and sent in batches by a background
// goroutine, so logging never waits on the network. Call Close at shutdown to
// flush. Records that could not be delivered are counted by Dropped and
// Failed, and reported to the client's logger at most every 10 seconds.
type LogHandler struct {
	sink   *logSink
	opts   LogHandlerOptions
	attrs  []slog.Attr
	prefix string
	next   slog.Handler
}

type logSink struct {
	c        *Client
	linger   time.Duration
	queue    chan queuedLog
	kick     chan struct{}
	flushing atomic.Int64
	pending  atomic.Int64
	dropped  atomic.Int64
	failed   atomic.Int64
	closed   atomic.Bool
	once     sync.Once
	done     chan struct{}
	mu       sync.Mutex
	ctx      context.Context
	cancel   context.CancelFunc
	warnedAt time.Time
}

type queuedLog struct {
	body *EventBody
	env  string
}

const lossWarningInterval = 10 * time.Second

type internalKey struct{}

func internal(ctx context.Context) bool { return ctx.Value(internalKey{}) != nil }

// NewLogHandler returns a handler publishing through c. opts may be nil.
func NewLogHandler(c *Client, opts *LogHandlerOptions) *LogHandler {
	var o LogHandlerOptions
	if opts != nil {
		o = *opts
	}
	if o.Level == nil {
		o.Level = slog.LevelInfo
	}
	if o.EventType == "" {
		o.EventType = EventAppLog
	}
	if o.QueueSize <= 0 {
		o.QueueSize = 1024
	}
	if o.FlushInterval <= 0 {
		o.FlushInterval = 200 * time.Millisecond
	}
	if o.ShutdownTimeout <= 0 {
		o.ShutdownTimeout = 5 * time.Second
	}
	s := &logSink{c: c, linger: o.FlushInterval, queue: make(chan queuedLog, o.QueueSize), kick: make(chan struct{}, 1), done: make(chan struct{})}
	s.ctx, s.cancel = context.WithCancel(context.WithValue(context.Background(), internalKey{}, true))
	go s.run()
	return &LogHandler{sink: s, opts: o, next: o.Next}
}

func (s *logSink) run() {
	defer close(s.done)
	defer s.cancel()
	for first := range s.queue {
		batch := s.collect(first)
		s.deliver(batch)
		s.pending.Add(-int64(len(batch)))
	}
}

// collect fills a batch until it is full, its first record has waited for the
// linger interval, or someone is flushing.
func (s *logSink) collect(first queuedLog) []queuedLog {
	batch := []queuedLog{first}
	linger := time.NewTimer(s.linger)
	defer linger.Stop()
	for len(batch) < maxBatchEvents {
		select {
		case q, ok := <-s.queue:
			if !ok {
				return batch
			}
			batch = append(batch, q)
			continue
		default:
		}
		if s.flushing.Load() > 0 {
			return batch
		}
		select {
		case q, ok := <-s.queue:
			if !ok {
				return batch
			}
			batch = append(batch, q)
		case <-s.kick:
		case <-linger.C:
			return batch
		}
	}
	return batch
}

func (s *logSink) deliver(batch []queuedLog) {
	var chunk []json.RawMessage
	env, size := batch[0].env, 0
	send := func() {
		if len(chunk) > 0 {
			lost, err := s.c.sendBatch(s.ctx, chunk, env)
			s.lose(lost, err)
		}
		chunk, size = nil, 0
	}
	for _, q := range batch {
		raw, err := json.Marshal(q.body)
		if err != nil {
			s.lose(1, err)
			continue
		}
		if q.env != env || size+len(raw) > maxBatchBytes {
			send()
			env = q.env
		}
		chunk = append(chunk, raw)
		size += len(raw) + 1
	}
	send()
}

func (s *logSink) lose(n int, cause error) {
	if n == 0 {
		return
	}
	if s.ctx.Err() != nil {
		s.dropped.Add(int64(n))
	} else {
		s.failed.Add(int64(n))
	}
	s.mu.Lock()
	quiet := time.Since(s.warnedAt) < lossWarningInterval
	if !quiet {
		s.warnedAt = time.Now()
	}
	s.mu.Unlock()
	if !quiet {
		s.c.logger.WarnContext(context.WithoutCancel(s.ctx), "axonpush log records lost", "failed", s.failed.Load(), "dropped", s.dropped.Load(), "error", cause)
	}
}

// Enabled reports whether records at level are published or forwarded.
func (h *LogHandler) Enabled(ctx context.Context, level slog.Level) bool {
	if h.next != nil && h.next.Enabled(ctx, level) {
		return true
	}
	return level >= h.opts.Level.Level() && !internal(ctx) && !h.sink.closed.Load()
}

// Handle publishes r and forwards it to Next.
func (h *LogHandler) Handle(ctx context.Context, r slog.Record) error {
	var nextErr error
	if h.next != nil && h.next.Enabled(ctx, r.Level) {
		nextErr = h.next.Handle(ctx, r)
	}
	if r.Level < h.opts.Level.Level() || internal(ctx) {
		return nextErr
	}
	attrs := map[string]any{}
	for _, a := range h.attrs {
		addAttr(attrs, "", a)
	}
	r.Attrs(func(a slog.Attr) bool {
		addAttr(attrs, h.prefix, a)
		return true
	})
	if h.opts.AddSource && r.PC != 0 {
		f, _ := runtime.CallersFrames([]uintptr{r.PC}).Next()
		attrs["code.filepath"] = f.File
		attrs["code.lineno"] = f.Line
		attrs["code.function"] = f.Function
	}
	num, text := severity(r.Level)
	t := r.Time
	if t.IsZero() {
		t = time.Now()
	}
	payload := map[string]any{
		"severityNumber": num,
		"severityText":   text,
		"body":           r.Message,
		"timeUnixNano":   strconv.FormatInt(t.UnixNano(), 10),
		"attributes":     attrs,
	}
	body, env, err := h.sink.c.prepareEvent(ctx, PublishParams{
		Identifier: "slog",
		ChannelID:  h.opts.ChannelID,
		AgentID:    h.opts.AgentID,
		EventType:  h.opts.EventType,
		OccurredAt: t,
		Payload:    payload,
		Metadata:   map[string]any{"framework": "log/slog"},
	})
	if err != nil {
		h.sink.lose(1, err)
		return nextErr
	}
	h.sink.enqueue(queuedLog{body: body, env: env})
	return nextErr
}

func (s *logSink) enqueue(q queuedLog) {
	if !s.offer(q) {
		s.dropped.Add(1)
	}
}

func (s *logSink) offer(q queuedLog) bool {
	s.mu.Lock()
	defer s.mu.Unlock()
	if s.closed.Load() {
		return false
	}
	s.pending.Add(1)
	select {
	case s.queue <- q:
		return true
	default:
		s.pending.Add(-1)
		return false
	}
}

// WithAttrs returns a handler whose records include attrs.
func (h *LogHandler) WithAttrs(attrs []slog.Attr) slog.Handler {
	if len(attrs) == 0 {
		return h
	}
	cp := *h
	cp.attrs = append([]slog.Attr(nil), h.attrs...)
	for _, a := range attrs {
		if h.prefix != "" {
			a = slog.Attr{Key: h.prefix + a.Key, Value: a.Value}
		}
		cp.attrs = append(cp.attrs, a)
	}
	if h.next != nil {
		cp.next = h.next.WithAttrs(attrs)
	}
	return &cp
}

// WithGroup returns a handler that prefixes later attribute keys with name.
func (h *LogHandler) WithGroup(name string) slog.Handler {
	if name == "" {
		return h
	}
	cp := *h
	cp.prefix = h.prefix + name + "."
	if h.next != nil {
		cp.next = h.next.WithGroup(name)
	}
	return &cp
}

// Dropped returns how many records were never sent: the queue was full, or
// the handler was closed before they could go out.
func (h *LogHandler) Dropped() int64 { return h.sink.dropped.Load() }

// Failed returns how many records were lost because axonpush refused them or
// could not be reached.
func (h *LogHandler) Failed() int64 { return h.sink.failed.Load() }

// Flush sends queued records and waits for them until ctx is done, or for
// ShutdownTimeout when ctx has no deadline. Records it could not wait for stay
// queued.
func (h *LogHandler) Flush(ctx context.Context) error {
	ctx, cancel := withDefaultDeadline(ctx, h.opts.ShutdownTimeout)
	defer cancel()
	h.sink.flushing.Add(1)
	defer h.sink.flushing.Add(-1)
	select {
	case h.sink.kick <- struct{}{}:
	default:
	}
	t := time.NewTicker(5 * time.Millisecond)
	defer t.Stop()
	for h.sink.pending.Load() > 0 {
		select {
		case <-ctx.Done():
			return ctx.Err()
		case <-t.C:
		}
	}
	return nil
}

// Close stops accepting records and waits for queued ones until ctx is done,
// or for ShutdownTimeout when ctx has no deadline. It then abandons whatever
// is left, counts it in Dropped and returns the context's error. It is safe
// to call more than once; handlers derived with WithAttrs or WithGroup share
// the queue.
func (h *LogHandler) Close(ctx context.Context) error {
	h.sink.once.Do(func() {
		h.sink.mu.Lock()
		h.sink.closed.Store(true)
		close(h.sink.queue)
		h.sink.mu.Unlock()
	})
	ctx, cancel := withDefaultDeadline(ctx, h.opts.ShutdownTimeout)
	defer cancel()
	select {
	case <-h.sink.done:
		return nil
	case <-ctx.Done():
	}
	h.sink.cancel()
	// Cancelled sends return at once; the grace only matters for an HTTP
	// client that ignores cancellation.
	select {
	case <-h.sink.done:
	case <-time.After(250 * time.Millisecond):
	}
	return ctx.Err()
}

func severity(l slog.Level) (int, string) {
	n := min(max(9+int(l), 1), 24)
	switch {
	case l < slog.LevelDebug:
		return n, "TRACE"
	case l < slog.LevelInfo:
		return n, "DEBUG"
	case l < slog.LevelWarn:
		return n, "INFO"
	case l < slog.LevelError:
		return n, "WARN"
	case l < slog.LevelError+4:
		return n, "ERROR"
	}
	return n, "FATAL"
}

func addAttr(dst map[string]any, prefix string, a slog.Attr) {
	v := a.Value.Resolve()
	if a.Key == "" && v.Kind() != slog.KindGroup {
		return
	}
	key := prefix + a.Key
	switch v.Kind() {
	case slog.KindGroup:
		p := prefix
		if a.Key != "" {
			p = key + "."
		}
		for _, g := range v.Group() {
			addAttr(dst, p, g)
		}
	case slog.KindString:
		dst[key] = v.String()
	case slog.KindInt64:
		dst[key] = v.Int64()
	case slog.KindUint64:
		dst[key] = v.Uint64()
	case slog.KindFloat64:
		dst[key] = v.Float64()
	case slog.KindBool:
		dst[key] = v.Bool()
	case slog.KindDuration:
		dst[key] = v.Duration().String()
	case slog.KindTime:
		dst[key] = v.Time().UTC().Format(time.RFC3339Nano)
	default:
		x := v.Any()
		if err, ok := x.(error); ok {
			dst[key] = err.Error()
			if _, set := dst["exception.message"]; !set {
				dst["exception.type"] = errorType(err)
				dst["exception.message"] = err.Error()
			}
			return
		}
		dst[key] = content(x)
	}
}

func errorType(err error) string {
	for {
		u := errors.Unwrap(err)
		if u == nil {
			return fmt.Sprintf("%T", err)
		}
		if _, wrapped := err.(interface{ Unwrap() error }); wrapped && fmt.Sprintf("%T", err) == "*fmt.wrapError" {
			err = u
			continue
		}
		return fmt.Sprintf("%T", err)
	}
}
