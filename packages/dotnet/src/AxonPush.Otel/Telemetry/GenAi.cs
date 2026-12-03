using System.Diagnostics;
using System.Text.Json;
using AxonPush.Otel.Internal;

namespace AxonPush.Otel.Telemetry;

/// <summary>
/// GenAI semantic-convention helpers over <see cref="Activity"/>, mirroring the
/// Python SDK's <c>genai_span</c> / <c>record_genai_response</c> / <c>record_genai_content</c>.
/// </summary>
public static class GenAi
{
    /// <summary>
    /// Start a CLIENT activity for a GenAI operation, named <c>"{operation} {requestModel}"</c>
    /// unless <paramref name="name"/> overrides it. Sets <c>gen_ai.operation.name</c>,
    /// <c>gen_ai.request.model</c> and, when provided, <c>gen_ai.system</c> /
    /// <c>gen_ai.provider.name</c> and <c>gen_ai.agent.name</c>.
    /// </summary>
    /// <returns>The started activity, or <see langword="null"/> if no listener is sampling the source.</returns>
    public static Activity? StartSpan(
        ActivitySource source,
        string operation,
        string requestModel,
        string? system = null,
        string? agentName = null,
        string? name = null)
    {
        ArgumentNullException.ThrowIfNull(source);
        ArgumentException.ThrowIfNullOrEmpty(operation);
        ArgumentException.ThrowIfNullOrEmpty(requestModel);

        var spanName = name ?? $"{operation} {requestModel}";
        var tags = new ActivityTagsCollection
        {
            ["gen_ai.operation.name"] = operation,
            ["gen_ai.request.model"] = requestModel,
        };
        if (system is not null)
        {
            tags["gen_ai.system"] = system;
            tags["gen_ai.provider.name"] = system;
        }
        if (agentName is not null)
        {
            tags["gen_ai.agent.name"] = agentName;
        }

        return source.StartActivity(spanName, ActivityKind.Client, default(ActivityContext), tags);
    }

    /// <summary>Record GenAI response and usage attributes on <paramref name="activity"/>.</summary>
    public static void RecordResponse(
        Activity? activity,
        string? responseModel = null,
        IReadOnlyList<string>? finishReasons = null,
        int? inputTokens = null,
        int? outputTokens = null,
        int? reasoningTokens = null,
        int? cacheReadTokens = null,
        int? cacheWriteTokens = null)
    {
        if (activity is null)
        {
            return;
        }
        if (responseModel is not null)
        {
            activity.SetTag("gen_ai.response.model", responseModel);
        }
        if (finishReasons is not null)
        {
            activity.SetTag("gen_ai.response.finish_reasons", finishReasons.ToArray());
        }
        if (inputTokens is not null)
        {
            activity.SetTag("gen_ai.usage.input_tokens", inputTokens);
        }
        if (outputTokens is not null)
        {
            activity.SetTag("gen_ai.usage.output_tokens", outputTokens);
        }
        if (reasoningTokens is not null)
        {
            activity.SetTag("gen_ai.usage.reasoning.output_tokens", reasoningTokens);
        }
        if (cacheReadTokens is not null)
        {
            activity.SetTag("gen_ai.usage.cache_read.input_tokens", cacheReadTokens);
        }
        if (cacheWriteTokens is not null)
        {
            activity.SetTag("gen_ai.usage.cache_creation.input_tokens", cacheWriteTokens);
        }
    }

    /// <summary>
    /// Record GenAI content on <paramref name="activity"/> as the semantic-convention attributes
    /// <c>gen_ai.input.messages</c>, <c>gen_ai.output.messages</c>, <c>gen_ai.system_instructions</c>,
    /// <c>gen_ai.tool.definitions</c>, <c>gen_ai.tool.call.arguments</c> and <c>gen_ai.tool.call.result</c>.
    /// Content is recorded in full; only credentials are masked. Strings are recorded as given and
    /// structured values are JSON-serialised. Extra keys to mask come from <paramref name="handle"/>
    /// when given, else from <paramref name="redactKeys"/>.
    /// </summary>
    public static void RecordContent(
        Activity? activity,
        object? inputMessages = null,
        object? outputMessages = null,
        object? systemInstructions = null,
        object? toolDefinitions = null,
        object? toolCallArguments = null,
        object? toolCallResult = null,
        TelemetryHandle? handle = null,
        IReadOnlyList<string>? redactKeys = null)
    {
        if (activity is null)
        {
            return;
        }

        var keys = handle?.RedactKeys ?? redactKeys ?? Array.Empty<string>();
        SetContent(activity, "gen_ai.input.messages", inputMessages, keys);
        SetContent(activity, "gen_ai.output.messages", outputMessages, keys);
        SetContent(activity, "gen_ai.system_instructions", systemInstructions, keys);
        SetContent(activity, "gen_ai.tool.definitions", toolDefinitions, keys);
        SetContent(activity, "gen_ai.tool.call.arguments", toolCallArguments, keys);
        SetContent(activity, "gen_ai.tool.call.result", toolCallResult, keys);
    }

    private static void SetContent(Activity activity, string key, object? value, IReadOnlyList<string> redactKeys)
    {
        if (value is null)
        {
            return;
        }
        var masked = TelemetryRedactor.Redact(value, redactKeys);
        activity.SetTag(key, masked as string ?? JsonSerializer.Serialize(masked));
    }
}
