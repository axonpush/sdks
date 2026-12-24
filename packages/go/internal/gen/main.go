// Command gen generates the axonpush Go client services and models from
// contract/openapi.sdk.json. Run it with `go generate` from packages/go.
package main

import (
	"bytes"
	"encoding/json"
	"flag"
	"fmt"
	"go/format"
	"log"
	"os"
	"path/filepath"
	"regexp"
	"slices"
	"sort"
	"strings"
	"unicode"
)

type schema struct {
	Ref                  string             `json:"$ref"`
	Type                 typeList           `json:"type"`
	Format               string             `json:"format"`
	Description          string             `json:"description"`
	Properties           map[string]*schema `json:"properties"`
	Required             []string           `json:"required"`
	Items                *schema            `json:"items"`
	AdditionalProperties json.RawMessage    `json:"additionalProperties"`
	Enum                 []any              `json:"enum"`
	ReadOnly             bool               `json:"readOnly"`
	ContentEncoding      string             `json:"contentEncoding"`
}

type typeList []string

func (t *typeList) UnmarshalJSON(b []byte) error {
	if len(b) > 0 && b[0] == '[' {
		var v []string
		if err := json.Unmarshal(b, &v); err != nil {
			return err
		}
		*t = v
		return nil
	}
	var s string
	if err := json.Unmarshal(b, &s); err != nil {
		return err
	}
	*t = []string{s}
	return nil
}

func (t typeList) main() string {
	for _, v := range t {
		if v != "null" {
			return v
		}
	}
	return ""
}

func (t typeList) nullable() bool { return slices.Contains(t, "null") }

type parameter struct {
	Name     string  `json:"name"`
	In       string  `json:"in"`
	Required bool    `json:"required"`
	Schema   *schema `json:"schema"`
	Desc     string  `json:"description"`
}

type mediaType struct {
	Schema *schema `json:"schema"`
}

type operation struct {
	OperationID string      `json:"operationId"`
	Summary     string      `json:"summary"`
	Description string      `json:"description"`
	Parameters  []parameter `json:"parameters"`
	RequestBody *struct {
		Required bool                 `json:"required"`
		Content  map[string]mediaType `json:"content"`
	} `json:"requestBody"`
	Responses map[string]struct {
		Content map[string]mediaType `json:"content"`
	} `json:"responses"`
}

type spec struct {
	Paths      map[string]map[string]json.RawMessage `json:"paths"`
	Components struct {
		Schemas map[string]*schema `json:"schemas"`
	} `json:"components"`
}

// Operations the Go client does not expose as service methods, with the
// reason. Everything else in the contract is generated.
var excludedPrefixes = append([]string{"admin.", "billing.", "session."}, removedFeatures...)

// Features removed from the product. A contract cut before the removal still
// lists them.
var removedFeatures = []string{
	"agentKeys.", "annotationQueues.", "archive.", "auditProduct.", "audittrail.", "branding.", "comments.",
	"datasets.", "evaluators.", "experiments.", "export.", "llmCredentials.", "monitors.", "playground.",
	"prompts.", "replays.", "reports.", "savedQueries.", "scoreConfigs.", "topics.",
	"audit.content", "audit.evidence.", "audit.governance.", "audit.holds.", "audit.job", "audit.proof",
	"audit.receipts.", "audit.reconcile", "audit.restore", "audit.retention", "audit.seal", "audit.segment",
	"audit.status", "audit.storage",
	"insights.get", "insights.list", "insights.update",
	"traces.archiveFetch", "traces.getArchived",
}

var excluded = map[string]string{
	"get-healthz":          "infrastructure",
	"featureFlags.me":      "dashboard session",
	"mcp.connections":      "dashboard session",
	"accessRequest.create": "console",
	"feedback.create":      "console",
	"user.me":              "dashboard session",
	"user.me.setActiveOrg": "dashboard session",
	"user.me.update":       "dashboard session",
	"user.me.orgAllowance": "dashboard session",
	"createEventBatch":     "ingest wire protocol",
	"events.live":          "server-sent event stream",
	"insights.run":         "removed with insight generation",
	"createEvent":          "hand-written as EventsService.Publish",
}

var serviceAlias = map[string]string{
	"organization": "Organizations",
}

type route struct{ service, name string }

var methodOverrides = map[string]route{
	"find_by_id":                      {"Find", "ByID"},
	"user.me.organizations":           {"Organizations", "List"},
	"organization.invitations.create": {"Organizations", "Invite"},
	"organization.invitations.cancel": {"Organizations", "CancelInvitation"},
	"organization.invitations.accept": {"Organizations", "AcceptInvitation"},
	"organization.invitations.list":   {"Organizations", "ListInvitations"},
	"organization.members.remove":     {"Organizations", "RemoveMember"},
	"organization.members.list":       {"Organizations", "ListMembers"},
	"organization.members.updateRole": {"Organizations", "UpdateMemberRole"},
	"webhooks.listDeliveries":         {"Webhooks", "Deliveries"},
}

// Envelopes unwrapped to their list, matching the other SDKs.
var unwrap = map[string]string{
	"alerts.occurrences":      "data",
	"apps.list":               "apps",
	"channels.list":           "channels",
	"environments.list":       "environments",
	"errors.list":             "issues",
	"errors.events":           "events",
	"user.me.organizations":   "organizations",
	"webhooks.listEndpoints":  "data",
	"webhooks.listDeliveries": "data",
}

// Ingest operations that honour fail-open and may be retried.
var ingest = map[string]string{
	"observations.accept": "observationsRetrySafe(body)",
	"activity.identify":   "false",
}

var initialisms = map[string]string{
	"id": "ID", "ids": "IDs", "url": "URL", "urls": "URLs", "uri": "URI", "api": "API", "http": "HTTP",
	"https": "HTTPS", "json": "JSON", "uuid": "UUID", "sql": "SQL", "ip": "IP", "ttl": "TTL",
	"html": "HTML", "sdk": "SDK", "otlp": "OTLP", "mcp": "MCP", "csv": "CSV", "pii": "PII",
	"dsn": "DSN", "sso": "SSO", "cpu": "CPU", "dto": "DTO", "llm": "LLM", "ttft": "TTFT",
	"mqtt": "MQTT", "jwt": "JWT", "oidc": "OIDC", "saml": "SAML", "utc": "UTC", "ui": "UI", "usd": "USD", "ok": "OK",
}

func words(s string) []string {
	var out []string
	for _, chunk := range regexp.MustCompile(`[^A-Za-z0-9]+`).Split(s, -1) {
		// Split camel humps but keep acronym runs ("ID", "URL") together.
		for _, w := range splitCamel(chunk) {
			if w != "" {
				out = append(out, strings.ToLower(w))
			}
		}
	}
	return out
}

func splitCamel(s string) []string {
	var out []string
	runes := []rune(s)
	start := 0
	for i := 1; i < len(runes); i++ {
		prev, cur := runes[i-1], runes[i]
		next := rune(0)
		if i+1 < len(runes) {
			next = runes[i+1]
		}
		if (unicode.IsLower(prev) || unicode.IsDigit(prev)) && unicode.IsUpper(cur) ||
			unicode.IsUpper(prev) && unicode.IsUpper(cur) && next != 0 && unicode.IsLower(next) {
			out = append(out, string(runes[start:i]))
			start = i
		}
	}
	return append(out, string(runes[start:]))
}

func goName(s string) string {
	var b strings.Builder
	for _, w := range words(s) {
		if v, ok := initialisms[w]; ok {
			b.WriteString(v)
			continue
		}
		b.WriteString(strings.ToUpper(w[:1]) + w[1:])
	}
	name := b.String()
	if name == "" {
		return "Value"
	}
	if unicode.IsDigit(rune(name[0])) {
		name = "X" + name
	}
	return name
}

var keywords = map[string]bool{"type": true, "func": true, "range": true, "map": true, "default": true, "select": true, "case": true, "go": true, "chan": true, "interface": true, "package": true, "import": true, "var": true, "const": true, "return": true, "struct": true, "switch": true, "for": true, "if": true, "else": true, "break": true, "continue": true, "defer": true, "goto": true, "fallthrough": true, "ctx": true, "body": true, "params": true, "s": true, "q": true, "out": true, "err": true, "req": true}

func lowerName(s string) string {
	n := goName(s)
	ws := words(s)
	if len(ws) > 0 {
		if v, ok := initialisms[ws[0]]; ok {
			n = strings.ToLower(v) + n[len(v):]
		} else {
			n = strings.ToLower(n[:1]) + n[1:]
		}
	}
	if keywords[n] {
		n += "Arg"
	}
	return n
}

type gen struct {
	spec    spec
	emitted map[string]bool
	models  bytes.Buffer
	pending []string
	inline  map[string]*schema
	// patch holds request body types of PATCH operations; their optional
	// strings are pointers so a caller can send "" to clear a field.
	patch map[string]bool
}

func refName(ref string) string { return ref[strings.LastIndex(ref, "/")+1:] }

func (g *gen) need(name string) {
	if !g.emitted[name] {
		g.emitted[name] = true
		g.pending = append(g.pending, name)
	}
}

// goType maps a schema to a Go type. owner names inline object types.
func (g *gen) goType(s *schema, owner string) string {
	if s == nil {
		return "any"
	}
	if s.Ref != "" {
		n := refName(s.Ref)
		g.need(n)
		return n
	}
	switch s.Type.main() {
	case "string":
		if s.ContentEncoding == "base64" {
			return "[]byte"
		}
		if s.Format == "date-time" {
			return "time.Time"
		}
		return "string"
	case "integer":
		if s.Format == "int32" {
			return "int32"
		}
		return "int64"
	case "number":
		return "float64"
	case "boolean":
		return "bool"
	case "array":
		return "[]" + g.goType(s.Items, owner+"Item")
	case "object":
		if len(s.Properties) > 0 {
			if _, dup := g.spec.Components.Schemas[owner]; dup {
				log.Fatalf("inline type %s collides with a schema", owner)
			}
			g.inline[owner] = s
			g.need(owner)
			return owner
		}
		ap := strings.TrimSpace(string(s.AdditionalProperties))
		if ap != "" && ap != "false" && ap != "true" && ap != "{}" {
			var inner schema
			if err := json.Unmarshal(s.AdditionalProperties, &inner); err != nil {
				log.Fatal(err)
			}
			return "map[string]" + g.goType(&inner, owner+"Value")
		}
		return "map[string]any"
	}
	return "any"
}

func isScalar(t string) bool {
	switch t {
	case "bool", "int32", "int64", "float64", "string", "time.Time":
		return true
	}
	return false
}

func comment(b *bytes.Buffer, indent, text string) {
	text = strings.TrimSpace(text)
	if text == "" {
		return
	}
	for _, line := range strings.Split(text, "\n") {
		fmt.Fprintf(b, "%s// %s\n", indent, strings.TrimRight(line, " "))
	}
}

func sentence(s string) string {
	s = strings.TrimSpace(strings.Split(strings.TrimSpace(s), "\n\n")[0])
	if s != "" && !strings.HasSuffix(s, ".") {
		s += "."
	}
	return s
}

func (g *gen) emitModel(name string) {
	s := g.spec.Components.Schemas[name]
	if s == nil {
		s = g.inline[name]
	}
	b := &g.models
	desc := sentence(s.Description)
	if desc == "" {
		desc = "is part of the axonpush API contract."
	}
	if !strings.HasPrefix(desc, name+" ") {
		desc = name + " " + lowerFirst(desc)
	}
	comment(b, "", desc)
	if len(s.Properties) == 0 {
		fmt.Fprintf(b, "type %s map[string]any\n\n", name)
		return
	}
	fmt.Fprintf(b, "type %s struct {\n", name)
	keys := make([]string, 0, len(s.Properties))
	for k := range s.Properties {
		if k != "$schema" {
			keys = append(keys, k)
		}
	}
	sort.Strings(keys)
	used := map[string]bool{}
	for _, k := range keys {
		p := s.Properties[k]
		field := goName(k)
		for used[field] {
			field += "Alt"
		}
		used[field] = true
		t := g.goType(p, name+field)
		required := slices.Contains(s.Required, k)
		nullable := p.Type.nullable()
		tag := k
		switch {
		case required && !nullable:
		case t == "string" && g.patch[name]:
			t = "*string"
			tag += ",omitempty"
		case t == "bool" || t == "int32" || t == "int64" || t == "float64" || t == "time.Time":
			t = "*" + t
			tag += ",omitempty"
		case isScalar(t) || strings.HasPrefix(t, "[]") || strings.HasPrefix(t, "map[") || t == "any":
			tag += ",omitempty"
		default:
			t = "*" + t
			tag += ",omitempty"
		}
		doc := sentence(p.Description)
		if len(p.Enum) > 0 {
			vals := make([]string, len(p.Enum))
			for i, v := range p.Enum {
				vals[i] = fmt.Sprint(v)
			}
			doc = strings.TrimSpace(doc + " One of: " + strings.Join(vals, ", ") + ".")
		}
		if p.ReadOnly {
			doc = strings.TrimSpace(doc + " Read-only.")
		}
		comment(b, "\t", doc)
		fmt.Fprintf(b, "\t%s %s `json:%q`\n", field, t, tag)
	}
	b.WriteString("}\n\n")
}

func lowerFirst(s string) string {
	if s == "" {
		return s
	}
	r := []rune(s)
	if len(r) > 1 && unicode.IsUpper(r[1]) {
		return s
	}
	r[0] = unicode.ToLower(r[0])
	return string(r)
}

type method struct {
	op       operation
	verb     string
	path     string
	service  string
	name     string
	retry    string
	failOpen bool
}

func main() {
	specPath := flag.String("spec", "../../contract/openapi.sdk.json", "contract path")
	outDir := flag.String("out", ".", "output directory")
	flag.Parse()
	raw, err := os.ReadFile(*specPath)
	if err != nil {
		log.Fatal(err)
	}
	g := &gen{emitted: map[string]bool{}, inline: map[string]*schema{}, patch: map[string]bool{}}
	if err := json.Unmarshal(raw, &g.spec); err != nil {
		log.Fatal(err)
	}

	var methods []method
	seen := map[string]string{}
	for path, item := range g.spec.Paths {
		for verb, rawOp := range item {
			if !slices.Contains([]string{"get", "post", "put", "patch", "delete"}, verb) {
				continue
			}
			var op operation
			if err := json.Unmarshal(rawOp, &op); err != nil {
				log.Fatal(err)
			}
			if skip(op.OperationID) {
				continue
			}
			r, ok := methodOverrides[op.OperationID]
			if !ok {
				parts := strings.SplitN(op.OperationID, ".", 2)
				svc := serviceAlias[parts[0]]
				if svc == "" {
					svc = goName(parts[0])
				}
				r = route{svc, goName(parts[1])}
			}
			key := r.service + "." + r.name
			if prev, dup := seen[key]; dup {
				log.Fatalf("%s and %s both map to %s", prev, op.OperationID, key)
			}
			seen[key] = op.OperationID
			m := method{op: op, verb: strings.ToUpper(verb), path: path, service: r.service, name: r.name}
			if retry, ok := ingest[op.OperationID]; ok {
				m.retry, m.failOpen = retry, true
			}
			methods = append(methods, m)
		}
	}
	sort.Slice(methods, func(i, j int) bool {
		if methods[i].service != methods[j].service {
			return methods[i].service < methods[j].service
		}
		return methods[i].name < methods[j].name
	})

	var svc bytes.Buffer
	svc.WriteString("// Code generated by internal/gen from contract/openapi.sdk.json. DO NOT EDIT.\n\npackage axonpush\n\nimport (\n\t\"context\"\n\t\"net/http\"\n\t\"net/url\"\n\t\"strconv\"\n)\n\n")
	svc.WriteString("var _ = strconv.Itoa\nvar _ = url.PathEscape\n\n")
	services := []string{}
	for _, m := range methods {
		if !slices.Contains(services, m.service) {
			services = append(services, m.service)
		}
	}
	if !slices.Contains(services, "Events") {
		services = append(services, "Events")
		sort.Strings(services)
	}
	svc.WriteString("type services struct {\n")
	for _, s := range services {
		fmt.Fprintf(&svc, "\t// %s groups the %s operations.\n\t%s *%sService\n", s, splitWords(s), s, s)
	}
	svc.WriteString("}\n\nfunc (c *Client) initServices() {\n")
	for _, s := range services {
		fmt.Fprintf(&svc, "\tc.%s = &%sService{c: c}\n", s, s)
	}
	svc.WriteString("}\n\n")
	for _, s := range services {
		fmt.Fprintf(&svc, "// %sService calls the %s operations. Obtain it from Client.%s.\ntype %sService struct{ c *Client }\n\n", s, splitWords(s), s, s)
	}
	var params bytes.Buffer
	for _, m := range methods {
		g.emitMethod(&svc, &params, m)
	}
	svc.Write(params.Bytes())

	for _, n := range []string{"EventBody", "EventOutputBody"} {
		g.need(n)
	}
	for len(g.pending) > 0 {
		n := g.pending[0]
		g.pending = g.pending[1:]
		g.emitModel(n)
	}
	header := "// Code generated by internal/gen from contract/openapi.sdk.json. DO NOT EDIT.\n\npackage axonpush\n\nimport \"time\"\n\nvar _ time.Time\n\n"
	write(filepath.Join(*outDir, "models_gen.go"), append([]byte(header), g.models.Bytes()...))
	write(filepath.Join(*outDir, "services_gen.go"), svc.Bytes())

	var ops bytes.Buffer
	ops.WriteString("# Generated by internal/gen. Contract operations and the Go method that calls each.\n")
	lines := []string{}
	for _, m := range methods {
		lines = append(lines, m.op.OperationID+" "+m.service+"."+m.name)
	}
	lines = append(lines, "createEvent Events.Publish")
	sort.Strings(lines)
	ops.WriteString(strings.Join(lines, "\n") + "\n")
	if err := os.WriteFile(filepath.Join(*outDir, "internal", "gen", "operations.txt"), ops.Bytes(), 0o644); err != nil {
		log.Fatal(err)
	}
}

func splitWords(s string) string {
	ws := words(s)
	return strings.Join(ws, " ")
}

func skip(id string) bool {
	for _, p := range excludedPrefixes {
		if strings.HasPrefix(id, p) {
			return true
		}
	}
	_, ok := excluded[id]
	return ok
}

func write(path string, src []byte) {
	out, err := format.Source(src)
	if err != nil {
		_ = os.WriteFile(path+".broken", src, 0o644)
		log.Fatalf("%s: %v", path, err)
	}
	if err := os.WriteFile(path, out, 0o644); err != nil {
		log.Fatal(err)
	}
}

func (g *gen) emitMethod(b, pb *bytes.Buffer, m method) {
	op := m.op
	var pathParams, queryParams []parameter
	for _, p := range op.Parameters {
		switch p.In {
		case "path":
			pathParams = append(pathParams, p)
		case "query":
			queryParams = append(queryParams, p)
		case "header":
			log.Fatalf("%s: header parameters are not supported", op.OperationID)
		}
	}
	args := []string{"ctx context.Context"}
	for _, p := range pathParams {
		args = append(args, lowerName(p.Name)+" string")
	}
	bodyType := ""
	if op.RequestBody != nil {
		mt, ok := op.RequestBody.Content["application/json"]
		if !ok {
			log.Fatalf("%s: non-JSON request body", op.OperationID)
		}
		bodyType = g.goType(mt.Schema, m.service+m.name+"Body")
		if m.verb == "PATCH" {
			g.patch[bodyType] = true
		}
		if strings.HasPrefix(bodyType, "map[") || strings.HasPrefix(bodyType, "[]") {
			args = append(args, "body "+bodyType)
		} else {
			args = append(args, "body *"+bodyType)
		}
	}
	paramsType := ""
	if len(queryParams) > 0 {
		paramsType = m.service + m.name + "Params"
		if _, dup := g.spec.Components.Schemas[paramsType]; dup {
			log.Fatalf("params type %s collides with a schema", paramsType)
		}
		args = append(args, "params *"+paramsType)
		g.emitParams(pb, paramsType, m, queryParams)
	}

	respType := ""
	var codes []string
	for code := range op.Responses {
		if strings.HasPrefix(code, "2") {
			codes = append(codes, code)
		}
	}
	sort.Strings(codes)
	if len(codes) > 0 {
		if mt, ok := op.Responses[codes[0]].Content["application/json"]; ok {
			respType = g.goType(mt.Schema, m.service+m.name+"Response")
		}
	}
	unwrapField, unwrapType := "", ""
	if f, ok := unwrap[op.OperationID]; ok {
		s := g.spec.Components.Schemas[respType]
		if s == nil || s.Properties[f] == nil {
			log.Fatalf("%s: cannot unwrap %s", op.OperationID, f)
		}
		unwrapField = goName(f)
		unwrapType = g.goType(s.Properties[f], respType+unwrapField)
	}

	ret := "error"
	switch {
	case unwrapType != "":
		ret = "(" + unwrapType + ", error)"
	case respType == "":
	case strings.HasPrefix(respType, "[]") || strings.HasPrefix(respType, "map["):
		ret = "(" + respType + ", error)"
	default:
		ret = "(*" + respType + ", error)"
	}

	summary := sentence(op.Summary)
	if summary == "" {
		summary = "Calls the " + op.OperationID + " operation."
	}
	fmt.Fprintf(b, "// %s calls %s %s (operation %s): %s\n", m.name, m.verb, m.path, op.OperationID, lowerFirst(summary))
	if d := strings.TrimSpace(op.Description); d != "" && d != strings.TrimSpace(op.Summary) {
		b.WriteString("//\n")
		comment(b, "", d)
	}
	if m.failOpen {
		b.WriteString("//\n// With fail-open enabled a connection failure returns a nil result and a nil error.\n")
	}
	fmt.Fprintf(b, "func (s *%sService) %s(%s) %s {\n", m.service, m.name, strings.Join(args, ", "), ret)

	pathExpr := buildPath(m.path, pathParams)
	fmt.Fprintf(b, "\treq := &request{method: http.Method%s, path: %s, op: %q", titleVerb(m.verb), pathExpr, op.OperationID)
	if m.retry != "" {
		fmt.Fprintf(b, ", retrySafe: %s, failOpen: true", m.retry)
	}
	b.WriteString("}\n")
	if paramsType != "" {
		b.WriteString("\tif params != nil {\n\t\treq.query = params.values()\n\t}\n")
	}
	if bodyType != "" {
		b.WriteString("\tif body != nil {\n\t\treq.body = body\n\t}\n")
	}
	switch {
	case ret == "error":
		b.WriteString("\treturn s.c.do(ctx, req, nil)\n")
	case unwrapType != "":
		fmt.Fprintf(b, "\tvar out %s\n\tif err := s.c.do(ctx, req, &out); err != nil {\n\t\treturn nil, err\n\t}\n", respType)
		fmt.Fprintf(b, "\tif req.failedOpen {\n\t\treturn nil, nil\n\t}\n\treturn out.%s, nil\n", unwrapField)
	case strings.HasPrefix(respType, "[]") || strings.HasPrefix(respType, "map["):
		fmt.Fprintf(b, "\tvar out %s\n\tif err := s.c.do(ctx, req, &out); err != nil {\n\t\treturn nil, err\n\t}\n\treturn out, nil\n", respType)
	default:
		fmt.Fprintf(b, "\tout := new(%s)\n\tif err := s.c.do(ctx, req, out); err != nil {\n\t\treturn nil, err\n\t}\n", respType)
		b.WriteString("\tif req.failedOpen {\n\t\treturn nil, nil\n\t}\n\treturn out, nil\n")
	}
	b.WriteString("}\n\n")
}

func titleVerb(v string) string { return v[:1] + strings.ToLower(v[1:]) }

func buildPath(path string, params []parameter) string {
	var parts []string
	rest := path
	for {
		i := strings.Index(rest, "{")
		if i < 0 {
			break
		}
		j := strings.Index(rest, "}")
		if i > 0 {
			parts = append(parts, fmt.Sprintf("%q", rest[:i]))
		}
		name := rest[i+1 : j]
		found := false
		for _, p := range params {
			if p.Name == name {
				found = true
			}
		}
		if !found {
			log.Fatalf("%s: undeclared path parameter %s", path, name)
		}
		parts = append(parts, "url.PathEscape("+lowerName(name)+")")
		rest = rest[j+1:]
	}
	if rest != "" {
		parts = append(parts, fmt.Sprintf("%q", rest))
	}
	return strings.Join(parts, " + ")
}

func (g *gen) emitParams(b *bytes.Buffer, name string, m method, params []parameter) {
	fmt.Fprintf(b, "// %s holds the optional query parameters of %sService.%s.\n// Zero values are omitted.\ntype %s struct {\n", name, m.service, m.name, name)
	type field struct{ name, wire, typ string }
	var fields []field
	used := map[string]bool{}
	for _, p := range params {
		f := goName(p.Name)
		for used[f] {
			f += "Alt"
		}
		used[f] = true
		t := "string"
		switch p.Schema.Type.main() {
		case "integer":
			t = "int64"
		case "number":
			t = "float64"
		case "boolean":
			t = "*bool"
		case "array":
			t = "[]string"
		}
		doc := sentence(p.Desc)
		if doc == "" {
			doc = sentence(p.Schema.Description)
		}
		if len(p.Schema.Enum) > 0 {
			vals := make([]string, len(p.Schema.Enum))
			for i, v := range p.Schema.Enum {
				vals[i] = fmt.Sprint(v)
			}
			doc = strings.TrimSpace(doc + " One of: " + strings.Join(vals, ", ") + ".")
		}
		if p.Required {
			doc = strings.TrimSpace(doc + " Required.")
		}
		comment(b, "\t", doc)
		fmt.Fprintf(b, "\t%s %s\n", f, t)
		fields = append(fields, field{f, p.Name, t})
	}
	fmt.Fprintf(b, "}\n\nfunc (p *%s) values() url.Values {\n\tq := url.Values{}\n", name)
	for _, f := range fields {
		switch f.typ {
		case "string":
			fmt.Fprintf(b, "\tif p.%s != \"\" {\n\t\tq.Set(%q, p.%s)\n\t}\n", f.name, f.wire, f.name)
		case "int64":
			fmt.Fprintf(b, "\tif p.%s != 0 {\n\t\tq.Set(%q, strconv.FormatInt(p.%s, 10))\n\t}\n", f.name, f.wire, f.name)
		case "float64":
			fmt.Fprintf(b, "\tif p.%s != 0 {\n\t\tq.Set(%q, strconv.FormatFloat(p.%s, 'f', -1, 64))\n\t}\n", f.name, f.wire, f.name)
		case "*bool":
			fmt.Fprintf(b, "\tif p.%s != nil {\n\t\tq.Set(%q, strconv.FormatBool(*p.%s))\n\t}\n", f.name, f.wire, f.name)
		case "[]string":
			fmt.Fprintf(b, "\tif len(p.%s) > 0 {\n\t\tq.Set(%q, joinValues(p.%s))\n\t}\n", f.name, f.wire, f.name)
		}
	}
	b.WriteString("\treturn q\n}\n\n")
}
