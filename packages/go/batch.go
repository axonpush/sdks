package axonpush

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net/http"
	"time"
)

// Limits of POST /events/batch. The byte limit leaves room under the server's
// 1 MiB for the envelope.
const (
	maxBatchEvents = 50
	maxBatchBytes  = 1000 << 10
)

type eventBatch struct {
	Events []json.RawMessage `json:"events"`
}

type eventBatchResults struct {
	Results []struct {
		Index     int    `json:"index"`
		Status    string `json:"status"`
		ErrorCode string `json:"errorCode"`
	} `json:"results"`
}

// sendBatch delivers encoded events, each carrying a dedup key, and returns
// how many were lost and why. Events the server marks retryable are sent
// again; a batch it refuses as a whole is halved, so one bad event cannot
// take the others with it. Unlike Publish it never fails open.
func (c *Client) sendBatch(ctx context.Context, events []json.RawMessage, env string) (lost int, cause error) {
	for attempt := 0; len(events) > 0; attempt++ {
		req := &request{method: http.MethodPost, path: "/events/batch", op: "createEventBatch", body: eventBatch{events}, retrySafe: true}
		if env != "" {
			req.header = http.Header{"X-Axonpush-Environment": {env}}
		}
		var out eventBatchResults
		if err := c.do(ctx, req, &out); err != nil {
			if len(events) == 1 || !refusedContent(err) {
				return lost + len(events), err
			}
			half := len(events) / 2
			for _, part := range [][]json.RawMessage{events[:half], events[half:]} {
				n, err := c.sendBatch(ctx, part, env)
				lost += n
				if err != nil {
					cause = err
				}
			}
			return lost, cause
		}
		if len(out.Results) == 0 {
			return lost, cause
		}
		status := make([]string, len(events))
		for _, r := range out.Results {
			if r.Index < 0 || r.Index >= len(events) {
				continue
			}
			status[r.Index] = r.Status
			if r.Status != "accepted" && r.ErrorCode != "" {
				cause = fmt.Errorf("axonpush createEventBatch: event %s: %s", r.Status, r.ErrorCode)
			}
		}
		var again []json.RawMessage
		for i, s := range status {
			switch s {
			case "accepted":
			case "retryable":
				again = append(again, events[i])
			default:
				lost++
				if cause == nil {
					cause = errors.New("axonpush createEventBatch: event not accepted")
				}
			}
		}
		if len(again) == 0 {
			return lost, cause
		}
		if attempt >= c.maxRetries {
			return lost + len(again), cause
		}
		select {
		case <-c.sleep(RetryBackoff[min(attempt, len(RetryBackoff)-1)]):
		case <-ctx.Done():
			return lost + len(again), ctx.Err()
		}
		events = again
	}
	return lost, cause
}

func refusedContent(err error) bool {
	var e *Error
	if !errors.As(err, &e) {
		return false
	}
	switch e.StatusCode {
	case http.StatusBadRequest, http.StatusRequestEntityTooLarge, http.StatusUnprocessableEntity:
		return true
	}
	return false
}

// withDefaultDeadline bounds ctx by d unless the caller already set a deadline.
func withDefaultDeadline(ctx context.Context, d time.Duration) (context.Context, context.CancelFunc) {
	if _, ok := ctx.Deadline(); ok {
		return context.WithCancel(ctx)
	}
	return context.WithTimeout(ctx, d)
}
