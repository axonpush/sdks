package axonpush

import (
	"context"
	"errors"
	"time"
)

// MaxObservationBatch is the largest batch the observations endpoint accepts.
const MaxObservationBatch = 100

// Observation is one business fact for Client.Observe. Only Event is
// required; attribute keys must be declared in the workspace's data
// dictionary or the server drops and counts them.
type Observation struct {
	Event string
	// Refs maps entity types to opaque ids, e.g. {"ticket": "t_42"}.
	Refs       map[string]string
	Attributes map[string]any
	// OccurredAt defaults to now.
	OccurredAt time.Time
	// SourceEventID is the idempotency key; defaults to a random UUID. Reuse
	// it when retrying the same fact.
	SourceEventID string
	// TraceID defaults to the active span's trace.
	TraceID string
	SpanID  string
	// Environment defaults to the client environment.
	Environment string
	// Snapshot marks reconstructed state rather than live activity.
	Snapshot *bool
	Source   *ActivitySource
}

// Observe posts observations to a workspace in batches of
// MaxObservationBatch and merges the reports. It calls POST
// /workspaces/{workspaceId}/observations. With fail-open enabled a connection
// failure returns a nil report and a nil error.
func (c *Client) Observe(ctx context.Context, workspaceID string, observations ...Observation) (*ActivityIngestReport, error) {
	if len(observations) == 0 {
		return nil, errors.New("axonpush: observe requires at least one observation")
	}
	list := make([]ActivityObservation, 0, len(observations))
	for _, o := range observations {
		o, err := applyRequestContextObservation(ctx, workspaceID, o)
		if err != nil {
			return nil, err
		}
		if o.Event == "" {
			return nil, errors.New("axonpush: observation requires an event")
		}
		list = append(list, c.buildObservation(ctx, o))
	}
	var reports []*ActivityIngestReport
	for start := 0; start < len(list); start += MaxObservationBatch {
		end := min(start+MaxObservationBatch, len(list))
		r, err := c.Observations.Accept(ctx, workspaceID, &WorkspaceIngestInputBody{Observations: list[start:end]})
		if err != nil {
			return nil, err
		}
		if r != nil {
			reports = append(reports, r)
		}
	}
	switch len(reports) {
	case 0:
		return nil, nil
	case 1:
		return reports[0], nil
	}
	merged := &ActivityIngestReport{}
	seen := map[string]bool{}
	var drops int64
	for _, r := range reports {
		merged.Receipts = append(merged.Receipts, r.Receipts...)
		for _, k := range r.Dropped {
			if !seen[k] {
				seen[k] = true
				merged.Dropped = append(merged.Dropped, k)
			}
		}
		if r.DropCount != nil {
			drops += *r.DropCount
		}
	}
	merged.DropCount = &drops
	return merged, nil
}

func (c *Client) buildObservation(ctx context.Context, o Observation) ActivityObservation {
	occurred := o.OccurredAt
	if occurred.IsZero() {
		occurred = time.Now()
	}
	id := o.SourceEventID
	if id == "" {
		id = newUUID()
	}
	trace := o.TraceID
	if trace == "" {
		if sc, ok := c.activeTrace(ctx); ok {
			trace = sc.TraceID
		}
	} else {
		trace = NormalizeTraceID(trace)
	}
	env := o.Environment
	if env == "" {
		env = c.environment
	}
	refs := o.Refs
	if refs == nil {
		refs = map[string]string{}
	}
	attrs := maskMap(o.Attributes, c.redactKeys)
	if attrs == nil {
		attrs = map[string]any{}
	}
	return ActivityObservation{
		SchemaVersion: 1,
		SourceEventID: id,
		Event:         o.Event,
		OccurredAt:    occurred.UTC(),
		Refs:          refs,
		Attributes:    attrs,
		Environment:   env,
		TraceID:       trace,
		SpanID:        o.SpanID,
		Snapshot:      o.Snapshot,
		Source:        o.Source,
	}
}

// Identify merges profile traits for one entity. Trait keys must be listed in
// the entity's profile; a nil value deletes that trait. It calls POST
// /workspaces/{workspaceId}/identify. With fail-open enabled a connection
// failure returns a nil result and a nil error.
func (c *Client) Identify(ctx context.Context, workspaceID, entity, id string, traits map[string]any) (*IdentifyOutputBody, error) {
	masked := maskMap(traits, c.redactKeys)
	if masked == nil {
		masked = map[string]any{}
	}
	return c.Activity.Identify(ctx, workspaceID, &IdentifyInputBody{Entity: entity, ID: id, Traits: masked})
}

// Group is Identify for organization-like entities such as company or team.
func (c *Client) Group(ctx context.Context, workspaceID, entity, id string, traits map[string]any) (*IdentifyOutputBody, error) {
	return c.Identify(ctx, workspaceID, entity, id, traits)
}
