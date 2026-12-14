package axonpush

import (
	"errors"
	"fmt"
	"log/slog"
	"net/http"
	"net/url"
	"os"
	"strconv"
	"strings"
	"time"
)

// DefaultBaseURL is the hosted axonpush API.
const DefaultBaseURL = "https://api.axonpush.xyz"

const (
	defaultTimeout    = 30 * time.Second
	defaultMaxRetries = 3
)

// Client calls the axonpush API. It is safe for concurrent use; create one
// per process and share it.
type Client struct {
	services

	// Agents records agent runs, model calls and tool calls.
	Agents *Agents

	apiKey      string
	tenantID    string
	appID       string
	channelID   string
	environment string
	baseURL     *url.URL
	timeout     time.Duration
	maxRetries  int
	failOpen    bool
	redactKeys  []string
	httpClient  *http.Client
	userAgent   string
	traceSource TraceSource
	logger      *slog.Logger
	sleep       func(time.Duration) <-chan time.Time
}

// Option configures a Client.
type Option func(*config)

type config struct {
	apiKey, tenantID, appID, channelID, environment, baseURL *string
	timeout                                                  *time.Duration
	maxRetries                                               *int
	failOpen                                                 *bool
	redactKeys                                               []string
	redactSet                                                bool
	httpClient                                               *http.Client
	userAgent                                                string
	traceSource                                              TraceSource
	logger                                                   *slog.Logger
	lookupEnv                                                func(string) (string, bool)
}

// WithAPIKey sets the API key. ak_ keys are sent as x-axonpush-api-key and
// pt_ public ingest tokens as X-Public-Token. Default: AXONPUSH_API_KEY.
func WithAPIKey(key string) Option { return func(c *config) { c.apiKey = &key } }

// WithTenantID sets the optional organization id sent as x-tenant-id. API keys
// already name their organization, so this is rarely needed; when set it must
// match the key. Default: AXONPUSH_TENANT_ID, then AXONPUSH_ORG_ID.
func WithTenantID(id string) Option { return func(c *config) { c.tenantID = &id } }

// WithOrgID is an alias for WithTenantID.
func WithOrgID(id string) Option { return WithTenantID(id) }

// WithAppID sets the default app id. Default: AXONPUSH_APP_ID.
func WithAppID(id string) Option { return func(c *config) { c.appID = &id } }

// WithChannelID sets the default channel for published events. Without one
// the server uses the organization's default channel. Default: AXONPUSH_CHANNEL_ID.
func WithChannelID(id string) Option { return func(c *config) { c.channelID = &id } }

// WithEnvironment sets the environment slug sent as X-Axonpush-Environment.
// Default: AXONPUSH_ENVIRONMENT.
func WithEnvironment(env string) Option { return func(c *config) { c.environment = &env } }

// WithBaseURL sets the API base URL. Default: AXONPUSH_BASE_URL, then DefaultBaseURL.
func WithBaseURL(u string) Option { return func(c *config) { c.baseURL = &u } }

// WithTimeout bounds each API call, retries included. Default: AXONPUSH_TIMEOUT
// (seconds), then 30s.
func WithTimeout(d time.Duration) Option { return func(c *config) { c.timeout = &d } }

// WithMaxRetries sets how many times a retry-safe request is retried after a
// transient failure. Default: AXONPUSH_MAX_RETRIES, then 3.
func WithMaxRetries(n int) Option { return func(c *config) { c.maxRetries = &n } }

// WithFailOpen controls whether telemetry ingest (event publishing,
// observations, identify, logs and agent runs) swallows connection failures
// so an axonpush outage cannot take down the application. Management calls
// always return their errors. Default: AXONPUSH_FAIL_OPEN, then true.
func WithFailOpen(on bool) Option { return func(c *config) { c.failOpen = &on } }

// WithRedactKeys adds key names whose values are masked before telemetry
// leaves the process. Credentials are always masked. Default: AXONPUSH_REDACT_KEYS.
func WithRedactKeys(keys ...string) Option {
	return func(c *config) { c.redactKeys, c.redactSet = keys, true }
}

// WithHTTPClient sets the HTTP client. The SDK uses a shallow copy whose
// CheckRedirect refuses redirects, so the API key never leaves the configured host.
func WithHTTPClient(h *http.Client) Option { return func(c *config) { c.httpClient = h } }

// WithUserAgent appends a product token to the User-Agent header.
func WithUserAgent(ua string) Option { return func(c *config) { c.userAgent = ua } }

// WithTraceSource sets how the client finds the active trace in a context,
// for example the active OpenTelemetry span (see the otel module).
func WithTraceSource(src TraceSource) Option { return func(c *config) { c.traceSource = src } }

// WithLogger sets the logger used to report swallowed fail-open errors.
// Default: discard.
func WithLogger(l *slog.Logger) Option { return func(c *config) { c.logger = l } }

// WithoutEnvironmentVariables stops the client from reading AXONPUSH_*
// variables; only options apply.
func WithoutEnvironmentVariables() Option {
	return func(c *config) { c.lookupEnv = func(string) (string, bool) { return "", false } }
}

func withLookupEnv(f func(string) (string, bool)) Option {
	return func(c *config) { c.lookupEnv = f }
}

// New creates a Client. Options win over AXONPUSH_* environment variables,
// which win over defaults. A missing API key is not an error here; calls fail
// with ErrMissingAPIKey instead.
func New(opts ...Option) (*Client, error) {
	cfg := config{lookupEnv: os.LookupEnv}
	for _, o := range opts {
		o(&cfg)
	}
	env := func(name string) string {
		v, ok := cfg.lookupEnv(name)
		if !ok {
			return ""
		}
		return strings.TrimSpace(v)
	}
	pick := func(opt *string, names ...string) string {
		if opt != nil {
			return *opt
		}
		for _, n := range names {
			if v := env(n); v != "" {
				return v
			}
		}
		return ""
	}
	c := &Client{
		apiKey:      pick(cfg.apiKey, "AXONPUSH_API_KEY"),
		tenantID:    pick(cfg.tenantID, "AXONPUSH_TENANT_ID", "AXONPUSH_ORG_ID"),
		appID:       pick(cfg.appID, "AXONPUSH_APP_ID"),
		channelID:   pick(cfg.channelID, "AXONPUSH_CHANNEL_ID"),
		environment: pick(cfg.environment, "AXONPUSH_ENVIRONMENT"),
		timeout:     defaultTimeout,
		maxRetries:  defaultMaxRetries,
		failOpen:    true,
		traceSource: cfg.traceSource,
		logger:      cfg.logger,
		sleep:       time.After,
	}
	var errs []error
	base := pick(cfg.baseURL, "AXONPUSH_BASE_URL")
	if base == "" {
		base = DefaultBaseURL
	}
	u, err := url.Parse(strings.TrimRight(base, "/"))
	if err != nil || (u.Scheme != "http" && u.Scheme != "https") || u.Host == "" {
		errs = append(errs, fmt.Errorf("axonpush: invalid base URL %q", base))
	}
	c.baseURL = u

	if cfg.timeout != nil {
		c.timeout = *cfg.timeout
	} else if v := env("AXONPUSH_TIMEOUT"); v != "" {
		secs, err := strconv.ParseFloat(v, 64)
		if err != nil {
			errs = append(errs, fmt.Errorf("axonpush: AXONPUSH_TIMEOUT must be a number of seconds, got %q", v))
		} else {
			c.timeout = time.Duration(secs * float64(time.Second))
		}
	}
	if c.timeout <= 0 {
		errs = append(errs, errors.New("axonpush: timeout must be positive"))
	}
	if cfg.maxRetries != nil {
		c.maxRetries = *cfg.maxRetries
	} else if v := env("AXONPUSH_MAX_RETRIES"); v != "" {
		n, err := strconv.Atoi(v)
		if err != nil {
			errs = append(errs, fmt.Errorf("axonpush: AXONPUSH_MAX_RETRIES must be an integer, got %q", v))
		}
		c.maxRetries = n
	}
	if c.maxRetries < 0 {
		errs = append(errs, errors.New("axonpush: max retries must be zero or more"))
	}
	if cfg.failOpen != nil {
		c.failOpen = *cfg.failOpen
	} else if v := env("AXONPUSH_FAIL_OPEN"); v != "" {
		b, ok := parseBool(v)
		if !ok {
			errs = append(errs, fmt.Errorf("axonpush: AXONPUSH_FAIL_OPEN must be a boolean, got %q", v))
		}
		c.failOpen = b
	}
	if cfg.redactSet {
		c.redactKeys = cfg.redactKeys
	} else if v := env("AXONPUSH_REDACT_KEYS"); v != "" {
		for _, k := range strings.Split(v, ",") {
			if k = strings.TrimSpace(k); k != "" {
				c.redactKeys = append(c.redactKeys, k)
			}
		}
	}
	if len(errs) > 0 {
		return nil, errors.Join(errs...)
	}

	hc := http.DefaultClient
	if cfg.httpClient != nil {
		hc = cfg.httpClient
	}
	copied := *hc
	copied.CheckRedirect = func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse }
	c.httpClient = &copied
	c.userAgent = "axonpush-go/" + Version
	if cfg.userAgent != "" {
		c.userAgent += " " + cfg.userAgent
	}
	if c.logger == nil {
		c.logger = slog.New(slog.DiscardHandler)
	}
	c.initServices()
	c.Agents = &Agents{c: c}
	return c, nil
}

func parseBool(v string) (bool, bool) {
	switch strings.ToLower(v) {
	case "1", "true", "yes", "on":
		return true, true
	case "0", "false", "no", "off":
		return false, true
	}
	return false, false
}

// BaseURL returns the configured API base URL.
func (c *Client) BaseURL() string { return c.baseURL.String() }

// APIKey returns the configured API key, for exporters that authenticate the
// same way. Never log it.
func (c *Client) APIKey() string { return c.apiKey }

// ChannelID returns the default channel id, which may be empty.
func (c *Client) ChannelID() string { return c.channelID }

// AppID returns the default app id, which may be empty.
func (c *Client) AppID() string { return c.appID }

// Environment returns the default environment slug, which may be empty.
func (c *Client) Environment() string { return c.environment }

// RedactKeys returns the extra key names masked in telemetry.
func (c *Client) RedactKeys() []string { return append([]string(nil), c.redactKeys...) }

// Redact returns a copy of v with credentials masked, using this client's
// extra redaction keys. See MaskCredentials.
func (c *Client) Redact(v any) any { return MaskCredentials(v, c.redactKeys...) }
