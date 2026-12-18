import type { KeyObject } from "node:crypto";
import { z } from "zod";

/**
 * Opt-in SAR-Action-v1 request signing for `POST /event` and
 * `POST /events/batch`. The private key stays in the process.
 */
export interface ActionSigningOptions {
  /** Ed25519 private key: PKCS8 KeyObject, 32-byte seed, hex seed or base64url seed. */
  privateKey: KeyObject | Uint8Array | string;
  /** Agent id registered for the key and covered by every signature. */
  agentId: string;
  /** Run id covered by every signature. */
  runId: string;
  /** Signature lifetime in seconds, 1 to 60. Default `60`. */
  lifetime?: number;
}

/** Resolved SAR-Action-v1 signing settings. */
export interface ResolvedActionSigning {
  privateKey: KeyObject | Uint8Array | string;
  agentId: string;
  runId: string;
  lifetime: number;
}

/**
 * Caller-supplied AxonPush configuration. Falsy values fall through to the
 * matching `AXONPUSH_*` environment variable; any field still unset after
 * that fall-through receives the documented default.
 */
export interface AxonPushOptions {
  /** API key minted via the AxonPush dashboard. Required at request time. */
  apiKey?: string;
  /** Tenant (organisation) UUID the API key belongs to. */
  tenantId?: string;
  /** Convenience alias for {@link tenantId}; takes precedence when set. */
  orgId?: string;
  /** Default app id used by resources that need one but didn't get one. */
  appId?: string;
  /** REST API base URL. Defaults to `https://api.axonpush.xyz`. */
  baseUrl?: string;
  /** Logical environment label (e.g. `production`, `staging`). */
  environment?: string;
  /**
   * Request timeout in milliseconds. Default `30_000`.
   *
   * `AXONPUSH_TIMEOUT` is expressed in **seconds**, matching the Python and
   * .NET SDKs; this option stays in milliseconds.
   */
  timeout?: number;
  /** Maximum number of retry attempts for retryable errors. Default `3`. */
  maxRetries?: number;
  /**
   * When true, swallow {@link APIConnectionError} and resolve `null` instead
   * of throwing. Default `true`, so a telemetry outage cannot take down the
   * calling application. Set `false` to surface transport failures.
   */
  failOpen?: boolean;
  /**
   * Extra key names whose values are masked before telemetry leaves the
   * process. Credentials are always masked; nothing else is dropped or
   * truncated.
   */
  redactKeys?: string[];
  /**
   * Opt-in SAR-Action-v1 signing for event ingest requests. When set, sends
   * POST `/event` and `/events/batch` with fresh Ed25519 signature headers.
   */
  actionSigning?: ActionSigningOptions;
}

/**
 * Fully-resolved settings produced by {@link resolveSettings}. Every optional
 * field on {@link AxonPushOptions} that has a sensible default is materialised
 * here so the rest of the SDK can rely on concrete values.
 */
export interface ResolvedSettings {
  apiKey: string | undefined;
  tenantId: string | undefined;
  orgId: string | undefined;
  appId: string | undefined;
  baseUrl: string;
  environment: string | undefined;
  timeout: number;
  maxRetries: number;
  failOpen: boolean;
  redactKeys: string[];
  actionSigning: ResolvedActionSigning | undefined;
}

const DEFAULT_BASE_URL = "https://api.axonpush.xyz";
const DEFAULT_TIMEOUT_SECONDS = 30;
const DEFAULT_MAX_RETRIES = 3;

function envString(name: string): string | undefined {
  if (typeof process === "undefined" || !process.env) return undefined;
  const v = process.env[name];
  return v && v.length > 0 ? v : undefined;
}

function envBool(name: string): boolean | undefined {
  const raw = envString(name);
  if (raw === undefined) return undefined;
  const lower = raw.toLowerCase();
  if (lower === "true" || lower === "1" || lower === "yes") return true;
  if (lower === "false" || lower === "0" || lower === "no") return false;
  return undefined;
}

function envInt(name: string): number | undefined {
  const raw = envString(name);
  if (raw === undefined) return undefined;
  const n = Number(raw);
  return Number.isFinite(n) && n >= 0 ? n : undefined;
}

/**
 * Merge caller-supplied options with `AXONPUSH_*` environment variables and
 * documented defaults. Caller options always win when defined.
 *
 * @param options Optional partial configuration from the caller.
 * @returns A {@link ResolvedSettings} record with every default applied.
 */
export function resolveSettings(options?: AxonPushOptions): ResolvedSettings {
  const opts = options ?? {};
  const orgId = opts.orgId ?? envString("AXONPUSH_ORG_ID") ?? envString("AXONPUSH_TENANT_ID");
  const tenantId = opts.tenantId ?? envString("AXONPUSH_TENANT_ID") ?? orgId;
  const signingKey = opts.actionSigning?.privateKey ?? envString("AXONPUSH_SIGNING_KEY");
  const signingAgent = opts.actionSigning?.agentId ?? envString("AXONPUSH_AGENT_ID");
  const signingRun = opts.actionSigning?.runId ?? envString("AXONPUSH_AGENT_RUN_ID");
  const signingLifetime = opts.actionSigning?.lifetime ?? envInt("AXONPUSH_SIGNING_LIFETIME") ?? 60;
  let actionSigning: ResolvedActionSigning | undefined;
  if (signingKey !== undefined || signingAgent !== undefined || signingRun !== undefined) {
    if (!signingKey || !signingAgent || !signingRun) {
      throw new Error("actionSigning requires privateKey, agentId and runId");
    }
    if (!Number.isInteger(signingLifetime) || signingLifetime < 1 || signingLifetime > 60) {
      throw new RangeError("actionSigning.lifetime must be an integer from 1 to 60 seconds");
    }
    actionSigning = {
      privateKey: signingKey,
      agentId: signingAgent,
      runId: signingRun,
      lifetime: signingLifetime,
    };
  }
  const settings = {
    apiKey: opts.apiKey ?? envString("AXONPUSH_API_KEY"),
    tenantId,
    orgId: orgId ?? tenantId,
    appId: opts.appId ?? envString("AXONPUSH_APP_ID"),
    baseUrl: opts.baseUrl ?? envString("AXONPUSH_BASE_URL") ?? DEFAULT_BASE_URL,
    environment: opts.environment ?? envString("AXONPUSH_ENVIRONMENT"),
    timeout: opts.timeout ?? (envInt("AXONPUSH_TIMEOUT") ?? DEFAULT_TIMEOUT_SECONDS) * 1000,
    maxRetries: opts.maxRetries ?? envInt("AXONPUSH_MAX_RETRIES") ?? DEFAULT_MAX_RETRIES,
    failOpen: opts.failOpen ?? envBool("AXONPUSH_FAIL_OPEN") ?? true,
    redactKeys:
      opts.redactKeys ??
      envString("AXONPUSH_REDACT_KEYS")
        ?.split(",")
        .map((key) => key.trim())
        .filter(Boolean) ??
      [],
    actionSigning,
  };
  z.object({
    timeout: z.number().finite().positive(),
    maxRetries: z.number().finite().int().min(0),
  }).parse(settings);
  return settings;
}
