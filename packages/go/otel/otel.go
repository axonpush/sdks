// Package axonpushotel exports OpenTelemetry traces to axonpush and records
// GenAI semantic-convention attributes.
//
// Spans are sent as OTLP/HTTP protobuf to {base URL}/v1/traces with gzip
// compression, authenticated with the x-axonpush-api-key header and routed
// with X-Axonpush-Channel when a channel is configured (otherwise the server
// picks a default channel). Spans follow the GenAI semantic conventions, so
// they are portable to any OTLP backend.
//
// It lives in its own module so the core axonpush client has no
// dependencies.
package axonpushotel

import (
	"context"
	"errors"
	"net/http"
	"os"
	"strings"
	"time"

	axonpush "github.com/axonpush/sdks/packages/go"
	"go.opentelemetry.io/otel"
	"go.opentelemetry.io/otel/attribute"
	"go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp"
	"go.opentelemetry.io/otel/sdk/resource"
	sdktrace "go.opentelemetry.io/otel/sdk/trace"
	semconv "go.opentelemetry.io/otel/semconv/v1.26.0"
	"go.opentelemetry.io/otel/trace"
)

// Config configures the exporter. Empty fields fall back to Client, then to
// the AXONPUSH_* environment variables, then to defaults.
type Config struct {
	// Client supplies the base URL, API key, channel, environment and extra
	// redaction keys, and makes spans carry its request context attributes.
	Client *axonpush.Client
	// BaseURL of the axonpush API. Spans go to BaseURL + "/v1/traces".
	BaseURL string
	// APIKey authenticates the export.
	APIKey string
	// ChannelID routes spans; optional.
	ChannelID string
	// Environment is sent as X-Axonpush-Environment and recorded as
	// deployment.environment.name on a new provider's resource.
	Environment string
	// ServiceName and ServiceVersion describe a new provider's resource.
	ServiceName    string
	ServiceVersion string
	// TracerProvider receives the exporter. When nil, the global provider is
	// used if it is an SDK provider; otherwise a new one is created and
	// registered globally.
	TracerProvider *sdktrace.TracerProvider
	// HTTPClient sends exports. A shallow copy that never follows redirects is used.
	HTTPClient *http.Client
	// BatchOptions tune the batch span processor.
	BatchOptions []sdktrace.BatchSpanProcessorOption
}

func (c Config) resolve() (Config, error) {
	env := func(k string) string { return strings.TrimSpace(os.Getenv(k)) }
	first := func(vals ...string) string {
		for _, v := range vals {
			if v != "" {
				return v
			}
		}
		return ""
	}
	var base, key, channel, environment string
	if c.Client != nil {
		base, key, channel, environment = c.Client.BaseURL(), c.Client.APIKey(), c.Client.ChannelID(), c.Client.Environment()
	}
	c.BaseURL = strings.TrimRight(first(c.BaseURL, base, env("AXONPUSH_BASE_URL"), axonpush.DefaultBaseURL), "/")
	c.APIKey = first(c.APIKey, key, env("AXONPUSH_API_KEY"))
	c.ChannelID = first(c.ChannelID, channel, env("AXONPUSH_CHANNEL_ID"))
	c.Environment = first(c.Environment, environment, env("AXONPUSH_ENVIRONMENT"))
	if c.APIKey == "" {
		return c, axonpush.ErrMissingAPIKey
	}
	return c, nil
}

// NewExporter returns an OTLP/HTTP span exporter for axonpush.
func NewExporter(ctx context.Context, cfg Config) (sdktrace.SpanExporter, error) {
	cfg, err := cfg.resolve()
	if err != nil {
		return nil, err
	}
	headers := map[string]string{}
	if strings.HasPrefix(cfg.APIKey, "pt_") {
		headers["X-Public-Token"] = cfg.APIKey
	} else {
		headers["x-axonpush-api-key"] = cfg.APIKey
	}
	if cfg.ChannelID != "" {
		headers["X-Axonpush-Channel"] = cfg.ChannelID
	}
	if cfg.Environment != "" {
		headers["X-Axonpush-Environment"] = cfg.Environment
	}
	hc := http.DefaultClient
	if cfg.HTTPClient != nil {
		hc = cfg.HTTPClient
	}
	copied := *hc
	copied.CheckRedirect = func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse }
	if copied.Timeout == 0 {
		copied.Timeout = 10 * time.Second
	}
	return otlptracehttp.New(ctx,
		otlptracehttp.WithEndpointURL(cfg.BaseURL+"/v1/traces"),
		otlptracehttp.WithHeaders(headers),
		otlptracehttp.WithCompression(otlptracehttp.GzipCompression),
		otlptracehttp.WithHTTPClient(&copied),
	)
}

// Telemetry is the exporter installed by Install.
type Telemetry struct {
	// Provider is the tracer provider the exporter is attached to.
	Provider  *sdktrace.TracerProvider
	processor sdktrace.SpanProcessor
	owned     bool
}

// Install attaches an axonpush exporter to a tracer provider (see
// Config.TracerProvider) and returns a handle for flushing and shutdown. An
// application that already owns OpenTelemetry keeps its provider and
// instrumentation; it only gains the exporter.
//
// Do not also record the same model call through Client.Agents and a GenAI
// span: pick one plane per operation, or it is recorded twice.
func Install(ctx context.Context, cfg Config) (*Telemetry, error) {
	exp, err := NewExporter(ctx, cfg)
	if err != nil {
		return nil, err
	}
	resolved, _ := cfg.resolve()
	processor := sdktrace.NewBatchSpanProcessor(exp, cfg.BatchOptions...)
	t := &Telemetry{processor: processor}
	tp := cfg.TracerProvider
	if tp == nil {
		if global, ok := otel.GetTracerProvider().(*sdktrace.TracerProvider); ok {
			tp = global
		}
	}
	if tp == nil {
		attrs := []attribute.KeyValue{}
		if cfg.ServiceName != "" {
			attrs = append(attrs, semconv.ServiceName(cfg.ServiceName))
		}
		if cfg.ServiceVersion != "" {
			attrs = append(attrs, semconv.ServiceVersion(cfg.ServiceVersion))
		}
		if resolved.Environment != "" {
			attrs = append(attrs, attribute.String("deployment.environment.name", resolved.Environment))
		}
		res, err := resource.Merge(resource.Default(), resource.NewSchemaless(attrs...))
		if err != nil {
			return nil, err
		}
		tp = sdktrace.NewTracerProvider(sdktrace.WithResource(res))
		otel.SetTracerProvider(tp)
		t.owned = true
	}
	tp.RegisterSpanProcessor(requestContextProcessor{})
	tp.RegisterSpanProcessor(processor)
	t.Provider = tp
	return t, nil
}

// Tracer returns a tracer from the provider. name defaults to "axonpush".
func (t *Telemetry) Tracer(name string) trace.Tracer {
	if name == "" {
		name = "axonpush"
	}
	return t.Provider.Tracer(name)
}

// Flush exports buffered spans. Call it at the end of each invocation on
// serverless hosts, where the process is frozen between calls.
func (t *Telemetry) Flush(ctx context.Context) error { return t.processor.ForceFlush(ctx) }

// Shutdown flushes and stops the exporter. When Install created the
// provider, it is shut down too.
func (t *Telemetry) Shutdown(ctx context.Context) error {
	t.Provider.UnregisterSpanProcessor(t.processor)
	err := t.processor.Shutdown(ctx)
	if t.owned {
		err = errors.Join(err, t.Provider.Shutdown(ctx))
	}
	return err
}

// TraceSource reports the active OpenTelemetry span, so events, logs and
// agent runs published by an axonpush client join it:
//
//	client, err := axonpush.New(axonpush.WithTraceSource(axonpushotel.TraceSource))
func TraceSource(ctx context.Context) (axonpush.SpanContext, bool) {
	sc := trace.SpanContextFromContext(ctx)
	if !sc.IsValid() {
		return axonpush.SpanContext{}, false
	}
	return axonpush.SpanContext{TraceID: sc.TraceID().String(), SpanID: sc.SpanID().String()}, true
}

// requestContextProcessor copies the axonpush request context onto spans.
type requestContextProcessor struct{}

func (requestContextProcessor) OnStart(ctx context.Context, s sdktrace.ReadWriteSpan) {
	rc, ok := axonpush.RequestContextFrom(ctx)
	if !ok {
		return
	}
	for k, v := range rc.Attributes() {
		s.SetAttributes(attributeOf(k, v))
	}
	for kind, id := range rc.Subjects {
		s.SetAttributes(attribute.String("axonpush.subject."+kind, id))
	}
}

func (requestContextProcessor) OnEnd(sdktrace.ReadOnlySpan)      {}
func (requestContextProcessor) Shutdown(context.Context) error   { return nil }
func (requestContextProcessor) ForceFlush(context.Context) error { return nil }
