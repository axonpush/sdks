using System.Diagnostics;
using AxonPush.Events;

namespace AxonPush.Internal;

internal static class TraceIds
{
    internal static Activity? ActiveW3C() =>
        Activity.Current is { IdFormat: ActivityIdFormat.W3C } current && current.TraceId != default ? current : null;

    internal static string? ActiveTraceId() => ActiveW3C()?.TraceId.ToHexString();

    /// <summary>Events join the active Activity's trace; logs take its span id, other events become
    /// its children. Without an Activity they get a fresh W3C trace id.</summary>
    internal static PublishRequest Fill(PublishRequest request)
    {
        var active = ActiveW3C();
        var activeTrace = active?.TraceId.ToHexString();
        var traceId = string.IsNullOrEmpty(request.TraceId)
            ? activeTrace ?? ActivityTraceId.CreateRandom().ToHexString()
            : request.TraceId;
        if (!string.IsNullOrEmpty(request.SpanId)) return request with { TraceId = traceId };
        var inActive = active is not null && traceId == activeTrace;
        if (inActive && request.EventType is EventType.AppLog or EventType.AgentLog)
            return request with { TraceId = traceId, SpanId = active!.SpanId.ToHexString() };
        return request with
        {
            TraceId = traceId,
            SpanId = ActivitySpanId.CreateRandom().ToHexString(),
            ParentSpanId = request.ParentSpanId ?? (inActive ? active!.SpanId.ToHexString() : null),
        };
    }
}
