package axonpush

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"net/url"
	"strings"
	"time"
)

// RetryBackoff is the fixed retry ladder shared by every axonpush SDK. The
// n-th retry waits RetryBackoff[min(n, len-1)], or the server's Retry-After
// when it sends one.
var RetryBackoff = [...]time.Duration{
	250 * time.Millisecond,
	500 * time.Millisecond,
	time.Second,
	2 * time.Second,
	4 * time.Second,
}

type request struct {
	method    string
	path      string
	op        string
	query     url.Values
	body      any
	header    http.Header
	retrySafe bool
	failOpen  bool

	failedOpen bool
	attempts   int
}

const maxErrorBody = 1 << 20

func jsonUnmarshal(b []byte, v any) error { return json.Unmarshal(b, v) }

func joinValues(v []string) string { return strings.Join(v, ",") }

func observationsRetrySafe(body *WorkspaceIngestInputBody) bool {
	if body == nil || len(body.Observations) == 0 {
		return false
	}
	for _, o := range body.Observations {
		if o.SourceEventID == "" {
			return false
		}
	}
	return true
}

// do sends req and decodes a JSON response into out. Retry-safe requests
// (GET, HEAD, and ingest carrying a stable idempotency key) are retried on
// transient failures within the client timeout.
func (c *Client) do(ctx context.Context, req *request, out any) error {
	err := c.send(ctx, req, out)
	if err != nil && req.failOpen && c.failOpen && errors.Is(err, ErrConnection) && ctx.Err() == nil {
		req.failedOpen = true
		c.logger.WarnContext(ctx, "axonpush call failed open", "operation", req.op, "error", err)
		return nil
	}
	return err
}

func (c *Client) send(ctx context.Context, req *request, out any) error {
	if c.apiKey == "" {
		return &Error{Operation: req.op, Message: ErrMissingAPIKey.Error(), StatusCode: http.StatusUnauthorized, Err: ErrMissingAPIKey}
	}
	var payload []byte
	if req.body != nil {
		b, err := json.Marshal(req.body)
		if err != nil {
			return &Error{Operation: req.op, StatusCode: http.StatusBadRequest, Message: "encode request: " + err.Error(), Err: err}
		}
		payload = b
	}
	target := strings.TrimRight(c.baseURL.String(), "/") + req.path
	if len(req.query) > 0 {
		target += "?" + req.query.Encode()
	}
	safe := req.retrySafe || req.method == http.MethodGet || req.method == http.MethodHead

	budget, cancel := context.WithTimeout(ctx, c.timeout)
	defer cancel()

	for attempt := 0; ; attempt++ {
		req.attempts = attempt + 1
		err := c.attempt(budget, req, target, payload, out)
		if err == nil {
			return nil
		}
		if ctx.Err() != nil {
			return ctx.Err()
		}
		var apiErr *Error
		if !errors.As(err, &apiErr) {
			return err
		}
		if budget.Err() != nil {
			apiErr.StatusCode, apiErr.Message = 0, "timed out after "+c.timeout.String()
			return apiErr
		}
		if !safe || !apiErr.Retryable() || attempt >= c.maxRetries {
			return apiErr
		}
		wait := RetryBackoff[min(attempt, len(RetryBackoff)-1)]
		if apiErr.RetryAfter > 0 {
			wait = apiErr.RetryAfter
		}
		if deadline, ok := budget.Deadline(); ok && time.Until(deadline) < wait {
			return apiErr
		}
		select {
		case <-c.sleep(wait):
		case <-budget.Done():
			if ctx.Err() != nil {
				return ctx.Err()
			}
			return apiErr
		}
	}
}

func (c *Client) attempt(ctx context.Context, req *request, target string, payload []byte, out any) error {
	var body io.Reader
	if payload != nil {
		body = bytes.NewReader(payload)
	}
	hr, err := http.NewRequestWithContext(ctx, req.method, target, body)
	if err != nil {
		return &Error{Operation: req.op, Message: err.Error(), Err: err}
	}
	for k, v := range req.header {
		hr.Header[k] = v
	}
	if payload != nil {
		hr.Header.Set("Content-Type", "application/json")
	}
	hr.Header.Set("Accept", "application/json")
	hr.Header.Set("User-Agent", c.userAgent)
	if strings.HasPrefix(c.apiKey, "pt_") {
		hr.Header.Set("X-Public-Token", c.apiKey)
	} else {
		hr.Header.Set("x-axonpush-api-key", c.apiKey)
	}
	if c.tenantID != "" {
		hr.Header.Set("x-tenant-id", c.tenantID)
	}
	if hr.Header.Get("X-Axonpush-Environment") == "" && c.environment != "" {
		hr.Header.Set("X-Axonpush-Environment", c.environment)
	}
	if tc, ok := c.activeTrace(ctx); ok {
		span := newSpanID()
		hr.Header.Set("X-Axonpush-Trace-Id", tc.TraceID)
		hr.Header.Set("X-Axonpush-Span-Id", span)
		hr.Header.Set("traceparent", "00-"+tc.TraceID+"-"+span+"-01")
		var bag []string
		if c.tenantID != "" {
			bag = append(bag, "axonpush.org_id="+url.QueryEscape(c.tenantID))
		}
		if env := hr.Header.Get("X-Axonpush-Environment"); env != "" {
			bag = append(bag, "deployment.environment.name="+url.QueryEscape(env))
		}
		if len(bag) > 0 {
			hr.Header.Set("baggage", strings.Join(bag, ","))
		}
	}

	resp, err := c.httpClient.Do(hr)
	if err != nil {
		return &Error{Operation: req.op, Message: err.Error(), Err: err}
	}
	defer resp.Body.Close()
	if resp.StatusCode >= 200 && resp.StatusCode < 300 {
		if out == nil || resp.StatusCode == http.StatusNoContent {
			_, _ = io.Copy(io.Discard, resp.Body)
			return nil
		}
		data, err := io.ReadAll(resp.Body)
		if err != nil {
			return &Error{Operation: req.op, Message: "read response: " + err.Error(), Err: err}
		}
		if len(bytes.TrimSpace(data)) == 0 {
			return nil
		}
		if err := json.Unmarshal(data, out); err != nil {
			return &Error{Operation: req.op, StatusCode: resp.StatusCode, Message: "decode response: " + err.Error(), Err: err}
		}
		return nil
	}
	data, _ := io.ReadAll(io.LimitReader(resp.Body, maxErrorBody))
	return errorFromResponse(req.op, resp, data)
}
