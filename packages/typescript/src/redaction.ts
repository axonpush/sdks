/**
 * Client-side credential masking for telemetry.
 *
 * Telemetry is sent in full, as given. The only change made on the way out is
 * masking credentials, using the same rules as the axonpush server: secret-named
 * keys, credentials found in free text and the values of secret-looking query
 * parameters become `[REDACTED]`.
 */

export const REDACTED = "[REDACTED]";

const SECRET_KEY =
  /(^|\.)(authorization|proxy-authorization|cookie|set-cookie|password|passwd|secret|client[-_.]?secret|api[-_.]?key|access[-_.]?key|access[-_.]?token|refresh[-_.]?token|session[-_.]?token|private[-_.]?key)$/i;
const CREDENTIAL_PATTERNS = [
  /\bBearer\s+[^\s"'<>]+/gi,
  /\bBearer(?:%20|%2520)+[^\s"'<>&%]+/gi,
  /\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+/g,
  /\.eJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{20,}/g,
  /\bak_[A-Za-z0-9_-]{16,}/g,
  /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----[\s\S]*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/g,
];
const QUERY_PARAM =
  /((?:[?&;]|%3F|%26|%253F|%2526)([A-Za-z0-9_.\-[\]]+)(?:=|%3D|%253D))([^&#;\s"'<>]+)/gi;
const SECRET_PARAM_PARTS = new Set([
  "token",
  "secret",
  "password",
  "passwd",
  "pwd",
  "pass",
  "passcode",
  "signature",
  "sig",
  "credential",
  "credentials",
  "session",
  "sessionid",
  "sid",
  "auth",
  "authorization",
  "apikey",
  "key",
  "code",
  "jwt",
  "otp",
]);
const SECRET_PARAM_WORDS = [
  "token",
  "secret",
  "passw",
  "signature",
  "credential",
  "apikey",
  "accesskey",
  "privatekey",
  "sessionid",
  "authorization",
];
const PARAM_SEPARATORS = /[-_.[\]]+/g;

function secretParam(name: string): boolean {
  const lower = name.toLowerCase();
  if (lower.split(PARAM_SEPARATORS).some((part) => SECRET_PARAM_PARTS.has(part))) return true;
  const joined = lower.replace(PARAM_SEPARATORS, "");
  return SECRET_PARAM_WORDS.some((word) => joined.includes(word));
}

/** Mask credentials embedded in free text, leaving everything else as is. */
export function maskText(value: string): string {
  let next = value;
  for (const pattern of CREDENTIAL_PATTERNS) next = next.replace(pattern, REDACTED);
  return next.replace(QUERY_PARAM, (match, prefix: string, name: string) =>
    secretParam(name) ? prefix + REDACTED : match,
  );
}

export function isSecretKey(key: string): boolean {
  return SECRET_KEY.test(key);
}

/**
 * Return a recursively copied value with credentials masked. `extraKeys`
 * names further keys to mask, matched case-insensitively.
 */
export function maskCredentials<T>(value: T, extraKeys: readonly string[] = []): T {
  const extra = new Set(extraKeys.map((key) => key.toLowerCase()));
  const visit = (current: unknown): unknown => {
    if (typeof current === "string") return maskText(current);
    if (Array.isArray(current)) return current.map(visit);
    if (!current || typeof current !== "object") return current;
    const toJSON = (current as { toJSON?: unknown }).toJSON;
    if (typeof toJSON === "function") return visit(toJSON.call(current));
    const output: Record<string, unknown> = {};
    for (const [key, child] of Object.entries(current as Record<string, unknown>)) {
      output[key] = isSecretKey(key) || extra.has(key.toLowerCase()) ? REDACTED : visit(child);
    }
    return output;
  };
  return visit(value) as T;
}
