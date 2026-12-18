/**
 * AxonPush — observability and event infrastructure for AI agent systems.
 *
 * Top-level package. Public API is re-exported here; internal helpers
 * live under `./_internal` and are not part of the supported surface.
 */

export type {
  ActivityEntity,
  ActivityObservation as Observation,
  ActivityReceipt as ObservationReceipt,
  ActivityRecord,
  ActivityRevision as WorkspaceRevision,
  ActivityTemplate as WorkspaceTemplate,
  ActivityWorkspace as Workspace,
  ActivityWorkspaceSpec as WorkspaceSpec,
} from "./_internal/api/types.gen.js";
// Core
export { AxonPush } from "./client.js";
export type { ActionSigningOptions, AxonPushOptions } from "./config.js";
export type { FieldError } from "./errors.js";
export {
  APIConnectionError,
  AuthenticationError,
  AxonPushError,
  ForbiddenError,
  NotFoundError,
  RateLimitError,
  RetryableError,
  ServerError,
  ValidationError,
} from "./errors.js";
export { EvidenceRecorder, type OversightDecision } from "./evidence.js";
// Integrations — primitives + helpers.
// Framework-specific installers are reachable via
// `@axonpush/sdk/integrations/<name>` per package.json `exports`.
export {
  type ChannelIdInput,
  coerceChannelId,
  type IntegrationConfig,
  safePublish,
} from "./integrations/_base.js";
export {
  BullMQPublisher,
  type BullMQPublisherOptions,
  type BullMQWorkerOptions,
  createBullMQWorker,
} from "./integrations/_bullmq_publisher.js";
export {
  BackgroundPublisher,
  type BackgroundPublisherOptions,
  DEFAULT_QUEUE_SIZE,
  DEFAULT_SHUTDOWN_TIMEOUT_MS,
  detectServerless,
  type Flushable,
  flushAfterInvocation,
  type OverflowPolicy,
  type PublisherMode,
} from "./integrations/_publisher.js";
export { AxonPushAnthropicTracer } from "./integrations/anthropic.js";
export {
  type ConsoleCaptureConfig,
  type ConsoleCaptureHandle,
  setupConsoleCapture,
} from "./integrations/console.js";
export { axonPushADKCallbacks } from "./integrations/google-adk.js";
export { AxonPushCallbackHandler } from "./integrations/langchain.js";
export { AxonPushLangGraphHandler } from "./integrations/langgraph.js";
export { AxonPushLlamaIndexHandler } from "./integrations/llamaindex.js";
export { AxonPushMastraExporter, AxonPushMastraHooks } from "./integrations/mastra.js";
export { AxonPushRunHooks } from "./integrations/openai-agents.js";
export { AxonPushSpanExporter, type OtelExporterConfig } from "./integrations/otel.js";
export {
  type AxonPushPinoStream,
  createAxonPushPinoStream,
  type PinoStreamConfig,
} from "./integrations/pino.js";
export {
  buildDsn as buildSentryDsn,
  type InstallSentryOptions,
  installSentry,
  type SentryLike,
  sentryProjectId,
} from "./integrations/sentry.js";
export { axonPushMiddleware } from "./integrations/vercel-ai.js";
export {
  createAxonPushWinstonTransport,
  type WinstonTransportConfig,
} from "./integrations/winston.js";
// Models + Resources
export type {
  App,
  CanonicalEventType,
  Channel,
  Environment,
  Event,
  EventBody,
  EventDetails,
  EventType,
  Organization,
  SearchEventsOutputBody,
  TraceSummary,
  UserOrg,
  WebhookDelivery,
  WebhookEndpoint,
} from "./models.js";
export {
  type IdentifyParams,
  type IdentifyReport,
  MAX_OBSERVATION_BATCH,
  type ObserveParams,
  type ObserveReport,
} from "./observe.js";
export { type RequestContext, ScopedAxonPush } from "./request-context.js";
export { ActivityResource } from "./resources/activity.js";
export { AlertsResource } from "./resources/alerts.js";
export { AnalyticsResource } from "./resources/analytics.js";
export { AppsResource } from "./resources/apps.js";
export { AuditResource } from "./resources/audit.js";
export { AuditProductResource } from "./resources/audit_product.js";
export type { OperationAvailability, OperationCapabilities } from "./resources/capabilities.js";
export { CapabilitiesResource, operationAvailability } from "./resources/capabilities.js";
export { ChannelsResource } from "./resources/channels.js";
export { DashboardsResource } from "./resources/dashboards.js";
export { EnvironmentsResource } from "./resources/environments.js";
export { ErrorsResource } from "./resources/errors.js";
export { EventsResource } from "./resources/events.js";
export { ObservationsResource } from "./resources/observations.js";
export { OrganizationsResource } from "./resources/organizations.js";
export { TelemetryResource } from "./resources/telemetry.js";
export { TemplatesResource } from "./resources/templates.js";
// TracesV2Resource is a back-compat alias for TracesResource.
export { TracesResource, TracesV2Resource } from "./resources/traces.js";
export { WebhooksResource } from "./resources/webhooks.js";
export { WorkspacesResource } from "./resources/workspaces.js";
export {
  type ActionEnvelope,
  type ActionFailureReason,
  type ActionPrivateKey,
  type ActionPublicKey,
  type ActionSignatureParams,
  type ActionVerification,
  actionDigest,
  actionHeaders,
  actionKeyId,
  actionSignatureBase,
  SAR_ACTION_MAX_LIFETIME,
  SAR_ACTION_PROFILE,
  SAR_ACTION_SKEW,
  type SignActionEnvelopeOptions,
  signActionEnvelope,
  type VerifyActionEnvelopeOptions,
  verifyActionEnvelope,
} from "./sar.js";
export { currentTrace, getOrCreateTrace, TraceContext } from "./tracing.js";
export { __version__ } from "./version.js";
