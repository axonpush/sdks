import {
  createHash,
  createPrivateKey,
  createPublicKey,
  type KeyObject,
  randomBytes,
  sign,
  verify,
} from "node:crypto";

/** Tag value carried in every SAR-Action-v1 Signature-Input. */
export const SAR_ACTION_PROFILE = "sar-action-v1";
/** Maximum signature lifetime in seconds. */
export const SAR_ACTION_MAX_LIFETIME = 60;
/** Clock skew allowance for a signer ahead of the verifier, in seconds. */
export const SAR_ACTION_SKEW = 5;

const COMPONENTS = `("@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id")`;
const SIGNATURE_INPUT =
  /^sar=\("@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id"\);created=([0-9]{1,15});expires=([0-9]{1,15});keyid="([A-Za-z0-9_-]{43})";alg="ed25519";nonce="([A-Za-z0-9_-]{22,43})";tag="sar-action-v1"$/;
const SIGNATURE = /^sar=:([A-Za-z0-9+/]{86}==):$/;
const DIGEST = /^sha-256=:([A-Za-z0-9+/]{43}=):$/;
const IDENTIFIER = /^[\x21-\x7e]{1,256}$/;
const METHODS = new Set(["POST", "PUT", "PATCH", "DELETE"]);
const PKCS8_ED25519_PREFIX = Buffer.from("302e020100300506032b657004220420", "hex");
const SPKI_ED25519_PREFIX = Buffer.from("302a300506032b6570032100", "hex");

export type ActionPrivateKey = KeyObject | Uint8Array | string;
export type ActionPublicKey = KeyObject | Uint8Array | string;

/** Everything a verifier needs besides the public key. */
export interface ActionEnvelope {
  method: string;
  targetUri: string;
  contentDigest: string;
  agentId: string;
  runId: string;
  signatureInput: string;
  signature: string;
}

export interface ActionSignatureParams {
  created: number;
  expires: number;
  keyId: string;
  nonce: string;
}

export interface SignActionEnvelopeOptions {
  privateKey: ActionPrivateKey;
  method: string;
  targetUri: string;
  body: string | Uint8Array;
  agentId: string;
  runId: string;
  /** Unix seconds. Defaults to the current time. */
  created?: number;
  /** Seconds, 1 to 60. Defaults to 60. */
  lifetime?: number;
  /** 16 to 32 random bytes. Defaults to 24 random bytes. */
  nonce?: Uint8Array;
}

export interface VerifyActionEnvelopeOptions {
  envelope: ActionEnvelope;
  body: string | Uint8Array;
  publicKey: ActionPublicKey;
  /** Unix seconds. Defaults to the current time; 0 skips the time window. */
  now?: number;
}

export type ActionFailureReason = "format" | "digest" | "signature" | "time";

export type ActionVerification =
  | { ok: true; params: ActionSignatureParams }
  | { ok: false; reason: ActionFailureReason };

function bodyBytes(body: string | Uint8Array): Buffer {
  return typeof body === "string" ? Buffer.from(body, "utf8") : Buffer.from(body);
}

/** Content-Digest header value for the transmitted body bytes. */
export function actionDigest(body: string | Uint8Array): string {
  const sum = createHash("sha256").update(bodyBytes(body)).digest("base64");
  return `sha-256=:${sum}:`;
}

function seedBytes(key: Uint8Array): Buffer {
  if (key.length === 32) return Buffer.from(key);
  if (key.length === 64) {
    const seed = key.subarray(0, 32);
    const derived = createPublicKeyFromSeed(seed);
    if (derived?.equals(Buffer.from(key.subarray(32)))) return Buffer.from(seed);
  }
  throw new Error("An Ed25519 private key must be a 32-byte seed or a 64-byte seed||public key");
}

function parsePrivateKey(key: ActionPrivateKey): KeyObject {
  if (typeof key === "string") {
    const text = key.trim();
    if (/^[0-9a-fA-F]{64}$/.test(text)) {
      return createPrivateKey({
        key: Buffer.concat([PKCS8_ED25519_PREFIX, Buffer.from(text, "hex")]),
        format: "der",
        type: "pkcs8",
      });
    }
    let decoded: Buffer;
    try {
      decoded = Buffer.from(text, "base64url");
    } catch {
      throw new Error("An Ed25519 private key must be a 32-byte seed, hex seed or KeyObject");
    }
    if (decoded.length === 32 && decoded.toString("base64url") === text) {
      return parsePrivateKey(decoded);
    }
    throw new Error("An Ed25519 private key must be a 32-byte seed, hex seed or KeyObject");
  }
  if (key instanceof Uint8Array) {
    if (key.length === 48 && Buffer.from(key.subarray(0, 16)).equals(PKCS8_ED25519_PREFIX)) {
      return createPrivateKey({ key: Buffer.from(key), format: "der", type: "pkcs8" });
    }
    return createPrivateKey({
      key: Buffer.concat([PKCS8_ED25519_PREFIX, seedBytes(key)]),
      format: "der",
      type: "pkcs8",
    });
  }
  if (key.type !== "private" || key.asymmetricKeyType !== "ed25519") {
    throw new Error("An Ed25519 private KeyObject is required");
  }
  return key;
}

function parsePublicKey(key: ActionPublicKey): KeyObject {
  if (typeof key === "string") {
    const text = key.trim();
    if (/^[0-9a-fA-F]{64}$/.test(text)) return parsePublicKey(Buffer.from(text, "hex"));
    if (text.startsWith("-----BEGIN")) {
      const parsed = createPublicKey(text);
      if (parsed.asymmetricKeyType !== "ed25519")
        throw new Error("An Ed25519 public key is required");
      return parsed;
    }
    const decoded = Buffer.from(text, "base64url");
    if (decoded.length === 32 && decoded.toString("base64url") === text) {
      return parsePublicKey(decoded);
    }
    throw new Error("An Ed25519 public key is required");
  }
  if (key instanceof Uint8Array) {
    if (key.length === 32) {
      return createPublicKey({
        key: Buffer.concat([SPKI_ED25519_PREFIX, Buffer.from(key)]),
        format: "der",
        type: "spki",
      });
    }
    if (key.length === 44 && Buffer.from(key.subarray(0, 12)).equals(SPKI_ED25519_PREFIX)) {
      return createPublicKey({ key: Buffer.from(key), format: "der", type: "spki" });
    }
    throw new Error("An Ed25519 public key must be 32 bytes or a KeyObject");
  }
  if (key.type === "private") {
    const derived = createPublicKey(key);
    if (derived.asymmetricKeyType !== "ed25519")
      throw new Error("An Ed25519 public key is required");
    return derived;
  }
  if (key.asymmetricKeyType !== "ed25519") throw new Error("An Ed25519 public key is required");
  return key;
}

function createPublicKeyFromSeed(seed: Uint8Array): Buffer | null {
  try {
    const key = createPrivateKey({
      key: Buffer.concat([PKCS8_ED25519_PREFIX, Buffer.from(seed)]),
      format: "der",
      type: "pkcs8",
    });
    const der = createPublicKey(key).export({ format: "der", type: "spki" }) as Buffer;
    return der.subarray(-32);
  } catch {
    return null;
  }
}

function rawPublicKey(key: ActionPublicKey): Buffer {
  const der = parsePublicKey(key).export({ format: "der", type: "spki" }) as Buffer;
  return Buffer.from(der.subarray(-32));
}

/** Base64url RFC 7638 JWK thumbprint of an Ed25519 public key. */
export function actionKeyId(publicKey: ActionPublicKey): string {
  const x = rawPublicKey(publicKey).toString("base64url");
  const thumbprint = JSON.stringify({ crv: "Ed25519", kty: "OKP", x });
  return createHash("sha256").update(thumbprint).digest("base64url");
}

function signatureParamsString(
  created: number,
  expires: number,
  keyId: string,
  nonce: string,
): string {
  return `${COMPONENTS};created=${created};expires=${expires};keyid="${keyId}";alg="ed25519";nonce="${nonce}";tag="${SAR_ACTION_PROFILE}"`;
}

function validURI(uri: string): boolean {
  if (uri.length === 0 || uri.length > 8192) return false;
  for (const char of uri) {
    const code = char.codePointAt(0) ?? 0;
    if (code <= 32 || code >= 127) return false;
  }
  return true;
}

function envelopeBase(
  envelope: ActionEnvelope,
): { ok: true; base: string; params: ActionSignatureParams } | { ok: false } {
  if (
    !METHODS.has(envelope.method) ||
    !validURI(envelope.targetUri) ||
    !DIGEST.test(envelope.contentDigest) ||
    !IDENTIFIER.test(envelope.agentId) ||
    !IDENTIFIER.test(envelope.runId)
  ) {
    return { ok: false };
  }
  const match = SIGNATURE_INPUT.exec(envelope.signatureInput);
  if (!match) return { ok: false };
  const created = Number(match[1]);
  const expires = Number(match[2]);
  const keyId = match[3] ?? "";
  const nonce = match[4] ?? "";
  const nonceRaw = Buffer.from(nonce, "base64url");
  if (nonceRaw.length < 16 || nonceRaw.length > 32 || nonceRaw.toString("base64url") !== nonce) {
    return { ok: false };
  }
  if (expires <= created || expires - created > SAR_ACTION_MAX_LIFETIME) return { ok: false };
  const base =
    `"@method": ${envelope.method}\n` +
    `"@target-uri": ${envelope.targetUri}\n` +
    `"content-digest": ${envelope.contentDigest}\n` +
    `"x-agent-id": ${envelope.agentId}\n` +
    `"x-agent-run-id": ${envelope.runId}\n` +
    `"@signature-params": ${signatureParamsString(created, expires, keyId, nonce)}`;
  return { ok: true, base, params: { created, expires, keyId, nonce } };
}

/** RFC 9421 signature base for an envelope, after rejecting malformed fields. */
export function actionSignatureBase(envelope: ActionEnvelope): {
  base: string;
  params: ActionSignatureParams;
} {
  const parsed = envelopeBase(envelope);
  if (!parsed.ok) throw new Error("Malformed SAR-Action-v1 envelope");
  return { base: parsed.base, params: parsed.params };
}

/** Header values carrying an envelope on an HTTP request. */
export function actionHeaders(envelope: ActionEnvelope): Record<string, string> {
  return {
    "content-digest": envelope.contentDigest,
    "x-agent-id": envelope.agentId,
    "x-agent-run-id": envelope.runId,
    "signature-input": envelope.signatureInput,
    signature: envelope.signature,
  };
}

/** Build and sign a SAR-Action-v1 envelope for one HTTP request. */
export function signActionEnvelope(options: SignActionEnvelopeOptions): ActionEnvelope {
  const created = options.created ?? Math.floor(Date.now() / 1000);
  const lifetime = options.lifetime ?? SAR_ACTION_MAX_LIFETIME;
  const nonce = Buffer.from(options.nonce ?? randomBytes(24));
  if (
    !Number.isInteger(created) ||
    created < 0 ||
    created > 999_999_999_999_999 ||
    !Number.isInteger(lifetime) ||
    lifetime < 1 ||
    lifetime > SAR_ACTION_MAX_LIFETIME ||
    nonce.length < 16 ||
    nonce.length > 32
  ) {
    throw new Error("Invalid SAR-Action-v1 signing input");
  }
  const privateKey = parsePrivateKey(options.privateKey);
  const envelope: ActionEnvelope = {
    method: options.method,
    targetUri: options.targetUri,
    contentDigest: actionDigest(options.body),
    agentId: options.agentId,
    runId: options.runId,
    signatureInput: "",
    signature: "",
  };
  const keyId = actionKeyId(privateKey);
  envelope.signatureInput = `sar=${signatureParamsString(
    created,
    created + lifetime,
    keyId,
    nonce.toString("base64url"),
  )}`;
  const parsed = envelopeBase(envelope);
  if (!parsed.ok) throw new Error("Invalid SAR-Action-v1 signing input");
  const signature = sign(null, Buffer.from(parsed.base, "utf8"), privateKey);
  envelope.signature = `sar=:${signature.toString("base64")}:`;
  return envelope;
}

/** Verify an envelope and body against a public key, classifying failures. */
export function verifyActionEnvelope(options: VerifyActionEnvelopeOptions): ActionVerification {
  const { envelope, body } = options;
  const parsed = envelopeBase(envelope);
  if (envelope.contentDigest !== actionDigest(body)) {
    return { ok: false, reason: parsed.ok ? "digest" : "format" };
  }
  if (!parsed.ok) return { ok: false, reason: "format" };
  const publicKey = parsePublicKey(options.publicKey);
  if (actionKeyId(publicKey) !== parsed.params.keyId) {
    return { ok: false, reason: "signature" };
  }
  const match = SIGNATURE.exec(envelope.signature);
  if (!match) return { ok: false, reason: "signature" };
  const signature = Buffer.from(match[1] ?? "", "base64");
  if (
    signature.length !== 64 ||
    !verify(null, Buffer.from(parsed.base, "utf8"), publicKey, signature)
  ) {
    return { ok: false, reason: "signature" };
  }
  const now = options.now ?? Math.floor(Date.now() / 1000);
  if (now !== 0) {
    if (parsed.params.created > now + SAR_ACTION_SKEW || now >= parsed.params.expires) {
      return { ok: false, reason: "time" };
    }
  }
  return { ok: true, params: parsed.params };
}
