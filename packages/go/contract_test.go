package axonpush

import (
	"context"
	"encoding/json"
	"errors"
	"os"
	"path/filepath"
	"reflect"
	"strings"
	"testing"
	"time"
)

func readContract(name string) ([]byte, error) {
	return os.ReadFile(filepath.Join("..", "..", "contract", name))
}

func TestContractEnv(t *testing.T) {
	var fx struct {
		Variables map[string]struct {
			Default any      `json:"default"`
			Unit    string   `json:"unit"`
			Aliases []string `json:"aliases"`
		} `json:"variables"`
		Retry struct {
			BackoffMs []int `json:"backoffMs"`
			RetryOn   []any `json:"retryOn"`
		} `json:"retry"`
	}
	readFixture(t, "env.json", &fx)

	c, err := New(withLookupEnv(noEnv))
	if err != nil {
		t.Fatal(err)
	}
	if got := fx.Variables["AXONPUSH_BASE_URL"].Default; c.BaseURL() != got {
		t.Errorf("base URL default %q, fixture %v", c.BaseURL(), got)
	}
	if fx.Variables["AXONPUSH_TIMEOUT"].Unit != "seconds" || c.timeout != time.Duration(fx.Variables["AXONPUSH_TIMEOUT"].Default.(float64))*time.Second {
		t.Errorf("timeout default %v", c.timeout)
	}
	if float64(c.maxRetries) != fx.Variables["AXONPUSH_MAX_RETRIES"].Default.(float64) {
		t.Errorf("max retries default %d", c.maxRetries)
	}
	if c.failOpen != fx.Variables["AXONPUSH_FAIL_OPEN"].Default.(bool) {
		t.Errorf("fail-open default %v", c.failOpen)
	}
	if !reflect.DeepEqual(fx.Variables["AXONPUSH_TENANT_ID"].Aliases, []string{"AXONPUSH_ORG_ID"}) {
		t.Errorf("tenant aliases %v", fx.Variables["AXONPUSH_TENANT_ID"].Aliases)
	}
	if len(fx.Retry.BackoffMs) != len(RetryBackoff) {
		t.Fatalf("backoff ladder length %d, fixture %d", len(RetryBackoff), len(fx.Retry.BackoffMs))
	}
	for i, ms := range fx.Retry.BackoffMs {
		if RetryBackoff[i] != time.Duration(ms)*time.Millisecond {
			t.Errorf("backoff[%d] = %v, fixture %dms", i, RetryBackoff[i], ms)
		}
	}
	for _, code := range fx.Retry.RetryOn {
		var e *Error
		if s, ok := code.(float64); ok {
			e = &Error{StatusCode: int(s)}
		} else {
			e = &Error{Err: errors.New("dial")}
		}
		if !e.Retryable() {
			t.Errorf("%v should be retryable", code)
		}
	}
}

func TestContractErrors(t *testing.T) {
	var fx struct {
		Mapping []struct {
			Status    int    `json:"status"`
			Name      string `json:"name"`
			Retryable bool   `json:"retryable"`
		} `json:"mapping"`
	}
	readFixture(t, "errors.json", &fx)
	sentinels := map[string]error{
		"AuthenticationError": ErrAuthentication,
		"ForbiddenError":      ErrForbidden,
		"NotFoundError":       ErrNotFound,
		"APIConnectionError":  ErrConnection,
		"ValidationError":     ErrValidation,
		"RateLimitError":      ErrRateLimited,
		"ServerError":         ErrServer,
	}
	for _, m := range fx.Mapping {
		e := &Error{StatusCode: m.Status}
		if !errors.Is(e, sentinels[m.Name]) {
			t.Errorf("status %d should match %s", m.Status, m.Name)
		}
		if e.Retryable() != m.Retryable {
			t.Errorf("status %d retryable=%v, fixture %v", m.Status, e.Retryable(), m.Retryable)
		}
	}
}

func TestContractHeaders(t *testing.T) {
	var fx struct {
		Auth    map[string]string `json:"auth"`
		Tenancy map[string]string `json:"tenancy"`
		Scoping map[string]string `json:"scoping"`
		Tracing map[string]string `json:"tracing"`
	}
	readFixture(t, "headers.json", &fx)
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL, WithTenantID("org_1"), WithEnvironment("prod"))
	ctx := ContextWithSpan(context.Background(), SpanContext{TraceID: NewTraceID(), SpanID: NewSpanID()})
	if _, err := c.Capabilities.Get(ctx); err != nil {
		t.Fatal(err)
	}
	h := rec.all()[0].Header
	for _, name := range []string{fx.Tenancy["orgId"], fx.Scoping["environment"], fx.Tracing["traceId"], fx.Tracing["spanId"], fx.Tracing["traceparent"], fx.Tracing["baggage"]} {
		if h.Get(name) == "" {
			t.Errorf("missing header %s", name)
		}
	}
	if h.Get("x-axonpush-api-key") == "" {
		t.Error("ak_ keys go on x-axonpush-api-key")
	}

	pt, _ := testClient(t, srv.URL, WithAPIKey("pt_public_token"))
	if _, err := pt.Capabilities.Get(context.Background()); err != nil {
		t.Fatal(err)
	}
	h = rec.all()[1].Header
	if h.Get(fx.Auth["publicToken"]) != "pt_public_token" || h.Get("x-axonpush-api-key") != "" {
		t.Errorf("pt_ tokens go on %s only", fx.Auth["publicToken"])
	}
}

func TestContractCredentialMasking(t *testing.T) {
	var fx struct {
		Replacement string `json:"replacement"`
		Keys        struct {
			Masked []string `json:"masked"`
			Kept   []string `json:"kept"`
		} `json:"keys"`
		Strings   []struct{ In, Out string } `json:"strings"`
		Documents []struct {
			In  map[string]any `json:"in"`
			Out map[string]any `json:"out"`
		} `json:"documents"`
	}
	readFixture(t, "credential-masking.json", &fx)
	if fx.Replacement != Redacted {
		t.Fatalf("replacement %q", fx.Replacement)
	}
	for _, k := range fx.Keys.Masked {
		if !IsSecretKey(k) {
			t.Errorf("key %q should be masked", k)
		}
	}
	for _, k := range fx.Keys.Kept {
		if IsSecretKey(k) {
			t.Errorf("key %q should be kept", k)
		}
	}
	for _, s := range fx.Strings {
		if got := MaskText(s.In); got != s.Out {
			t.Errorf("MaskText(%q)\n got %q\nwant %q", s.In, got, s.Out)
		}
	}
	for _, d := range fx.Documents {
		got, _ := json.Marshal(MaskCredentials(d.In))
		want, _ := json.Marshal(d.Out)
		if string(got) != string(want) {
			t.Errorf("document\n got %s\nwant %s", got, want)
		}
	}
}

func TestContractWebhookSignature(t *testing.T) {
	var fx struct {
		Vectors []struct {
			Secret, Body, Signature string
		} `json:"vectors"`
		OutboundV2 struct {
			Vectors []struct {
				Secret, Timestamp, Body, Signature string
			} `json:"vectors"`
		} `json:"outboundV2"`
	}
	readFixture(t, "webhook-signature.json", &fx)
	for _, v := range fx.Vectors {
		if got := SignWebhook(v.Secret, []byte(v.Body)); got != v.Signature {
			t.Errorf("SignWebhook = %s, want %s", got, v.Signature)
		}
		if err := VerifyWebhook(v.Secret, []byte(v.Body), v.Signature); err != nil {
			t.Error(err)
		}
		if err := VerifyWebhook(v.Secret, []byte(v.Body+" "), v.Signature); !errors.Is(err, ErrInvalidSignature) {
			t.Error("tampered body verified")
		}
	}
	for _, v := range fx.OutboundV2.Vectors {
		if got := SignWebhookV2(v.Secret, v.Timestamp, []byte(v.Body)); got != v.Signature {
			t.Errorf("SignWebhookV2 = %s, want %s", got, v.Signature)
		}
		if err := VerifyWebhookV2(v.Secret, v.Timestamp, []byte(v.Body), v.Signature, 0); !errors.Is(err, ErrInvalidSignature) {
			t.Error("stale timestamp accepted")
		}
	}
	now := "1800000000"
	sig := SignWebhookV2("s", now, []byte("{}"))
	if err := VerifyWebhookV2("s", now, []byte("{}"), sig, 100*365*24*time.Hour); err != nil {
		t.Error(err)
	}
}

func TestContractOperationsCovered(t *testing.T) {
	raw, err := readContract("operations.txt")
	if err != nil {
		t.Fatal(err)
	}
	generated, err := os.ReadFile(filepath.Join("internal", "gen", "operations.txt"))
	if err != nil {
		t.Fatal(err)
	}
	covered := map[string]bool{}
	for _, line := range strings.Split(string(generated), "\n") {
		if line != "" && line[0] != '#' {
			covered[strings.Fields(line)[0]] = true
		}
	}
	wrapped := map[string]bool{}
	unwrapped, _ := readContract("unwrapped.txt")
	skip := map[string]bool{}
	for _, l := range strings.Split(string(unwrapped), "\n") {
		if l != "" && l[0] != '#' {
			skip[l] = true
		}
	}
	for _, id := range strings.Split(string(raw), "\n") {
		if id != "" && !skip[id] {
			wrapped[id] = true
			if !covered[id] {
				t.Errorf("operation %s is wrapped by the other SDKs but not by Go", id)
			}
		}
	}
	if len(wrapped) == 0 {
		t.Fatal("no operations read")
	}
}
