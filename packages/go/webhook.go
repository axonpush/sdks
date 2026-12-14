package axonpush

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"errors"
	"strconv"
	"strings"
	"time"
)

// Webhook signature headers.
const (
	// WebhookSignatureHeader carries the deprecated body-only signature.
	WebhookSignatureHeader = "X-AxonPush-Signature"
	// WebhookSignatureV2Header carries hex HMAC-SHA256 over timestamp + "." + body.
	WebhookSignatureV2Header = "X-AxonPush-Signature-V2"
	// WebhookTimestampHeader carries the delivery time in Unix seconds.
	WebhookTimestampHeader = "X-AxonPush-Timestamp"
	// InboundWebhookSignatureHeader is expected by inbound webhook ingest.
	InboundWebhookSignatureHeader = "x-webhook-signature"
)

// ErrInvalidSignature is returned when a webhook signature does not verify.
var ErrInvalidSignature = errors.New("axonpush: invalid webhook signature")

// SignWebhook returns the hex HMAC-SHA256 of body under secret, the scheme
// used by X-AxonPush-Signature and inbound x-webhook-signature.
func SignWebhook(secret string, body []byte) string {
	m := hmac.New(sha256.New, []byte(secret))
	m.Write(body)
	return hex.EncodeToString(m.Sum(nil))
}

// SignWebhookV2 returns the X-AxonPush-Signature-V2 value for timestamp
// (Unix seconds, as sent) and body.
func SignWebhookV2(secret, timestamp string, body []byte) string {
	m := hmac.New(sha256.New, []byte(secret))
	m.Write([]byte(timestamp))
	m.Write([]byte{'.'})
	m.Write(body)
	return hex.EncodeToString(m.Sum(nil))
}

// VerifyWebhook checks a body-only signature in constant time.
func VerifyWebhook(secret string, body []byte, signature string) error {
	if !hmac.Equal([]byte(SignWebhook(secret, body)), []byte(strings.ToLower(strings.TrimSpace(signature)))) {
		return ErrInvalidSignature
	}
	return nil
}

// VerifyWebhookV2 checks an X-AxonPush-Signature-V2 signature in constant
// time and rejects timestamps further than tolerance from now. A tolerance
// of zero defaults to five minutes.
func VerifyWebhookV2(secret, timestamp string, body []byte, signature string, tolerance time.Duration) error {
	if tolerance <= 0 {
		tolerance = 5 * time.Minute
	}
	secs, err := strconv.ParseInt(strings.TrimSpace(timestamp), 10, 64)
	if err != nil {
		return ErrInvalidSignature
	}
	if d := time.Since(time.Unix(secs, 0)); d > tolerance || d < -tolerance {
		return ErrInvalidSignature
	}
	if !hmac.Equal([]byte(SignWebhookV2(secret, timestamp, body)), []byte(strings.ToLower(strings.TrimSpace(signature)))) {
		return ErrInvalidSignature
	}
	return nil
}
