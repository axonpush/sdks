import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import { isSecretKey, maskCredentials, maskText } from "../redaction.js";

const fixture = JSON.parse(
  readFileSync(
    join(
      dirname(fileURLToPath(import.meta.url)),
      "..",
      "..",
      "..",
      "..",
      "contract",
      "fixtures",
      "credential-masking.json",
    ),
    "utf-8",
  ),
);

describe("contract: credential masking", () => {
  it.each(fixture.keys.masked as string[])("masks the %s key", (key) => {
    expect(isSecretKey(key)).toBe(true);
    expect(maskCredentials({ [key]: "value" })).toEqual({ [key]: fixture.replacement });
  });

  it.each(fixture.keys.kept as string[])("keeps the %s key", (key) => {
    expect(isSecretKey(key)).toBe(false);
    expect(maskCredentials({ [key]: "value" })).toEqual({ [key]: "value" });
  });

  it.each(fixture.strings as { in: string; out: string }[])("masks text $in", (vector) => {
    expect(maskText(vector.in)).toBe(vector.out);
  });

  it("masks documents without changing anything else", () => {
    for (const vector of fixture.documents as { in: unknown; out: unknown }[]) {
      const original = structuredClone(vector.in);
      expect(maskCredentials(vector.in)).toEqual(vector.out);
      expect(vector.in).toEqual(original);
    }
  });
});

describe("maskCredentials", () => {
  it("never truncates content", () => {
    const long = "界".repeat(10_000);
    expect(maskCredentials({ "gen_ai.input.messages": long, note: long })).toEqual({
      "gen_ai.input.messages": long,
      note: long,
    });
  });

  it("masks extra keys case-insensitively", () => {
    expect(maskCredentials({ CustomerEmail: "a@b.test", keep: 1 }, ["customeremail"])).toEqual({
      CustomerEmail: "[REDACTED]",
      keep: 1,
    });
  });
});
