import { HttpResponse, http } from "msw";
import { setupServer } from "msw/node";
import { afterAll, afterEach, beforeAll, expect, it, vi } from "vitest";
import { AxonPush } from "../client.js";
import { BackgroundPublisher } from "../integrations/_publisher.js";
import { logger } from "../logger.js";

const BASE = "http://batch-test.local";
const server = setupServer();

beforeAll(() => server.listen({ onUnhandledRequest: "error" }));
afterAll(() => server.close());
afterEach(() => {
  server.resetHandlers();
  vi.restoreAllMocks();
});

const client = (maxRetries: number) =>
  new AxonPush({
    apiKey: "test-key",
    tenantId: "tenant-1",
    baseUrl: BASE,
    environment: "staging",
    failOpen: true,
    maxRetries,
  });
const event = (identifier: string) => ({
  identifier,
  channelId: "ch-1",
  payload: { text: 'quote " and é' },
});

it("retries a refused batch with the same dedup keys and accepts any 2xx", async () => {
  const bodies: any[] = [];
  server.use(
    http.post(`${BASE}/events/batch`, async ({ request }) => {
      expect(request.headers.get("x-axonpush-api-key")).toBe("test-key");
      expect(request.headers.get("x-axonpush-environment")).toBe("staging");
      expect(request.headers.get("content-type")).toContain("application/json");
      const body = (await request.json()) as { events: unknown[] };
      bodies.push(body);
      if (bodies.length === 1) return HttpResponse.json({ title: "busy" }, { status: 503 });
      return HttpResponse.json(
        { results: body.events.map((_, index) => ({ index, status: "accepted" })) },
        { status: 207 },
      );
    }),
  );
  const pub = new BackgroundPublisher(client(1));
  pub.submit(event("a"));
  pub.submit(event("b"));
  expect(await pub.flush()).toBe(true);
  await pub.close();
  expect(bodies).toHaveLength(2);
  expect(bodies[1]).toEqual(bodies[0]);
  expect(bodies[0].events[0].payload.text).toBe('quote " and é');
  expect([pub.droppedCount, pub.failedCount]).toEqual([0, 0]);
});

it("counts losses during an outage even when the client fails open", async () => {
  vi.spyOn(logger, "warn").mockImplementation(() => {});
  server.use(http.post(`${BASE}/events/batch`, () => HttpResponse.error()));
  const pub = new BackgroundPublisher(client(0));
  pub.submit(event("a"));
  pub.submit(event("b"));
  await pub.flush();
  await pub.close();
  expect(pub.failedCount).toBe(2);
});

it("reports calls that failed open", async () => {
  const warn = vi.spyOn(logger, "warn").mockImplementation(() => {});
  server.use(http.post(`${BASE}/event`, () => HttpResponse.error()));
  const axonpush = client(0);
  expect(await axonpush.events.publish(event("a"))).toBeNull();
  expect(await axonpush.events.publish(event("b"))).toBeNull();
  expect(warn).toHaveBeenCalledTimes(1);
  expect(warn.mock.calls[0]?.[0]).toContain("failOpen");
});
