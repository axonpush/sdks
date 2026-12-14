package axonpush

import (
	"strings"
	"testing"
	"time"
)

func envMap(m map[string]string) Option {
	return withLookupEnv(func(k string) (string, bool) { v, ok := m[k]; return v, ok })
}

func TestConfigFromEnvironment(t *testing.T) {
	c, err := New(envMap(map[string]string{
		"AXONPUSH_API_KEY":     "ak_env",
		"AXONPUSH_ORG_ID":      "org_alias",
		"AXONPUSH_APP_ID":      "app_1",
		"AXONPUSH_CHANNEL_ID":  "ch_1",
		"AXONPUSH_BASE_URL":    "http://localhost:8080/",
		"AXONPUSH_ENVIRONMENT": "staging",
		"AXONPUSH_TIMEOUT":     "2.5",
		"AXONPUSH_MAX_RETRIES": "0",
		"AXONPUSH_FAIL_OPEN":   "false",
		"AXONPUSH_REDACT_KEYS": " ssn , dob ,",
	}))
	if err != nil {
		t.Fatal(err)
	}
	if c.apiKey != "ak_env" || c.tenantID != "org_alias" || c.AppID() != "app_1" || c.ChannelID() != "ch_1" || c.Environment() != "staging" {
		t.Fatalf("strings not read: %+v", c)
	}
	if c.BaseURL() != "http://localhost:8080" {
		t.Errorf("base URL %q", c.BaseURL())
	}
	if c.timeout != 2500*time.Millisecond {
		t.Errorf("AXONPUSH_TIMEOUT is seconds: got %v", c.timeout)
	}
	if c.maxRetries != 0 || c.failOpen {
		t.Errorf("retries=%d failOpen=%v", c.maxRetries, c.failOpen)
	}
	if strings.Join(c.RedactKeys(), ",") != "ssn,dob" {
		t.Errorf("redact keys %v", c.RedactKeys())
	}
}

func TestTenantIDWinsOverAlias(t *testing.T) {
	c, err := New(envMap(map[string]string{"AXONPUSH_TENANT_ID": "t1", "AXONPUSH_ORG_ID": "o1"}))
	if err != nil || c.tenantID != "t1" {
		t.Fatalf("tenant %q err %v", c.tenantID, err)
	}
}

func TestOptionsWinOverEnvironment(t *testing.T) {
	c, err := New(envMap(map[string]string{"AXONPUSH_API_KEY": "ak_env", "AXONPUSH_TIMEOUT": "9", "AXONPUSH_FAIL_OPEN": "false"}),
		WithAPIKey("ak_opt"), WithTimeout(time.Second), WithFailOpen(true), WithOrgID("o2"), WithRedactKeys())
	if err != nil {
		t.Fatal(err)
	}
	if c.apiKey != "ak_opt" || c.timeout != time.Second || !c.failOpen || c.tenantID != "o2" || len(c.redactKeys) != 0 {
		t.Fatalf("options lost: %+v", c)
	}
}

func TestInvalidConfiguration(t *testing.T) {
	cases := map[string]map[string]string{
		"timeout":   {"AXONPUSH_TIMEOUT": "soon"},
		"negative":  {"AXONPUSH_TIMEOUT": "-1"},
		"retries":   {"AXONPUSH_MAX_RETRIES": "many"},
		"fail open": {"AXONPUSH_FAIL_OPEN": "maybe"},
		"base url":  {"AXONPUSH_BASE_URL": "ftp://x"},
	}
	for name, env := range cases {
		if _, err := New(envMap(env)); err == nil {
			t.Errorf("%s: expected an error", name)
		}
	}
	if _, err := New(withLookupEnv(noEnv), WithMaxRetries(-1)); err == nil {
		t.Error("negative retries accepted")
	}
}

func TestDefaultClient(t *testing.T) {
	c, _ := New(withLookupEnv(noEnv))
	SetDefault(c)
	defer SetDefault(nil)
	got, err := Default()
	if err != nil || got != c {
		t.Fatalf("Default() = %v, %v", got, err)
	}
}

func TestWithoutEnvironmentVariables(t *testing.T) {
	t.Setenv("AXONPUSH_API_KEY", "ak_from_env")
	c, err := New(WithoutEnvironmentVariables())
	if err != nil || c.apiKey != "" {
		t.Fatalf("environment read: %q %v", c.apiKey, err)
	}
	c, _ = New()
	if c.apiKey != "ak_from_env" {
		t.Fatal("environment not read by default")
	}
}
