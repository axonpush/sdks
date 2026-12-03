# Add framework evidence

Framework integrations observe existing calls and supply spans, model usage and errors. They do not replace business observations for registration, committed domain transitions, concurrent operations or workflow waits.

```bash
pip install 'axonpush[langchain]'
```

```python
from axonpush import AxonPush
from axonpush.integrations.langchain import AxonPushCallbackHandler

client = AxonPush()
handler = AxonPushCallbackHandler(client, channel_id="channel-id", mode="background")
# Attach handler to the callback configuration of your existing chain.
# Preserve the chain's provider, authentication, inputs and return values.
```

The [SDK README](../../README.md#integrations) lists supported frameworks and publishing modes. Install only the integration used by the application. Use one tracing plane per existing call to avoid duplicate operations. Close the handler and client during application shutdown according to their existing lifecycle.

Integrations send model input and output messages, system instructions, tool definitions, tool call arguments and results, and token usage in full, under the OpenTelemetry GenAI names (`gen_ai.input.messages`, `gen_ai.output.messages`, `gen_ai.system_instructions`, `gen_ai.tool.definitions`, `gen_ai.tool.call.arguments`, `gen_ai.tool.call.result`, `gen_ai.usage.*`). Nothing is dropped or truncated. Only credentials are masked before sending: secret-named keys such as `authorization` or `api_key`, Bearer tokens, JWTs, `ak_` keys, private keys and the values of secret query parameters in URLs. Name further keys to mask with `redact_keys` (or `AXONPUSH_REDACT_KEYS`). Prefer isolated nonblocking export; a queue overflow or exporter failure needs a visible health signal.

For cross-service evidence, preserve trusted trace/span identifiers from the application's existing tracing context and include those same identifiers in business observations. A span never proves registration, client vendor identity or a hiring decision by itself.

See [tracing](04-distributed-tracing.md) and the [shared operations contract](../../../../AGENT_OPERATIONS.md).
