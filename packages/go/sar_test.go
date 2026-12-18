package axonpush

import (
	"crypto/ed25519"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"os"
	"reflect"
	"testing"
	"time"
)

type actionVector struct {
	Name          string            `json:"name"`
	Method        string            `json:"method"`
	TargetURI     string            `json:"targetUri"`
	Body          string            `json:"body"`
	AgentID       string            `json:"agentId"`
	RunID         string            `json:"runId"`
	Created       int64             `json:"created"`
	Expires       int64             `json:"expires"`
	Nonce         string            `json:"nonce"`
	SignatureBase string            `json:"signatureBase"`
	Headers       map[string]string `json:"headers"`
}

type invalidActionVector struct {
	Name     string         `json:"name"`
	Reason   string         `json:"reason"`
	Body     string         `json:"body"`
	Envelope ActionEnvelope `json:"envelope"`
	Now      int64          `json:"now"`
}

type actionFixture struct {
	PrivateKeySeedHex string                `json:"privateKeySeedHex"`
	PublicKeyX        string                `json:"publicKeyX"`
	KeyID             string                `json:"keyId"`
	Cases             []actionVector        `json:"cases"`
	Invalid           []invalidActionVector `json:"invalid"`
}

func loadActionFixture(t *testing.T) actionFixture {
	t.Helper()
	raw, err := os.ReadFile("testdata/sar-action-v1.json")
	if err != nil {
		t.Fatal(err)
	}
	var f actionFixture
	if err := json.Unmarshal(raw, &f); err != nil {
		t.Fatal(err)
	}
	return f
}

func actionTestKey(t *testing.T, seedHex string) ed25519.PrivateKey {
	t.Helper()
	seed, err := hex.DecodeString(seedHex)
	if err != nil {
		t.Fatal(err)
	}
	return ed25519.NewKeyFromSeed(seed)
}

func TestActionKeyIDMatchesFixture(t *testing.T) {
	f := loadActionFixture(t)
	pub, err := ParseActionPublicKey(f.PublicKeyX)
	if err != nil {
		t.Fatal(err)
	}
	if got := ActionKeyID(pub); got != f.KeyID {
		t.Fatalf("key id %q, want %q", got, f.KeyID)
	}
	if _, err := ParseActionPublicKey(f.PublicKeyX + "="); err == nil {
		t.Fatal("padded key must be rejected")
	}
}

func TestActionVectorsSignAndVerify(t *testing.T) {
	f := loadActionFixture(t)
	key := actionTestKey(t, f.PrivateKeySeedHex)
	pub, err := ParseActionPublicKey(f.PublicKeyX)
	if err != nil {
		t.Fatal(err)
	}
	if !reflect.DeepEqual(pub, key.Public().(ed25519.PublicKey)) {
		t.Fatal("fixture public key does not match seed")
	}
	for _, v := range f.Cases {
		nonce, err := base64.RawURLEncoding.DecodeString(v.Nonce)
		if err != nil {
			t.Fatalf("%s nonce: %v", v.Name, err)
		}
		e, err := SignActionEnvelope(SignActionOptions{
			PrivateKey: key,
			Method:     v.Method,
			TargetURI:  v.TargetURI,
			Body:       []byte(v.Body),
			AgentID:    v.AgentID,
			RunID:      v.RunID,
			Created:    v.Created,
			Lifetime:   int(v.Expires - v.Created),
			Nonce:      nonce,
		})
		if err != nil {
			t.Fatalf("%s sign: %v", v.Name, err)
		}
		if e.Method != v.Method || e.TargetURI != v.TargetURI || e.AgentID != v.AgentID || e.RunID != v.RunID {
			t.Errorf("%s envelope %+v", v.Name, e)
		}
		if e.ContentDigest != v.Headers["content-digest"] || e.SignatureInput != v.Headers["signature-input"] || e.Signature != v.Headers["signature"] {
			t.Errorf("%s envelope %+v", v.Name, e)
		}
		if !reflect.DeepEqual(ActionHeaders(e), v.Headers) {
			t.Errorf("%s headers %v", v.Name, ActionHeaders(e))
		}
		base, p, err := ActionSignatureBase(e)
		if err != nil {
			t.Fatalf("%s base: %v", v.Name, err)
		}
		if base != v.SignatureBase || p.KeyID != f.KeyID || p.Created != v.Created || p.Expires != v.Expires {
			t.Errorf("%s base/params mismatch", v.Name)
		}
		result := VerifyActionEnvelope(VerifyActionOptions{
			Envelope:  e,
			Body:      []byte(v.Body),
			PublicKey: pub,
			Now:       time.Unix(v.Created+1, 0).UTC(),
		})
		if !result.OK || result.Params.KeyID != f.KeyID || result.Params.Created != v.Created {
			t.Errorf("%s verify %+v", v.Name, result)
		}
	}
}

func TestActionInvalidVectors(t *testing.T) {
	f := loadActionFixture(t)
	pub, err := ParseActionPublicKey(f.PublicKeyX)
	if err != nil {
		t.Fatal(err)
	}
	for _, v := range f.Invalid {
		result := VerifyActionEnvelope(VerifyActionOptions{
			Envelope:  v.Envelope,
			Body:      []byte(v.Body),
			PublicKey: pub,
			Now:       time.Unix(v.Now, 0).UTC(),
		})
		if result.OK || string(result.Reason) != v.Reason {
			t.Errorf("%s: got ok=%v reason=%q, want %q", v.Name, result.OK, result.Reason, v.Reason)
		}
	}
}

func TestSignActionEnvelopeRejectsOutOfBoundsInput(t *testing.T) {
	f := loadActionFixture(t)
	key := actionTestKey(t, f.PrivateKeySeedHex)
	base := SignActionOptions{
		PrivateKey: key,
		Method:     "POST",
		TargetURI:  "https://api.axonpush.xyz/event",
		Body:       []byte(""),
		AgentID:    "agent",
		RunID:      "run",
		Created:    1797638400,
		Lifetime:   60,
	}
	cases := []SignActionOptions{
		func() SignActionOptions { o := base; o.Method = "GET"; return o }(),
		func() SignActionOptions { o := base; o.Lifetime = 61; return o }(),
		func() SignActionOptions { o := base; o.Nonce = make([]byte, 15); return o }(),
		func() SignActionOptions { o := base; o.Created = -1; return o }(),
		func() SignActionOptions { o := base; o.PrivateKey = ed25519.PrivateKey(make([]byte, 32)); return o }(),
	}
	for i, o := range cases {
		if _, err := SignActionEnvelope(o); err == nil {
			t.Errorf("case %d: expected error", i)
		}
	}
	first, err := SignActionEnvelope(base)
	if err != nil {
		t.Fatal(err)
	}
	second, err := SignActionEnvelope(base)
	if err != nil {
		t.Fatal(err)
	}
	if first.SignatureInput == second.SignatureInput {
		t.Error("default nonces must differ")
	}
}
