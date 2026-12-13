using System.Diagnostics;
using System.Globalization;
using System.Text.Json;
using AxonPush.Events;

namespace AxonPush.Agents;

/// <summary>
/// Records agent runs as GenAI-convention events: the run (<c>agent.start</c> / <c>agent.end</c>),
/// its model calls and tool calls (spans), sub-agent handoffs and failures. Each run and tool call
/// is the current <see cref="Activity"/> while it executes, so logs and events inside it join its
/// span. Publishing happens in the background and never fails the agent.
/// </summary>
public sealed class AgentsResource
{
    private readonly EventsResource _events;

    internal AgentsResource(EventsResource events) => _events = events;

    /// <summary>Runs <paramref name="body"/> as the agent <paramref name="agentName"/>. A thrown
    /// exception is recorded as <c>agent.error</c> and rethrown.</summary>
    public Task<T> RunAsync<T>(string agentName, Func<AgentRun, Task<T>> body, object? input = null, string? channelId = null, CancellationToken cancellationToken = default)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(agentName);
        ArgumentNullException.ThrowIfNull(body);
        return AgentRun.ExecuteAsync(_events, null, agentName, input, channelId, body, cancellationToken);
    }

    /// <inheritdoc cref="RunAsync{T}(string, Func{AgentRun, Task{T}}, object?, string?, CancellationToken)"/>
    public Task RunAsync(string agentName, Func<AgentRun, Task> body, object? input = null, string? channelId = null, CancellationToken cancellationToken = default)
    {
        ArgumentNullException.ThrowIfNull(body);
        return RunAsync<object?>(agentName, async run => { await body(run).ConfigureAwait(false); return null; }, input, channelId, cancellationToken);
    }
}

/// <summary>One agent run. Obtain it from <see cref="AgentsResource.RunAsync{T}"/>.</summary>
public sealed class AgentRun
{
    private readonly EventsResource _events;
    private readonly AgentRun? _parent;
    private readonly string? _channelId;
    private readonly List<Task> _pending;
    private readonly Activity _activity;

    private AgentRun(EventsResource events, AgentRun? parent, string name, string? channelId, Activity activity)
    {
        _events = events;
        _parent = parent;
        _channelId = channelId ?? parent?._channelId;
        _pending = parent?._pending ?? new List<Task>();
        _activity = activity;
        AgentName = name;
    }

    public string AgentName { get; }

    /// <summary>W3C trace id of the run.</summary>
    public string TraceId => _activity.TraceId.ToHexString();

    /// <summary>Span id of the run; model and tool calls are its children.</summary>
    public string SpanId => _activity.SpanId.ToHexString();

    /// <summary>Output recorded on <c>agent.end</c>. Defaults to the body's string result.</summary>
    public object? Output { get; set; }

    internal static async Task<T> ExecuteAsync<T>(EventsResource events, AgentRun? parent, string name, object? input, string? channelId, Func<AgentRun, Task<T>> body, CancellationToken cancellationToken)
    {
        using var activity = StartActivity("invoke_agent " + name);
        var run = new AgentRun(events, parent, name, channelId, activity);
        var parentSpan = ParentSpan(activity);
        run.Publish(EventType.AgentStart, name, run.SpanId, parentSpan, new Dictionary<string, object?>
        {
            ["gen_ai.operation.name"] = "invoke_agent",
            ["gen_ai.agent.name"] = name,
            ["input"] = Content(input),
        });
        try
        {
            var result = await body(run).ConfigureAwait(false);
            run.Output ??= result as string;
            run.Publish(EventType.AgentEnd, name, run.SpanId, parentSpan, new Dictionary<string, object?>
            {
                ["gen_ai.agent.name"] = name,
                ["output"] = Content(run.Output),
                ["status"] = Status(1, null),
            });
            return result;
        }
        catch (Exception ex)
        {
            if (MarkRecorded(ex)) run.Publish(EventType.AgentError, name, run.SpanId, parentSpan, ErrorPayload(name, ex));
            run.Publish(EventType.AgentEnd, name, run.SpanId, parentSpan, ErrorPayload(name, ex));
            throw;
        }
        finally
        {
            if (parent is null) await run.DrainAsync(cancellationToken).ConfigureAwait(false);
        }
    }

    /// <summary>Records a finished model call as a <c>chat</c> span under this run.</summary>
    public void ModelCall(
        string model,
        string? provider = null,
        long? inputTokens = null,
        long? outputTokens = null,
        double? costUsd = null,
        long? cacheReadTokens = null,
        long? cacheWriteTokens = null,
        long? reasoningTokens = null,
        object? inputMessages = null,
        object? outputMessages = null,
        object? systemInstructions = null,
        IReadOnlyList<string>? finishReasons = null,
        string? responseModel = null,
        string operation = "chat",
        DateTimeOffset? startedAt = null,
        TimeSpan? duration = null,
        Exception? error = null)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(model);
        var attributes = new Dictionary<string, object?>
        {
            ["gen_ai.operation.name"] = operation,
            ["gen_ai.agent.name"] = AgentName,
            ["gen_ai.request.model"] = model,
            ["gen_ai.response.model"] = responseModel ?? model,
            ["gen_ai.provider.name"] = provider,
            ["gen_ai.system"] = provider,
            ["gen_ai.usage.input_tokens"] = inputTokens,
            ["gen_ai.usage.output_tokens"] = outputTokens,
            ["gen_ai.usage.cache_read.input_tokens"] = cacheReadTokens,
            ["gen_ai.usage.cache_creation.input_tokens"] = cacheWriteTokens,
            ["gen_ai.usage.reasoning.output_tokens"] = reasoningTokens,
            ["gen_ai.usage.cost"] = costUsd,
            ["gen_ai.response.finish_reasons"] = finishReasons,
            ["gen_ai.input.messages"] = Content(inputMessages),
            ["gen_ai.output.messages"] = Content(outputMessages),
            ["gen_ai.system_instructions"] = Content(systemInstructions),
        };
        var end = startedAt is { } s && duration is { } d ? s + d : DateTimeOffset.UtcNow;
        var start = startedAt ?? end - (duration ?? TimeSpan.Zero);
        if (error is not null) MarkRecorded(error);
        PublishSpan(operation + " " + model, ActivitySpanId.CreateRandom().ToHexString(), start, end, attributes, error);
    }

    /// <summary>Runs a tool call as an <c>execute_tool</c> span. Its result is recorded; an exception
    /// marks the span as failed and is rethrown.</summary>
    public async Task<T> ToolAsync<T>(string toolName, object? arguments, Func<Task<T>> call, string? toolCallId = null)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(toolName);
        ArgumentNullException.ThrowIfNull(call);
        var start = DateTimeOffset.UtcNow;
        using var activity = StartActivity("execute_tool " + toolName);
        var attributes = new Dictionary<string, object?>
        {
            ["gen_ai.operation.name"] = "execute_tool",
            ["gen_ai.agent.name"] = AgentName,
            ["gen_ai.tool.name"] = toolName,
            ["gen_ai.tool.call.id"] = toolCallId ?? "call_" + activity.SpanId.ToHexString(),
            ["gen_ai.tool.call.arguments"] = Content(arguments),
        };
        try
        {
            var result = await call().ConfigureAwait(false);
            attributes["gen_ai.tool.call.result"] = Content(result);
            PublishSpan(activity.DisplayName, activity.SpanId.ToHexString(), start, DateTimeOffset.UtcNow, attributes, null);
            return result;
        }
        catch (Exception ex)
        {
            MarkRecorded(ex);
            PublishSpan(activity.DisplayName, activity.SpanId.ToHexString(), start, DateTimeOffset.UtcNow, attributes, ex);
            throw;
        }
    }

    /// <inheritdoc cref="ToolAsync{T}(string, object?, Func{Task{T}}, string?)"/>
    public Task ToolAsync(string toolName, object? arguments, Func<Task> call, string? toolCallId = null)
    {
        ArgumentNullException.ThrowIfNull(call);
        return ToolAsync<object?>(toolName, arguments, async () => { await call().ConfigureAwait(false); return null; }, toolCallId);
    }

    /// <summary>Hands off to a sub-agent: records <c>agent.handoff</c> and runs it as a child run.</summary>
    public Task<T> SubAgentAsync<T>(string agentName, Func<AgentRun, Task<T>> body, object? input = null, CancellationToken cancellationToken = default)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(agentName);
        ArgumentNullException.ThrowIfNull(body);
        Publish(EventType.AgentHandoff, AgentName, ActivitySpanId.CreateRandom().ToHexString(), SpanId, new Dictionary<string, object?>
        {
            ["gen_ai.agent.name"] = AgentName,
            ["from"] = AgentName,
            ["to"] = agentName,
        });
        return ExecuteAsync(_events, this, agentName, input, null, body, cancellationToken);
    }

    /// <inheritdoc cref="SubAgentAsync{T}(string, Func{AgentRun, Task{T}}, object?, CancellationToken)"/>
    public Task SubAgentAsync(string agentName, Func<AgentRun, Task> body, object? input = null, CancellationToken cancellationToken = default)
    {
        ArgumentNullException.ThrowIfNull(body);
        return SubAgentAsync<object?>(agentName, async run => { await body(run).ConfigureAwait(false); return null; }, input, cancellationToken);
    }

    private void PublishSpan(string name, string spanId, DateTimeOffset start, DateTimeOffset end, Dictionary<string, object?> attributes, Exception? error)
    {
        var payload = new Dictionary<string, object?>
        {
            ["traceId"] = TraceId,
            ["spanId"] = spanId,
            ["parentSpanId"] = SpanId,
            ["name"] = name,
            ["kind"] = 3,
            ["startTimeUnixNano"] = Nanos(start),
            ["endTimeUnixNano"] = Nanos(end),
            ["status"] = error is null ? Status(0, null) : Status(2, error.Message),
            ["attributes"] = attributes.Where(p => p.Value is not null).ToDictionary(p => p.Key, p => p.Value),
        };
        if (error is not null)
        {
            payload["events"] = new[]
            {
                new Dictionary<string, object?>
                {
                    ["name"] = "exception",
                    ["timeUnixNano"] = Nanos(end),
                    ["attributes"] = ExceptionAttributes(error),
                },
            };
        }
        Publish(EventType.AppSpan, name, spanId, SpanId, payload, start);
    }

    private void Publish(string eventType, string identifier, string spanId, string? parentSpanId, Dictionary<string, object?> payload, DateTimeOffset? occurredAt = null)
    {
        PublishRequest prepared;
        try
        {
            prepared = _events.Prepare(new PublishRequest
            {
                Identifier = identifier,
                ChannelId = _channelId,
                AgentId = AgentName,
                EventType = eventType,
                TraceId = TraceId,
                SpanId = spanId,
                ParentSpanId = parentSpanId,
                OccurredAt = occurredAt ?? DateTimeOffset.UtcNow,
                Payload = payload.Where(p => p.Value is not null).ToDictionary(p => p.Key, p => p.Value),
                Metadata = new Dictionary<string, object?> { ["gen_ai.agent.name"] = AgentName },
            });
        }
        catch (Exception)
        {
            return;
        }
        var task = SendAsync(prepared);
        lock (_pending) _pending.Add(task);
    }

    private async Task SendAsync(PublishRequest prepared)
    {
        try { await _events.SendPreparedAsync(prepared, CancellationToken.None).ConfigureAwait(false); }
        catch (Exception) { /* Telemetry never fails the agent. */ }
    }

    private async Task DrainAsync(CancellationToken cancellationToken)
    {
        Task[] pending;
        lock (_pending) pending = _pending.ToArray();
        try { await Task.WhenAll(pending).WaitAsync(cancellationToken).ConfigureAwait(false); }
        catch (OperationCanceledException) { }
    }

    private static Activity StartActivity(string name)
    {
        var activity = new Activity(name);
        activity.SetIdFormat(ActivityIdFormat.W3C);
        activity.Start();
        return activity;
    }

    private static string? ParentSpan(Activity activity) =>
        activity.ParentSpanId == default ? null : activity.ParentSpanId.ToHexString();

    /// <summary>True the first time an exception is seen, so <c>agent.error</c> is sent once by the
    /// agent it was raised in. Every span it passes through still ends failed with it attached.</summary>
    private static bool MarkRecorded(Exception ex)
    {
        try
        {
            if (ex.Data.Contains(RecordedKey)) return false;
            ex.Data[RecordedKey] = true;
        }
        catch (Exception) { }
        return true;
    }

    private const string RecordedKey = "axonpush.recorded";

    private static Dictionary<string, object?> ErrorPayload(string agentName, Exception ex)
    {
        var payload = ExceptionAttributes(ex);
        payload["gen_ai.agent.name"] = agentName;
        payload["status"] = Status(2, ex.Message);
        return payload;
    }

    private static Dictionary<string, object?> ExceptionAttributes(Exception ex) => new()
    {
        ["exception.type"] = ex.GetType().FullName,
        ["exception.message"] = ex.Message,
        ["exception.stacktrace"] = ex.ToString(),
    };

    private static Dictionary<string, object?> Status(int code, string? message) => new() { ["code"] = code, ["message"] = message };

    private static string Nanos(DateTimeOffset at) =>
        ((at.UtcTicks - DateTime.UnixEpoch.Ticks) * 100).ToString(CultureInfo.InvariantCulture);

    private static object? Content(object? value)
    {
        if (value is null or string or bool or int or long or double or float or decimal) return value;
        try { return JsonSerializer.Serialize(value); }
        catch (Exception) { return value.ToString(); }
    }
}
