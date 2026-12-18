import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import {
  type ActionEnvelope,
  actionDigest,
  actionHeaders,
  actionKeyId,
  actionSignatureBase,
  signActionEnvelope,
  verifyActionEnvelope,
} from "../sar.js";

interface VectorCase {
  name: string;
  method: string;
  targetUri: string;
  body: string;
  agentId: string;
  runId: string;
  created: number;
  expires: number;
  nonce: string;
  signatureBase: string;
  headers: Record<string, string>;
}

interface InvalidCase {
  name: string;
  reason: string;
  body: string;
  envelope: ActionEnvelope;
  now: number;
}

const fixture = JSON.parse(
  readFileSync(new URL("./fixtures/sar-action-v1.json", import.meta.url), "utf8"),
) as {
  privateKeySeedHex: string;
  publicKeyX: string;
  keyId: string;
  cases: VectorCase[];
  invalid: InvalidCase[];
};

function envelopeOf(vector: VectorCase): ActionEnvelope {
  return {
    method: vector.method,
    targetUri: vector.targetUri,
    contentDigest: vector.headers["content-digest"] ?? "",
    agentId: vector.headers["x-agent-id"] ?? "",
    runId: vector.headers["x-agent-run-id"] ?? "",
    signatureInput: vector.headers["signature-input"] ?? "",
    signature: vector.headers.signature ?? "",
  };
}

describe("SAR-Action-v1 vectors", () => {
  it("derives the key id from the public key", () => {
    expect(actionKeyId(fixture.publicKeyX)).toBe(fixture.keyId);
  });

  for (const vector of fixture.cases) {
    it(`signs ${vector.name}`, () => {
      const envelope = signActionEnvelope({
        privateKey: fixture.privateKeySeedHex,
        method: vector.method,
        targetUri: vector.targetUri,
        body: vector.body,
        agentId: vector.agentId,
        runId: vector.runId,
        created: vector.created,
        lifetime: vector.expires - vector.created,
        nonce: Buffer.from(vector.nonce, "base64url"),
      });
      expect(envelope).toEqual(envelopeOf(vector));
      expect(actionHeaders(envelope)).toEqual(vector.headers);
      expect(actionSignatureBase(envelope).base).toBe(vector.signatureBase);
      expect(actionDigest(vector.body)).toBe(vector.headers["content-digest"]);
      expect(
        verifyActionEnvelope({
          envelope,
          body: vector.body,
          publicKey: fixture.publicKeyX,
          now: vector.created + 1,
        }),
      ).toMatchObject({ ok: true, params: { keyId: fixture.keyId, created: vector.created } });
    });
  }

  for (const vector of fixture.invalid) {
    it(`rejects ${vector.name} as ${vector.reason}`, () => {
      const result = verifyActionEnvelope({
        envelope: vector.envelope,
        body: vector.body,
        publicKey: fixture.publicKeyX,
        now: vector.now,
      });
      expect(result).toEqual({ ok: false, reason: vector.reason });
    });
  }

  it("rejects signing input outside the profile bounds", () => {
    expect(() =>
      signActionEnvelope({
        privateKey: fixture.privateKeySeedHex,
        method: "GET",
        targetUri: "https://api.axonpush.xyz/event",
        body: "",
        agentId: "agent",
        runId: "run",
        created: 1_797_638_400,
      }),
    ).toThrow();
    expect(() =>
      signActionEnvelope({
        privateKey: fixture.privateKeySeedHex,
        method: "POST",
        targetUri: "https://api.axonpush.xyz/event",
        body: "",
        agentId: "agent",
        runId: "run",
        created: 1_797_638_400,
        lifetime: 61,
      }),
    ).toThrow();
    expect(() =>
      signActionEnvelope({
        privateKey: fixture.privateKeySeedHex,
        method: "POST",
        targetUri: "https://api.axonpush.xyz/event",
        body: "",
        agentId: "agent",
        runId: "run",
        created: 1_797_638_400,
        nonce: new Uint8Array(15),
      }),
    ).toThrow();
  });
});
