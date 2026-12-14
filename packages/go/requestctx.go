package axonpush

import (
	"context"
	"errors"
	"fmt"
	"maps"
	"strings"
)

// RequestContext attributes telemetry to the customer behind a request. Bind
// it after authentication with WithRequestContext; events and observations
// published with the returned context carry it.
type RequestContext struct {
	// WorkspaceID is the business workspace. Required.
	WorkspaceID string
	// Environment is the environment slug. Required.
	Environment string
	// Subjects maps entity types to opaque ids, e.g. {"user": "u_1"}. At most 32.
	Subjects map[string]string
	// RequestID is the application's request id.
	RequestID string
	// TraceID joins published events to this trace when they set none.
	TraceID string
	// SessionID is sent as session.id.
	SessionID string
	// Bindings maps an observation event name to the refs and attribute
	// fields filled from Subjects. Nothing is inferred.
	Bindings map[string]Binding
}

// Binding maps declared observation fields to subject types.
type Binding struct {
	Refs       map[string]string
	Attributes map[string]string
}

type requestContextKey struct{}

// WithRequestContext validates rc and returns a context carrying a copy of it.
func WithRequestContext(ctx context.Context, rc RequestContext) (context.Context, error) {
	if strings.TrimSpace(rc.WorkspaceID) == "" || strings.TrimSpace(rc.Environment) == "" {
		return ctx, errors.New("axonpush: request context requires a workspace id and environment")
	}
	if len(rc.Subjects) > 32 {
		return ctx, errors.New("axonpush: at most 32 subjects are supported")
	}
	for kind, id := range rc.Subjects {
		if strings.TrimSpace(kind) == "" || len(kind) > 80 || strings.TrimSpace(id) == "" || len(id) > 200 {
			return ctx, errors.New("axonpush: subjects require nonempty entity types and opaque ids")
		}
	}
	cp := rc
	cp.Subjects = maps.Clone(rc.Subjects)
	if rc.TraceID != "" {
		cp.TraceID = NormalizeTraceID(rc.TraceID)
	}
	if rc.Bindings != nil {
		cp.Bindings = make(map[string]Binding, len(rc.Bindings))
		for k, b := range rc.Bindings {
			cp.Bindings[k] = Binding{Refs: maps.Clone(b.Refs), Attributes: maps.Clone(b.Attributes)}
		}
	}
	return context.WithValue(ctx, requestContextKey{}, cp), nil
}

// RequestContextFrom returns the request context bound to ctx.
func RequestContextFrom(ctx context.Context) (RequestContext, bool) {
	rc, ok := ctx.Value(requestContextKey{}).(RequestContext)
	return rc, ok
}

// Attributes returns the correlation attributes recorded on events and
// spans: axonpush.workspace_id, deployment.environment.name,
// telemetry.subjects, user.id, axonpush.request_id and session.id.
func (rc RequestContext) Attributes() map[string]any {
	out := map[string]any{
		"axonpush.workspace_id":       rc.WorkspaceID,
		"deployment.environment.name": rc.Environment,
	}
	if len(rc.Subjects) > 0 {
		out["telemetry.subjects"] = maps.Clone(rc.Subjects)
	}
	if u := rc.Subjects["user"]; u != "" {
		out["user.id"] = u
	}
	if rc.RequestID != "" {
		out["axonpush.request_id"] = rc.RequestID
	}
	if rc.SessionID != "" {
		out["session.id"] = rc.SessionID
	}
	return out
}

func subjectMap(v any) (map[string]string, error) {
	switch m := v.(type) {
	case nil:
		return nil, nil
	case map[string]string:
		return m, nil
	case map[string]any:
		out := make(map[string]string, len(m))
		for k, x := range m {
			s, ok := x.(string)
			if !ok || strings.TrimSpace(k) == "" || strings.TrimSpace(s) == "" {
				return nil, errors.New("axonpush: invalid subject map")
			}
			out[k] = s
		}
		return out, nil
	}
	return nil, errors.New("axonpush: invalid subject map")
}

func mergeSubjects(existing, supplied map[string]string) (map[string]string, error) {
	out := maps.Clone(supplied)
	if out == nil {
		out = map[string]string{}
	}
	for kind, id := range existing {
		if s, ok := supplied[kind]; ok && s != id {
			return nil, fmt.Errorf("axonpush: conflicting subject %q", kind)
		}
		out[kind] = id
	}
	return out, nil
}

func applyRequestContext(ctx context.Context, p PublishParams) (PublishParams, error) {
	rc, ok := RequestContextFrom(ctx)
	if !ok {
		return p, nil
	}
	if p.Environment != "" && p.Environment != rc.Environment {
		return p, errors.New("axonpush: request environment mismatch")
	}
	var attrs map[string]any
	if a, ok := p.Payload["attributes"].(map[string]any); ok {
		attrs = a
	}
	for _, bag := range []map[string]any{p.Metadata, p.Payload, attrs} {
		if bag == nil {
			continue
		}
		existing, err := subjectMap(bag["telemetry.subjects"])
		if err != nil {
			return p, err
		}
		if _, err := mergeSubjects(existing, rc.Subjects); err != nil {
			return p, err
		}
		for _, key := range []string{"user.id", "enduser.id", "userId"} {
			if v, ok := bag[key]; ok && rc.Subjects["user"] != "" && v != rc.Subjects["user"] {
				return p, errors.New("axonpush: conflicting user identity")
			}
		}
		if v, ok := bag["axonpush.workspace_id"]; ok && v != rc.WorkspaceID {
			return p, errors.New("axonpush: request workspace mismatch")
		}
	}
	meta := rc.Attributes()
	maps.Copy(meta, p.Metadata)
	explicit, _ := subjectMap(p.Metadata["telemetry.subjects"])
	merged, err := mergeSubjects(explicit, rc.Subjects)
	if err != nil {
		return p, err
	}
	meta["telemetry.subjects"] = merged
	p.Metadata = meta
	p.Environment = rc.Environment
	if p.TraceID == "" {
		p.TraceID = rc.TraceID
	}
	return p, nil
}

func applyRequestContextObservation(ctx context.Context, workspaceID string, o Observation) (Observation, error) {
	rc, ok := RequestContextFrom(ctx)
	if !ok {
		return o, nil
	}
	if workspaceID != rc.WorkspaceID || (o.Environment != "" && o.Environment != rc.Environment) {
		return o, errors.New("axonpush: request workspace/environment mismatch")
	}
	b := rc.Bindings[o.Event]
	refs := map[string]string{}
	for field, kind := range b.Refs {
		id, ok := rc.Subjects[kind]
		if !ok {
			continue
		}
		if v, ok := o.Refs[field]; ok && v != id {
			return o, fmt.Errorf("axonpush: conflicting subject binding %q", field)
		}
		refs[field] = id
	}
	maps.Copy(refs, o.Refs)
	attrs := map[string]any{}
	for field, kind := range b.Attributes {
		id, ok := rc.Subjects[kind]
		if !ok {
			continue
		}
		if v, ok := o.Attributes[field]; ok && v != id {
			return o, fmt.Errorf("axonpush: conflicting subject binding %q", field)
		}
		attrs[field] = id
	}
	maps.Copy(attrs, o.Attributes)
	o.Environment = rc.Environment
	o.Refs = refs
	o.Attributes = attrs
	return o, nil
}
