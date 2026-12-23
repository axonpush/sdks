using System.Diagnostics;
using System.Reflection;
using AxonPush.Events;
using AxonPush.Otel.Internal;
using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Logging.Abstractions;
using OpenTelemetry;

namespace AxonPush.Otel;

/// <summary>
/// OpenTelemetry span exporter that maps each <see cref="Activity"/> to an AxonPush
/// <c>app.span</c> event, up to 50 per request. Wrap in <c>BatchActivityExportProcessor</c> for production workloads.
/// </summary>
public sealed class AxonPushSpanExporter : BaseExporter<Activity>
{
    private readonly AxonPushClient _client;
    private readonly AxonPushSpanExporterOptions _options;
    private readonly Dictionary<string, object?> _resource;
    private readonly ILogger<AxonPushSpanExporter> _logger;
    private readonly CancellationTokenSource _stop = new();
    private long _failed;

    public AxonPushSpanExporter(
        AxonPushClient client,
        AxonPushSpanExporterOptions options,
        ILoggerFactory? loggerFactory = null)
    {
        ArgumentNullException.ThrowIfNull(client);
        ArgumentNullException.ThrowIfNull(options);

        _client = client;
        _options = options;
        _logger = (loggerFactory ?? NullLoggerFactory.Instance).CreateLogger<AxonPushSpanExporter>();
        _resource = BuildResource(options);
    }

    /// <summary>Spans lost because axonpush refused them or could not be reached.</summary>
    public long FailedCount => Interlocked.Read(ref _failed);

    public override ExportResult Export(in Batch<Activity> batch)
    {
        using var suppressed = SuppressInstrumentationScope.Begin();
        var requests = new List<PublishRequest>();
        var lost = 0;
        foreach (var activity in batch)
        {
            try
            {
                requests.Add(_client.Events.Prepare(BuildRequest(activity)));
            }
            catch (Exception ex)
            {
                lost++;
                AxonPushOtelLogs.ExportThrew(_logger, activity.DisplayName, ex);
            }
        }

        var loss = _client.Events.SendBatchAsync(requests, _stop.Token).GetAwaiter().GetResult();
        if (loss.Count > 0) AxonPushOtelLogs.ExportFailed(_logger, loss.Count, loss.Reason ?? string.Empty);
        lost += loss.Count;
        Interlocked.Add(ref _failed, lost);
        return lost == 0 ? ExportResult.Success : ExportResult.Failure;
    }

    private PublishRequest BuildRequest(Activity activity) => new()
    {
        Identifier = activity.SpanId.ToHexString(),
        Payload = SpanPayloadBuilder.Build(activity, _resource),
        ChannelId = string.IsNullOrWhiteSpace(_options.ChannelId) ? null : _options.ChannelId,
        EventType = EventType.AppSpan,
        TraceId = activity.TraceId.ToHexString(),
        SpanId = activity.SpanId.ToHexString(),
        ParentSpanId = activity.ParentSpanId == default ? null : activity.ParentSpanId.ToHexString(),
        DedupKey = "otel:" + activity.TraceId.ToHexString() + ":" + activity.SpanId.ToHexString(),
        OccurredAt = new DateTimeOffset(activity.StartTimeUtc),
        Environment = _options.Environment,
    };

    protected override bool OnForceFlush(int timeoutMilliseconds) => true;

    // The processor has already waited for its queue, so an export still running is past the deadline.
    protected override bool OnShutdown(int timeoutMilliseconds)
    {
        _stop.Cancel();
        return true;
    }

    private static Dictionary<string, object?> BuildResource(AxonPushSpanExporterOptions options)
    {
        var resource = new Dictionary<string, object?>(StringComparer.Ordinal)
        {
            ["service.name"] = options.ServiceName ?? Assembly.GetEntryAssembly()?.GetName().Name ?? "dotnet-app",
        };

        if (!string.IsNullOrWhiteSpace(options.ServiceVersion))
        {
            resource["service.version"] = options.ServiceVersion;
        }

        if (!string.IsNullOrWhiteSpace(options.Environment))
        {
            resource["deployment.environment"] = options.Environment;
        }

        return resource;
    }
}

internal static partial class AxonPushOtelLogs
{
    [LoggerMessage(EventId = 2000, Level = LogLevel.Warning,
        Message = "AxonPush could not export {Count} spans: {Reason}")]
    public static partial void ExportFailed(ILogger logger, int count, string reason);

    [LoggerMessage(EventId = 2001, Level = LogLevel.Warning,
        Message = "AxonPush span exporter threw while exporting '{SpanName}'.")]
    public static partial void ExportThrew(ILogger logger, string spanName, Exception exception);
}
