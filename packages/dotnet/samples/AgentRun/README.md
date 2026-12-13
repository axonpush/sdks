# AgentRun sample

A console app that records an agent run with `client.Agents`: a planner agent makes a model call, runs a tool, and hands off to a booker sub-agent whose tool call fails. `ILogger` records written during the run are sent with `AddAxonPush()` and land on the span that was active when they were logged.

```bash
export AXONPUSH_API_KEY=ak_...
dotnet run --project samples/AgentRun -- user-42
```

Set `AXONPUSH_BASE_URL` for a self-hosted API and `AXONPUSH_CHANNEL_ID` to pick a channel (otherwise the default channel is used). The run shows in the trace view with both agents, the token counts and cost, the tool calls and the failed charge as an error.
