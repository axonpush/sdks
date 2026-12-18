import { readFileSync } from "node:fs";
import { HttpResponse, http } from "msw";
import { setupServer } from "msw/node";
import { afterAll, afterEach, beforeAll, describe, expect, it } from "vitest";
import { createEventBatch } from "../_internal/api/sdk.gen.js";
import { Transport } from "../_internal/transport.js";
import { AxonPush } from "../client.js";
import { resolveSettings } from "../config.js";
import { type ActionEnvelope, verifyActionEnvelope } from "../sar.js";

const BASE = "http://action-signing-test.local";
const fixture = JSON.parse(
  readFileSync(new URL("./fixtures/sar-action-v1.json", import.meta.url), "utf8"),
) as { privateKeySeedHex: string; publicKeyX: string };

const server = setupServer();
beforeAll(() => server.listen({ onUnhandledRequest: "error" }));
afterAll(() => server.close());
afterEach(() => server.resetHandlers());

interface Captured {
  url: string;
  method: string;
  headers: Headers;
  body: string;
}

function capture(request: Request, body: string): Captured {
  return { url: request.url, method: request.method, headers: request.headers, body };
}

function envelopeOf(captured: Captured): ActionEnvelope {
  return {
    method: captured.method,
    targetUri: captured.url,
    contentDigest: captured.headers.get("content-digest") ?? "",
    agentId: captured.headers.get("x-agent-id") ?? "",
    runId: captured.headers.get("x-agent-run-id") ?? "",
    signatureInput: captured.headers.get("signature-input") ?? "",
    signature: captured.headers.get("signature") ?? "",
  };
}

function settings(overrides: Record<string, unknown> = {}) {
  return resolveSettings({
    apiKey: "test-key",
    baseUrl: BASE,
    failOpen: false,
    maxRetries: 0,
    actionSigning: {
      privateKey: fixture.privateKeySeedHex,
      agentId: "maintenance-dispatch-agent",
      runId: "run-0001",
    },
    ...overrides,
  });
}

describe("SAR-Action-v1 transport signing", () => {
  it("signs POST /event and the signature verifies against the transmitted body", async () => {
    let seen: Captured | undefined;
    server.use(
      http.post(`${BASE}/event`, async ({ request }) => {
        seen = capture(request, await request.text());
        return HttpResponse.json({ id: "evt_1" });
      }),
    );
    const client = new AxonPush(settings());
    await client.events.publish({
      identifier: "create_work_order",
      payload: { priority: "P2" },
      channelId: "channel-1",
      agentId: "maintenance-dispatch-agent",
      dedupKey: "event-1",
    });
    expect(seen).toBeDefined();
    const envelope = envelopeOf(seen!);
    expect(envelope.agentId).toBe("maintenance-dispatch-agent");
    expect(envelope.runId).toBe("run-0001");
    expect(
      verifyActionEnvelope({
        envelope,
        body: seen!.body,
        publicKey: fixture.publicKeyX,
      }),
    ).toMatchObject({ ok: true });
  });

  it("signs POST /events/batch", async () => {
    let seen: Captured | undefined;
    server.use(
      http.post(`${BASE}/events/batch`, async ({ request }) => {
        seen = capture(request, await request.text());
        return HttpResponse.json({ results: [] });
      }),
    );
    const transport = new Transport(settings());
    await transport.invoke(createEventBatch, {
      body: { events: [{ identifier: "a", channel_id: "channel-1", payload: {}, dedupKey: "d1" }] },
    });
    expect(seen).toBeDefined();
    expect(
      verifyActionEnvelope({
        envelope: envelopeOf(seen!),
        body: seen!.body,
        publicKey: fixture.publicKeyX,
      }),
    ).toMatchObject({ ok: true });
  });

  it("re-signs every retry attempt with a fresh nonce", async () => {
    const attempts: Captured[] = [];
    server.use(
      http.post(`${BASE}/event`, async ({ request }) => {
        attempts.push(capture(request, await request.text()));
        return attempts.length < 3
          ? HttpResponse.json({ message: "retry" }, { status: 503 })
          : HttpResponse.json({ id: "evt_1" });
      }),
    );
    const client = new AxonPush(settings({ maxRetries: 2 }));
    await client.events.publish({
      identifier: "create_work_order",
      payload: { priority: "P2" },
      channelId: "channel-1",
      agentId: "maintenance-dispatch-agent",
      dedupKey: "retry-event",
    });
    expect(attempts).toHaveLength(3);
    const signatures = new Set<string>();
    const nonces = new Set<string>();
    for (const attempt of attempts) {
      const envelope = envelopeOf(attempt);
      expect(
        verifyActionEnvelope({
          envelope,
          body: attempt.body,
          publicKey: fixture.publicKeyX,
        }),
      ).toMatchObject({ ok: true });
      signatures.add(envelope.signature);
      nonces.add(envelope.signatureInput.match(/;nonce="([^"]+)"/)?.[1] ?? "");
    }
    expect(signatures.size).toBe(3);
    expect(nonces.size).toBe(3);
  });

  it("leaves GET and non-ingest POST requests unsigned", async () => {
    const seen: Captured[] = [];
    server.use(
      http.get(`${BASE}/healthz`, async ({ request }) => {
        seen.push(capture(request, ""));
        return HttpResponse.json({ status: "ok" });
      }),
      http.post(`${BASE}/channels`, async ({ request }) => {
        seen.push(capture(request, await request.text()));
        return HttpResponse.json({ id: "chan-1" });
      }),
    );
    const transport = new Transport(settings());
    const getHealthz = (args: any) => args.client.get({ url: "/healthz", ...args });
    await transport.invoke(getHealthz, {});
    const postChannel = (args: any) => args.client.post({ url: "/channels", ...args });
    await transport.invoke(postChannel, { body: { name: "support" } });
    expect(seen).toHaveLength(2);
    for (const request of seen) {
      expect(request.headers.get("signature")).toBeNull();
      expect(request.headers.get("signature-input")).toBeNull();
      expect(request.headers.get("content-digest")).toBeNull();
    }
  });

  it("is opt-in and validates resolved signing settings", () => {
    const plain = resolveSettings({ baseUrl: BASE });
    expect(plain.actionSigning).toBeUndefined();
    expect(() =>
      resolveSettings({
        actionSigning: {
          privateKey: fixture.privateKeySeedHex,
          agentId: "",
          runId: "run-0001",
        },
      }),
    ).toThrow();
    expect(() =>
      resolveSettings({
        actionSigning: {
          privateKey: fixture.privateKeySeedHex,
          agentId: "agent",
          runId: "run",
          lifetime: 61,
        },
      }),
    ).toThrow();
  });
});
