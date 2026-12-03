function stringProperty(value: object, key: string): string | undefined {
  try {
    const field = (value as Record<string, unknown>)[key];
    return typeof field === "string" ? field : undefined;
  } catch {
    // Error.stack can run a caller-supplied prepareStackTrace or accessor.
    return undefined;
  }
}

/** Recognize native errors across browser realms without trusting a plain stack field. */
export function isNativeError(value: unknown): value is Error {
  if (!value || typeof value !== "object") return false;
  try {
    return (
      value instanceof Error ||
      ["[object Error]", "[object DOMException]"].includes(Object.prototype.toString.call(value))
    );
  } catch {
    return false;
  }
}

/** A readable native error body, without evaluating its stack formatter. */
export function exceptionSummary(value: Error): string {
  const name = stringProperty(value, "name") || stringProperty(value, "type");
  const message = stringProperty(value, "message");
  return [name ?? "", message ?? ""].filter(Boolean).join(": ") || "Error";
}

/** Preserve captured metadata without serializing arbitrary Error properties. */
export function exceptionAttributes(value: unknown): Record<string, string> {
  if (!value || typeof value !== "object") return {};
  const native = isNativeError(value);
  const name = native
    ? stringProperty(value, "name") || stringProperty(value, "type")
    : stringProperty(value, "type") || stringProperty(value, "name");
  const message = stringProperty(value, "message");
  const stack = stringProperty(value, "stack");
  // Pino/Winston serialize errors into records. A business field named stack
  // alone is not evidence of an exception.
  const serialized =
    typeof stack === "string" &&
    typeof message === "string" &&
    ((!!name && /(?:Error|Exception)$/.test(name)) ||
      /(?:^|\n)\s*at\s|^[\w.$]+(?:Error|Exception):/.test(stack));
  if (!native && !serialized) return {};
  return {
    ...(name ? { "exception.type": name } : {}),
    ...(message !== undefined ? { "exception.message": message } : {}),
    ...(stack ? { "exception.stacktrace": stack } : {}),
  };
}

/** Legacy framework error fields alongside the standard attributes. */
export function exceptionPayload(value: unknown): Record<string, unknown> {
  const attributes = exceptionAttributes(value);
  return {
    error: attributes["exception.message"] ?? "",
    error_type: attributes["exception.type"] ?? "",
    attributes,
  };
}

/** Turn errors under `err` / `error` into plain records so they serialise in full. */
export function exceptionContext(context: Record<string, unknown>): Record<string, unknown> {
  const out = { ...context };
  for (const key of ["err", "error"]) {
    if (Object.hasOwn(out, key)) out[key] = errorRecord(out[key], new Set());
  }
  return out;
}

function errorRecord(value: unknown, seen: Set<object>): unknown {
  const attributes = exceptionAttributes(value);
  if (!Object.keys(attributes).length || !value || typeof value !== "object") return value;
  if (seen.has(value)) return "[circular cause]";
  seen.add(value);
  if (isNativeError(value)) {
    const record: Record<string, unknown> = {
      name: attributes["exception.type"],
      message: attributes["exception.message"],
      stack: attributes["exception.stacktrace"],
    };
    const cause = (value as { cause?: unknown }).cause;
    if (cause !== undefined) record.cause = errorRecord(cause, seen);
    return record;
  }
  const record: Record<string, unknown> = {};
  try {
    for (const [field, descriptor] of Object.entries(Object.getOwnPropertyDescriptors(value))) {
      if (descriptor.enumerable && "value" in descriptor) {
        Object.defineProperty(record, field, {
          value: descriptor.value,
          writable: true,
          enumerable: true,
          configurable: true,
        });
      }
    }
  } catch {
    // A proxy may refuse inspection; keep whichever diagnostics were readable.
  }
  if (attributes["exception.type"]) record.type ??= attributes["exception.type"];
  if (attributes["exception.message"] !== undefined)
    record.message = attributes["exception.message"];
  if (attributes["exception.stacktrace"]) record.stack = attributes["exception.stacktrace"];
  if (Object.hasOwn(record, "cause")) record.cause = errorRecord(record.cause, seen);
  return record;
}
