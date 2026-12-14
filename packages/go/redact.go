package axonpush

import (
	"bytes"
	"encoding/json"
	"regexp"
	"strings"
)

// Redacted replaces every masked credential.
const Redacted = "[REDACTED]"

var (
	secretKeyRe   = regexp.MustCompile(`(?i)(^|\.)(authorization|proxy-authorization|cookie|set-cookie|password|passwd|secret|client[-_.]?secret|api[-_.]?key|access[-_.]?key|access[-_.]?token|refresh[-_.]?token|session[-_.]?token|private[-_.]?key)$`)
	credentialRes = []*regexp.Regexp{
		regexp.MustCompile(`(?i)\bBearer\s+[^\s"'<>]+`),
		regexp.MustCompile(`(?i)\bBearer(?:%20|%2520)+[^\s"'<>&%]+`),
		regexp.MustCompile(`\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+`),
		regexp.MustCompile(`\.eJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{20,}`),
		regexp.MustCompile(`\bak_[A-Za-z0-9_-]{16,}`),
		regexp.MustCompile(`-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----[\s\S]*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----`),
	}
	queryParamRe   = regexp.MustCompile(`(?i)((?:[?&;]|%3F|%26|%253F|%2526)([A-Za-z0-9_.\-\[\]]+)(?:=|%3D|%253D))([^&#;\s"'<>]+)`)
	paramSepRe     = regexp.MustCompile(`[-_.\[\]]+`)
	secretParamSet = map[string]bool{"token": true, "secret": true, "password": true, "passwd": true, "pwd": true, "pass": true, "passcode": true, "signature": true, "sig": true, "credential": true, "credentials": true, "session": true, "sessionid": true, "sid": true, "auth": true, "authorization": true, "apikey": true, "key": true, "code": true, "jwt": true, "otp": true}
	secretWords    = []string{"token", "secret", "passw", "signature", "credential", "apikey", "accesskey", "privatekey", "sessionid", "authorization"}
)

func secretParam(name string) bool {
	lower := strings.ToLower(name)
	for _, part := range paramSepRe.Split(lower, -1) {
		if secretParamSet[part] {
			return true
		}
	}
	joined := paramSepRe.ReplaceAllString(lower, "")
	for _, w := range secretWords {
		if strings.Contains(joined, w) {
			return true
		}
	}
	return false
}

// MaskText masks credentials embedded in free text: bearer tokens, JWTs, ak_
// keys, PEM private keys and the values of secret-looking query parameters.
// Everything else is left as is.
func MaskText(s string) string {
	for _, re := range credentialRes {
		s = re.ReplaceAllString(s, Redacted)
	}
	return queryParamRe.ReplaceAllStringFunc(s, func(m string) string {
		sub := queryParamRe.FindStringSubmatch(m)
		if secretParam(sub[2]) {
			return sub[1] + Redacted
		}
		return m
	})
}

// IsSecretKey reports whether a map key names a credential, such as
// "authorization", "api_key" or "http.request.header.authorization".
func IsSecretKey(key string) bool { return secretKeyRe.MatchString(key) }

// MaskCredentials returns a deep copy of v with credentials masked, matching
// the server's rules. Values under secret-named keys and extraKeys (matched
// case-insensitively) become Redacted, and strings are passed through
// MaskText. Nothing else is dropped or truncated. Values other than maps,
// slices and scalars are converted through their JSON form.
func MaskCredentials(v any, extraKeys ...string) any {
	extra := make(map[string]bool, len(extraKeys))
	for _, k := range extraKeys {
		extra[strings.ToLower(k)] = true
	}
	return maskValue(v, extra)
}

func maskValue(v any, extra map[string]bool) any {
	switch t := v.(type) {
	case nil, bool, int, int8, int16, int32, int64, uint, uint8, uint16, uint32, uint64, float32, float64, json.Number:
		return v
	case string:
		return MaskText(t)
	case []any:
		out := make([]any, len(t))
		for i, x := range t {
			out[i] = maskValue(x, extra)
		}
		return out
	case []string:
		out := make([]string, len(t))
		for i, x := range t {
			out[i] = MaskText(x)
		}
		return out
	case map[string]any:
		out := make(map[string]any, len(t))
		for k, x := range t {
			if IsSecretKey(k) || extra[strings.ToLower(k)] {
				out[k] = Redacted
			} else {
				out[k] = maskValue(x, extra)
			}
		}
		return out
	case map[string]string:
		out := make(map[string]string, len(t))
		for k, x := range t {
			if IsSecretKey(k) || extra[strings.ToLower(k)] {
				out[k] = Redacted
			} else {
				out[k] = MaskText(x)
			}
		}
		return out
	}
	raw, err := json.Marshal(v)
	if err != nil {
		return v
	}
	dec := json.NewDecoder(bytes.NewReader(raw))
	dec.UseNumber()
	var generic any
	if err := dec.Decode(&generic); err != nil {
		return v
	}
	return maskValue(generic, extra)
}

func maskMap(m map[string]any, extra []string) map[string]any {
	if m == nil {
		return nil
	}
	out, _ := MaskCredentials(m, extra...).(map[string]any)
	return out
}
