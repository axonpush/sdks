package axonpush

import "sync"

var (
	defaultMu     sync.Mutex
	defaultClient *Client
)

// Default returns the process-wide client, creating it from AXONPUSH_*
// environment variables on first use. It is the only package-level state and
// is optional: prefer passing a *Client explicitly.
func Default() (*Client, error) {
	defaultMu.Lock()
	defer defaultMu.Unlock()
	if defaultClient != nil {
		return defaultClient, nil
	}
	c, err := New()
	if err != nil {
		return nil, err
	}
	defaultClient = c
	return c, nil
}

// SetDefault replaces the process-wide client returned by Default.
func SetDefault(c *Client) {
	defaultMu.Lock()
	defaultClient = c
	defaultMu.Unlock()
}

// Ptr returns a pointer to v, for optional fields such as *bool query parameters.
func Ptr[T any](v T) *T { return &v }
