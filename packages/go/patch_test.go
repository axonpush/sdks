package axonpush

import (
	"context"
	"net/http"
	"testing"
)

func TestPatchBodiesSendClearedStringsAndOmitUnsetOnes(t *testing.T) {
	srv, rec := newTestServer(t, func(w http.ResponseWriter, _ *http.Request, _ recorded) {
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"id":"db_1","title":"Renamed"}`))
	})
	c, _ := testClient(t, srv.URL)
	cleared, title := "", "Renamed"
	if _, err := c.Dashboards.Update(context.Background(), "db_1", &UpdateDashboardInputBody{Title: &title, EnvironmentID: &cleared}); err != nil {
		t.Fatal(err)
	}
	got := rec.all()
	if len(got) != 1 || got[0].Method != http.MethodPatch || got[0].Path != "/dashboards/db_1" {
		t.Fatalf("request: %+v", got)
	}
	body := got[0].Body
	if v, ok := body["environmentId"]; !ok || v != "" {
		t.Fatalf("cleared environmentId not sent: %v", body)
	}
	if body["title"] != "Renamed" {
		t.Fatalf("title: %v", body)
	}
	for _, k := range []string{"spec", "description", "workspaceId", "expectedUpdatedAt"} {
		if _, ok := body[k]; ok {
			t.Fatalf("unset %s was sent: %v", k, body)
		}
	}
}
