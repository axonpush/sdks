package axonpush

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"testing"
)

func TestObserveBatchesAndMerges(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, r recorded) {
		obs := r.Body["observations"].([]any)
		_, _ = io.WriteString(w, fmt.Sprintf(`{"receipts":[],"dropped":["x"],"dropCount":%d}`, len(obs)))
	})
	c, _ := testClient(t, srv.URL, WithEnvironment("prod"))
	list := make([]Observation, 250)
	for i := range list {
		list[i] = Observation{Event: "ticket.opened", Refs: map[string]string{"ticket": fmt.Sprint(i)}, Attributes: map[string]any{"api_key": "k"}}
	}
	report, err := c.Observe(context.Background(), "ws_1", list...)
	if err != nil {
		t.Fatal(err)
	}
	all := rec.all()
	if len(all) != 3 || all[0].Path != "/workspaces/ws_1/observations" {
		t.Fatalf("requests %d %s", len(all), all[0].Path)
	}
	if *report.DropCount != 250 || len(report.Dropped) != 1 {
		t.Errorf("merged report %+v", report)
	}
	first := all[0].Body["observations"].([]any)[0].(map[string]any)
	if first["schema_version"] != float64(1) || first["source_event_id"] == "" || first["environment"] != "prod" || first["attributes"].(map[string]any)["api_key"] != Redacted {
		t.Errorf("observation %v", first)
	}
}

func TestIdentifyMasksTraits(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	if _, err := c.Group(context.Background(), "ws", "company", "c1", map[string]any{"plan": "pro", "password": "x"}); err != nil {
		t.Fatal(err)
	}
	r := rec.all()[0]
	if r.Path != "/workspaces/ws/identify" || r.Body["traits"].(map[string]any)["password"] != Redacted || r.Body["traits"].(map[string]any)["plan"] != "pro" {
		t.Errorf("%s %v", r.Path, r.Body)
	}
}

func TestRequestContext(t *testing.T) {
	srv, rec := newTestServer(t, nil)
	c, _ := testClient(t, srv.URL)
	ctx, err := WithRequestContext(context.Background(), RequestContext{
		WorkspaceID: "ws", Environment: "prod", Subjects: map[string]string{"user": "u1", "company": "c1"},
		RequestID: "req", SessionID: "sess", TraceID: "abcdef0123456789abcdef0123456789",
		Bindings: map[string]Binding{"order.placed": {Refs: map[string]string{"customer": "user"}, Attributes: map[string]string{"company_id": "company"}}},
	})
	if err != nil {
		t.Fatal(err)
	}
	if _, err := c.Events.Publish(ctx, PublishParams{Identifier: "x"}); err != nil {
		t.Fatal(err)
	}
	if _, err := c.Observe(ctx, "ws", Observation{Event: "order.placed"}); err != nil {
		t.Fatal(err)
	}
	all := rec.all()
	ev := all[0]
	m := ev.Body["metadata"].(map[string]any)
	if m["user.id"] != "u1" || m["axonpush.workspace_id"] != "ws" || m["session.id"] != "sess" || m["axonpush.request_id"] != "req" || ev.Body["traceId"] != "abcdef0123456789abcdef0123456789" || ev.Header.Get("X-Axonpush-Environment") != "prod" {
		t.Errorf("event %v", ev.Body)
	}
	o := all[1].Body["observations"].([]any)[0].(map[string]any)
	if o["refs"].(map[string]any)["customer"] != "u1" || o["attributes"].(map[string]any)["company_id"] != "c1" || o["environment"] != "prod" {
		t.Errorf("observation %v", o)
	}

	if _, err := c.Events.Publish(ctx, PublishParams{Identifier: "x", Environment: "dev"}); err == nil {
		t.Error("environment mismatch accepted")
	}
	if _, err := c.Events.Publish(ctx, PublishParams{Identifier: "x", Metadata: map[string]any{"user.id": "other"}}); err == nil {
		t.Error("conflicting user accepted")
	}
	if _, err := c.Observe(ctx, "other", Observation{Event: "e"}); err == nil {
		t.Error("workspace mismatch accepted")
	}
	if _, err := WithRequestContext(context.Background(), RequestContext{WorkspaceID: "ws"}); err == nil {
		t.Error("missing environment accepted")
	}
	attrs, _ := json.Marshal(RequestContext{WorkspaceID: "w", Environment: "e"}.Attributes())
	if string(attrs) != `{"axonpush.workspace_id":"w","deployment.environment.name":"e"}` {
		t.Errorf("attributes %s", attrs)
	}
}

func TestPages(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, r *http.Request, _ recorded) {
		switch r.URL.Query().Get("cursor") {
		case "":
			_, _ = io.WriteString(w, `{"traceId":"t","hasMore":true,"nextCursor":"c2","spans":[{"eventId":"1"},{"eventId":"2"}]}`)
		case "c2":
			_, _ = io.WriteString(w, `{"traceId":"t","hasMore":false,"nextCursor":"ignored","spans":[{"eventId":"3"}]}`)
		}
	})
	c, _ := testClient(t, srv.URL)
	var ids []string
	for span, err := range c.Traces.AllSpans(context.Background(), "t", &TracesGetParams{Limit: 2}) {
		if err != nil {
			t.Fatal(err)
		}
		ids = append(ids, span.EventID)
	}
	if fmt.Sprint(ids) != "[1 2 3]" || len(rec.all()) != 2 || rec.all()[1].Query != "cursor=c2&limit=2" {
		t.Fatalf("ids %v requests %+v", ids, rec.all())
	}
	for range c.Traces.AllSpans(context.Background(), "t", nil) {
		break
	}
	if len(rec.all()) != 3 {
		t.Error("breaking out of the loop must stop fetching")
	}
}

func TestPagesYieldsErrors(t *testing.T) {
	srv, _ := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.WriteHeader(http.StatusNotFound)
	})
	c, _ := testClient(t, srv.URL)
	for _, err := range c.Telemetry.AllEvents(context.Background(), "s", nil) {
		if err == nil {
			t.Fatal("expected an error")
		}
	}
}
