package axonpush

import (
	"crypto/ed25519"
	"crypto/rand"
	"crypto/sha256"
	"encoding/base64"
	"encoding/json"
	"errors"
	"regexp"
	"strconv"
	"time"
)

// ActionProfile is the signature tag carried by SAR-Action-v1.
const ActionProfile = "sar-action-v1"

// ActionMaxLifetime bounds expires minus created in seconds.
const ActionMaxLifetime = 60

// ActionSkew is the allowed signer clock lead in seconds.
const ActionSkew = 5

const actionComponents = `("@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id")`

var (
	actionInputPattern     = regexp.MustCompile(`^sar=\("@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id"\);created=([0-9]{1,15});expires=([0-9]{1,15});keyid="([A-Za-z0-9_-]{43})";alg="ed25519";nonce="([A-Za-z0-9_-]{22,43})";tag="sar-action-v1"$`)
	actionSignaturePattern = regexp.MustCompile(`^sar=:([A-Za-z0-9+/]{86}==):$`)
	actionDigestPattern    = regexp.MustCompile(`^sha-256=:([A-Za-z0-9+/]{43}=):$`)
	actionIDPattern        = regexp.MustCompile(`^[\x21-\x7e]{1,256}$`)
	actionMethods          = map[string]bool{"POST": true, "PUT": true, "PATCH": true, "DELETE": true}
)

// ActionEnvelope carries everything a verifier needs besides the public key.
type ActionEnvelope struct {
	Method         string `json:"method"`
	TargetURI      string `json:"targetUri"`
	ContentDigest  string `json:"contentDigest"`
	AgentID        string `json:"agentId"`
	RunID          string `json:"runId"`
	SignatureInput string `json:"signatureInput"`
	Signature      string `json:"signature"`
}

// ActionParams are the parsed Signature-Input parameters.
type ActionParams struct {
	Created int64
	Expires int64
	KeyID   string
	Nonce   string
}

// ActionFailureReason classifies a rejected action envelope.
type ActionFailureReason string

// Verification failure reasons.
const (
	ActionFailureFormat    ActionFailureReason = "format"
	ActionFailureDigest    ActionFailureReason = "digest"
	ActionFailureSignature ActionFailureReason = "signature"
	ActionFailureTime      ActionFailureReason = "time"
)

// ActionVerification is the result of VerifyActionEnvelope.
type ActionVerification struct {
	OK     bool
	Params ActionParams
	Reason ActionFailureReason
}

// SignActionOptions describes one request to sign.
type SignActionOptions struct {
	PrivateKey ed25519.PrivateKey
	Method     string
	TargetURI  string
	Body       []byte
	AgentID    string
	RunID      string
	// Created is Unix seconds; zero uses the current time.
	Created int64
	// Lifetime is 1 to 60 seconds; zero uses ActionMaxLifetime.
	Lifetime int
	// Nonce is 16 to 32 random bytes; nil generates 24 random bytes.
	Nonce []byte
}

// VerifyActionOptions describes one envelope to verify.
type VerifyActionOptions struct {
	Envelope  ActionEnvelope
	Body      []byte
	PublicKey ed25519.PublicKey
	// Now bounds the time window; the zero time skips it.
	Now time.Time
}

// ActionDigest returns the Content-Digest header value for body.
func ActionDigest(body []byte) string {
	sum := sha256.Sum256(body)
	return "sha-256=:" + base64.StdEncoding.EncodeToString(sum[:]) + ":"
}

// ParseActionPublicKey decodes the base64url JWK x member.
func ParseActionPublicKey(x string) (ed25519.PublicKey, error) {
	raw, err := base64.RawURLEncoding.DecodeString(x)
	if err != nil || len(raw) != ed25519.PublicKeySize || base64.RawURLEncoding.EncodeToString(raw) != x {
		return nil, errors.New("an Ed25519 public key is required")
	}
	return ed25519.PublicKey(raw), nil
}

// ActionKeyID is the base64url RFC 7638 JWK thumbprint of a public key.
func ActionKeyID(public ed25519.PublicKey) string {
	thumb, _ := json.Marshal(struct {
		Crv string `json:"crv"`
		Kty string `json:"kty"`
		X   string `json:"x"`
	}{"Ed25519", "OKP", base64.RawURLEncoding.EncodeToString(public)})
	sum := sha256.Sum256(thumb)
	return base64.RawURLEncoding.EncodeToString(sum[:])
}

func actionParamsString(created, expires int64, keyID, nonce string) string {
	return `(` + `"@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id"` + `);created=` +
		strconv.FormatInt(created, 10) + `;expires=` + strconv.FormatInt(expires, 10) +
		`;keyid="` + keyID + `";alg="ed25519";nonce="` + nonce + `";tag="` + ActionProfile + `"`
}

func actionValidURI(uri string) bool {
	if len(uri) == 0 || len(uri) > 8192 {
		return false
	}
	for _, c := range uri {
		if c <= 32 || c >= 127 {
			return false
		}
	}
	return true
}

func actionEnvelopeBase(e ActionEnvelope) (string, ActionParams, bool) {
	var p ActionParams
	if !actionMethods[e.Method] || !actionValidURI(e.TargetURI) || !actionDigestPattern.MatchString(e.ContentDigest) ||
		!actionIDPattern.MatchString(e.AgentID) || !actionIDPattern.MatchString(e.RunID) {
		return "", p, false
	}
	m := actionInputPattern.FindStringSubmatch(e.SignatureInput)
	if m == nil {
		return "", p, false
	}
	p.Created, _ = strconv.ParseInt(m[1], 10, 64)
	p.Expires, _ = strconv.ParseInt(m[2], 10, 64)
	p.KeyID, p.Nonce = m[3], m[4]
	nonce, err := base64.RawURLEncoding.DecodeString(p.Nonce)
	if err != nil || len(nonce) < 16 || len(nonce) > 32 || base64.RawURLEncoding.EncodeToString(nonce) != p.Nonce {
		return "", p, false
	}
	if p.Expires <= p.Created || p.Expires-p.Created > ActionMaxLifetime {
		return "", p, false
	}
	base := `"@method": ` + e.Method + "\n" +
		`"@target-uri": ` + e.TargetURI + "\n" +
		`"content-digest": ` + e.ContentDigest + "\n" +
		`"x-agent-id": ` + e.AgentID + "\n" +
		`"x-agent-run-id": ` + e.RunID + "\n" +
		`"@signature-params": ` + actionParamsString(p.Created, p.Expires, p.KeyID, p.Nonce)
	return base, p, true
}

// ActionSignatureBase returns the RFC 9421 signature base after validating fields.
func ActionSignatureBase(e ActionEnvelope) (string, ActionParams, error) {
	base, p, ok := actionEnvelopeBase(e)
	if !ok {
		return "", p, errors.New("malformed SAR-Action-v1 envelope")
	}
	return base, p, nil
}

// ActionHeaders returns the HTTP headers carrying an envelope.
func ActionHeaders(e ActionEnvelope) map[string]string {
	return map[string]string{
		"content-digest":  e.ContentDigest,
		"x-agent-id":      e.AgentID,
		"x-agent-run-id":  e.RunID,
		"signature-input": e.SignatureInput,
		"signature":       e.Signature,
	}
}

// SignActionEnvelope builds and signs a SAR-Action-v1 envelope.
func SignActionEnvelope(o SignActionOptions) (ActionEnvelope, error) {
	if o.Created == 0 {
		o.Created = time.Now().Unix()
	}
	if o.Lifetime == 0 {
		o.Lifetime = ActionMaxLifetime
	}
	if len(o.PrivateKey) != ed25519.PrivateKeySize || o.Created < 0 ||
		o.Lifetime < 1 || o.Lifetime > ActionMaxLifetime {
		return ActionEnvelope{}, errors.New("invalid SAR-Action-v1 signing input")
	}
	var nonce []byte
	if o.Nonce == nil {
		nonce = make([]byte, 24)
		if _, err := rand.Read(nonce); err != nil {
			return ActionEnvelope{}, err
		}
	} else {
		nonce = append([]byte(nil), o.Nonce...)
	}
	if len(nonce) < 16 || len(nonce) > 32 {
		return ActionEnvelope{}, errors.New("invalid SAR-Action-v1 signing input")
	}
	pub := o.PrivateKey.Public().(ed25519.PublicKey)
	e := ActionEnvelope{
		Method:        o.Method,
		TargetURI:     o.TargetURI,
		ContentDigest: ActionDigest(o.Body),
		AgentID:       o.AgentID,
		RunID:         o.RunID,
	}
	e.SignatureInput = "sar=" + actionParamsString(
		o.Created,
		o.Created+int64(o.Lifetime),
		ActionKeyID(pub),
		base64.RawURLEncoding.EncodeToString(nonce),
	)
	base, _, ok := actionEnvelopeBase(e)
	if !ok {
		return ActionEnvelope{}, errors.New("invalid SAR-Action-v1 signing input")
	}
	e.Signature = "sar=:" + base64.StdEncoding.EncodeToString(ed25519.Sign(o.PrivateKey, []byte(base))) + ":"
	return e, nil
}

// VerifyActionEnvelope verifies the digest, signature and time window, classifying failures.
func VerifyActionEnvelope(o VerifyActionOptions) ActionVerification {
	base, p, ok := actionEnvelopeBase(o.Envelope)
	if o.Envelope.ContentDigest != ActionDigest(o.Body) {
		if ok {
			return ActionVerification{Reason: ActionFailureDigest}
		}
		return ActionVerification{Reason: ActionFailureFormat}
	}
	if !ok {
		return ActionVerification{Reason: ActionFailureFormat}
	}
	if len(o.PublicKey) != ed25519.PublicKeySize || ActionKeyID(o.PublicKey) != p.KeyID {
		return ActionVerification{Reason: ActionFailureSignature}
	}
	m := actionSignaturePattern.FindStringSubmatch(o.Envelope.Signature)
	if m == nil {
		return ActionVerification{Reason: ActionFailureSignature}
	}
	sig, err := base64.StdEncoding.DecodeString(m[1])
	if err != nil || !ed25519.Verify(o.PublicKey, []byte(base), sig) {
		return ActionVerification{Reason: ActionFailureSignature}
	}
	if !o.Now.IsZero() {
		at := o.Now.Unix()
		if p.Created > at+ActionSkew || at >= p.Expires {
			return ActionVerification{Reason: ActionFailureTime}
		}
	}
	return ActionVerification{OK: true, Params: p}
}
