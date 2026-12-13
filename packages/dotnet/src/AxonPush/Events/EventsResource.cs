using AxonPush.Internal;

namespace AxonPush.Events;

/// <summary>
/// Resource surface for publishing AxonPush events.
/// </summary>
public sealed class EventsResource
{
    private readonly AxonPushTransport _transport;

    internal EventsResource(AxonPushTransport transport)
    {
        _transport = transport;
    }

    /// <summary>
    /// Publishes a single event to AxonPush. Honours the client's fail-open setting.
    /// </summary>
    public Task<PublishResult> PublishAsync(PublishRequest request, CancellationToken cancellationToken = default)
    {
        ArgumentNullException.ThrowIfNull(request);
        return _transport.PostEventAsync(Prepare(request), cancellationToken);
    }

    /// <summary>Binds the caller's ambient context (request scope, evidence task, active Activity).
    /// Call on the caller's flow before handing the request to a background sender.</summary>
    internal PublishRequest Prepare(PublishRequest request) =>
        TraceIds.Fill(RequestContextScope.Attach(_transport, Evidence.EvidenceContext.Attach(request)));

    internal Task<PublishResult> SendPreparedAsync(PublishRequest prepared, CancellationToken cancellationToken) =>
        _transport.PostEventAsync(prepared, cancellationToken);
}
