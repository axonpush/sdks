import { runInNewContext } from "node:vm";
import { describe, expect, it } from "vitest";
import type { AxonPush } from "../../client.js";
import {
  exceptionAttributes,
  exceptionContext,
  isNativeError,
} from "../../integrations/_exceptions.js";
import { AxonPushCallbackHandler } from "../../integrations/langchain.js";
import type { PublishParams } from "../../resources/events.js";

describe("exception diagnostics", () => {
  it("copies serialized error context without invoking prototype setters", () => {
    const err = JSON.parse(
      '{"type":"Error","message":"fixture","stack":"Error: fixture","__proto__":{"injected":true}}',
    );
    const context = exceptionContext({ err });
    const copy = context.err as Record<string, unknown>;
    expect(Object.getPrototypeOf(copy)).toBe(Object.prototype);
    expect(Object.hasOwn(copy, "__proto__")).toBe(true);
    expect(copy.injected).toBeUndefined();
  });

  it("does not mistake an arbitrary business stack property for an exception", () => {
    expect(exceptionAttributes({ stack: "worker-tier", pending: 3 })).toEqual({});
    expect(isNativeError({ name: "Error", message: "record", stack: "Error: record" })).toBe(false);
  });

  it("recognizes a native error from another realm", () => {
    const error = runInNewContext("new TypeError('cross-realm fixture')");
    expect(error instanceof Error).toBe(false);
    expect(isNativeError(error)).toBe(true);
    expect(exceptionAttributes(error)).toMatchObject({
      "exception.type": "TypeError",
      "exception.message": "cross-realm fixture",
    });
  });

  it("publishes framework failure metadata when a native stack getter throws", async () => {
    const published: PublishParams[] = [];
    const client = {
      events: {
        async publish(params: PublishParams) {
          published.push(params);
        },
      },
    } as unknown as AxonPush;
    const handler = new AxonPushCallbackHandler({ client, channelId: "synthetic" });
    const error = new TypeError("actual application failure");
    Object.defineProperty(error, "stack", {
      get() {
        throw new Error("formatter unavailable");
      },
    });
    expect(() => handler.handleChainError(error, "synthetic-run")).not.toThrow();
    await Promise.resolve();
    expect(published).toHaveLength(1);
    const payload = published[0]!.payload as Record<string, unknown>;
    expect(payload.error).toBe("actual application failure");
    expect(payload.attributes).toEqual({
      "exception.type": "TypeError",
      "exception.message": "actual application failure",
    });
  });

  it("sends two-megabyte stacks and messages in full without mutating input", () => {
    const stack = `Error: fixture\n    at run (/app/worker.ts:42:9)\n${"x".repeat(2 * 1024 * 1024)}`;
    const message = "m".repeat(8192);
    const error = Object.assign(new Error(message), { stack });
    const attributes = exceptionAttributes(error);
    expect(attributes["exception.stacktrace"]).toBe(stack);
    expect(attributes["exception.message"]).toBe(message);
    const cause = { type: "Error", message, stack };
    const serialized = { type: "Error", message, stack, custom: "preserved", cause };
    const context = exceptionContext({ err: serialized, "exception.stacktrace": stack });
    const err = context.err as Record<string, unknown>;
    expect(err.stack).toBe(stack);
    expect(err.message).toBe(message);
    expect(err.custom).toBe("preserved");
    expect((err.cause as Record<string, string>).stack).toBe(stack);
    expect(context["exception.stacktrace"]).toBe(stack);
    expect(serialized.stack).toBe(stack);
  });

  it("keeps every level of a long cause chain and stops at cycles", () => {
    let error: Error = new Error("level 0");
    for (let i = 1; i <= 20; i++) error = new Error(`level ${i}`, { cause: error });
    let node = exceptionContext({ err: error }).err as Record<string, unknown>;
    let depth = 0;
    while (node.cause) {
      node = node.cause as Record<string, unknown>;
      depth++;
    }
    expect(depth).toBe(20);
    expect(node.message).toBe("level 0");

    const a = new Error("a");
    const b = new Error("b", { cause: a });
    Object.assign(a, { cause: b });
    const looped = exceptionContext({ err: a }).err as Record<string, unknown>;
    expect((looped.cause as Record<string, unknown>).cause).toBe("[circular cause]");
  });
});
