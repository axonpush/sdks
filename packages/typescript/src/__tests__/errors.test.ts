import { describe, expect, it } from "vitest";
import { AuthenticationError, fromResponse, RateLimitError, ValidationError } from "../errors.js";

const res = (status: number, headers: Record<string, string> = {}) =>
  new Response(null, { status, headers });

describe("fromResponse", () => {
  it("names the failing field from problem details", () => {
    const err = fromResponse(res(422), {
      title: "Unprocessable Entity",
      status: 422,
      detail: "validation failed",
      errors: [{ message: "expected length >= 1", location: "body.name", value: "" }],
    });
    expect(err).toBeInstanceOf(ValidationError);
    expect(err.message).toBe("validation failed: body.name: expected length >= 1");
    expect(err.errors).toEqual([
      { message: "expected length >= 1", location: "body.name", value: "" },
    ]);
  });

  it("uses detail as the message", () => {
    const err = fromResponse(res(401), {
      title: "Unauthorized",
      status: 401,
      detail: "authentication required",
    });
    expect(err).toBeInstanceOf(AuthenticationError);
    expect(err.message).toBe("authentication required");
    expect(err.errors).toEqual([]);
  });

  it("falls back to title, keeping Retry-After", () => {
    const err = fromResponse(res(429, { "retry-after": "3" }), { title: "Too Many Requests" });
    expect(err).toBeInstanceOf(RateLimitError);
    expect(err.message).toBe("Too Many Requests");
    expect((err as RateLimitError).retryAfter).toBe(3);
  });

  it("still reads the older envelope", () => {
    const err = fromResponse(res(400), {
      code: "bad",
      message: "nope",
      hint: "fix it",
      requestId: "r1",
    });
    expect([err.code, err.message, err.hint, err.requestId]).toEqual([
      "bad",
      "nope",
      "fix it",
      "r1",
    ]);
  });
});
