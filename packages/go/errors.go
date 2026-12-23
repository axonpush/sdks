package axonpush

import (
	"errors"
	"fmt"
	"net/http"
	"strconv"
	"strings"
	"time"
)

// Sentinel errors for matching with errors.Is. Every error returned by an
// API call is an *Error that matches the sentinel for its status code.
var (
	// ErrAuthentication matches 401 responses: the API key is missing, malformed or revoked.
	ErrAuthentication = errors.New("axonpush: authentication failed")
	// ErrForbidden matches 403 responses: the key lacks the scope the operation needs.
	ErrForbidden = errors.New("axonpush: forbidden")
	// ErrNotFound matches 404 responses.
	ErrNotFound = errors.New("axonpush: not found")
	// ErrValidation matches 400 and 422 responses: the request failed validation.
	ErrValidation = errors.New("axonpush: validation failed")
	// ErrConflict matches 409 responses.
	ErrConflict = errors.New("axonpush: conflict")
	// ErrRateLimited matches 429 responses. Error.RetryAfter carries the server's hint.
	ErrRateLimited = errors.New("axonpush: rate limited")
	// ErrServer matches 5xx responses.
	ErrServer = errors.New("axonpush: server error")
	// ErrConnection matches failures where no usable response arrived:
	// DNS, refused connections, TLS failures, timeouts and 408 responses.
	ErrConnection = errors.New("axonpush: connection failed")
	// ErrRedirect matches 3xx responses. The client never follows redirects,
	// so credentials are never sent to another location.
	ErrRedirect = errors.New("axonpush: redirect not followed")
	// ErrMissingAPIKey is returned when no API key is configured.
	ErrMissingAPIKey = errors.New("axonpush: no API key (set AXONPUSH_API_KEY or use WithAPIKey)")
)

// FieldError is one entry of a problem-details "errors" list.
type FieldError struct {
	Location string `json:"location,omitempty"`
	Message  string `json:"message"`
	Value    any    `json:"value,omitempty"`
}

// Error is returned for every failed API call. Match it with errors.As, or
// match its category with errors.Is and one of the sentinel errors.
type Error struct {
	// StatusCode is the HTTP status, or 0 when no response arrived.
	StatusCode int
	// Code is the backend's machine-readable error code, when present.
	Code string
	// Message is the human-readable explanation.
	Message string
	// Hint is an optional remediation hint from the backend.
	Hint string
	// RequestID identifies the request for support, from the body or X-Request-Id.
	RequestID string
	// RetryAfter is the delay the server asked for on 429 responses.
	RetryAfter time.Duration
	// Errors lists per-field validation problems.
	Errors []FieldError
	// Operation is the contract operation id that failed.
	Operation string
	// Location is the redirect target on 3xx responses.
	Location string
	// Err is the underlying transport error, if any.
	Err error
}

// Error returns the status, message and per-field problems. Rejected values
// stay in Errors only, since they may be sensitive.
func (e *Error) Error() string {
	var b strings.Builder
	b.WriteString("axonpush")
	if e.Operation != "" {
		b.WriteString(" " + e.Operation)
	}
	if e.StatusCode != 0 {
		b.WriteString(": " + strconv.Itoa(e.StatusCode))
	}
	if e.Message != "" {
		b.WriteString(": " + e.Message)
	} else if e.Err != nil {
		b.WriteString(": " + e.Err.Error())
	}
	for i, f := range e.Errors {
		if i == 0 {
			b.WriteString(": ")
		} else {
			b.WriteString("; ")
		}
		if f.Location != "" {
			b.WriteString(f.Location + ": ")
		}
		b.WriteString(f.Message)
	}
	if e.Code != "" {
		b.WriteString(" (" + e.Code + ")")
	}
	if e.RequestID != "" {
		b.WriteString(" [request " + e.RequestID + "]")
	}
	return b.String()
}

// Unwrap returns the underlying transport error.
func (e *Error) Unwrap() error { return e.Err }

// Is reports whether target is the sentinel for this error's category.
func (e *Error) Is(target error) bool {
	return e.sentinel() == target
}

func (e *Error) sentinel() error {
	switch s := e.StatusCode; {
	case s == 0 || s == http.StatusRequestTimeout:
		return ErrConnection
	case s >= 300 && s < 400:
		return ErrRedirect
	case s == http.StatusUnauthorized:
		return ErrAuthentication
	case s == http.StatusForbidden:
		return ErrForbidden
	case s == http.StatusNotFound:
		return ErrNotFound
	case s == http.StatusConflict:
		return ErrConflict
	case s == http.StatusBadRequest || s == http.StatusUnprocessableEntity:
		return ErrValidation
	case s == http.StatusTooManyRequests:
		return ErrRateLimited
	case s >= 500:
		return ErrServer
	}
	return nil
}

// Retryable reports whether the failure is transient: connection failures,
// 408, 429 and 5xx responses.
func (e *Error) Retryable() bool {
	switch e.sentinel() {
	case ErrConnection, ErrRateLimited, ErrServer:
		return true
	}
	return false
}

// IsRetryable reports whether err is an *Error that is safe to retry.
func IsRetryable(err error) bool {
	var e *Error
	return errors.As(err, &e) && e.Retryable()
}

func parseRetryAfter(v string, now time.Time) time.Duration {
	v = strings.TrimSpace(v)
	if v == "" {
		return 0
	}
	if secs, err := strconv.ParseFloat(v, 64); err == nil {
		if secs < 0 {
			return 0
		}
		return time.Duration(secs * float64(time.Second))
	}
	if t, err := http.ParseTime(v); err == nil {
		if d := t.Sub(now); d > 0 {
			return d
		}
	}
	return 0
}

func errorFromResponse(op string, resp *http.Response, body []byte) *Error {
	e := &Error{StatusCode: resp.StatusCode, Operation: op, RequestID: resp.Header.Get("X-Request-Id")}
	var env struct {
		Code      any          `json:"code"`
		Message   any          `json:"message"`
		Error     string       `json:"error"`
		Hint      string       `json:"hint"`
		RequestID string       `json:"requestId"`
		RequestId string       `json:"request_id"` //nolint:revive
		Title     string       `json:"title"`
		Detail    string       `json:"detail"`
		Errors    []FieldError `json:"errors"`
	}
	if len(body) > 0 && jsonUnmarshal(body, &env) == nil {
		if s, ok := env.Code.(string); ok {
			e.Code = s
		}
		switch m := env.Message.(type) {
		case string:
			e.Message = m
		case []any:
			parts := make([]string, 0, len(m))
			for _, p := range m {
				parts = append(parts, fmt.Sprint(p))
			}
			e.Message = strings.Join(parts, "; ")
		}
		for _, alt := range []string{env.Detail, env.Title, env.Error} {
			if e.Message == "" {
				e.Message = alt
			}
		}
		e.Hint = env.Hint
		if env.RequestID != "" {
			e.RequestID = env.RequestID
		} else if env.RequestId != "" {
			e.RequestID = env.RequestId
		}
		e.Errors = env.Errors
	}
	if e.Message == "" {
		e.Message = http.StatusText(resp.StatusCode)
	}
	if resp.StatusCode == http.StatusTooManyRequests {
		e.RetryAfter = parseRetryAfter(resp.Header.Get("Retry-After"), time.Now())
	}
	if resp.StatusCode >= 300 && resp.StatusCode < 400 {
		e.Location = resp.Header.Get("Location")
		e.Message = "redirect not followed; configure the canonical API base URL"
	}
	return e
}
