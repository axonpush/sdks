using Microsoft.Extensions.Logging;

namespace AxonPush.Logging;

/// <summary>Configuration for <see cref="AxonPushLoggerProvider"/>.</summary>
public sealed class AxonPushLoggerOptions
{
    /// <summary>Channel for log events. Falls back to the client's channel, then the server default.</summary>
    public string? ChannelId { get; set; }

    /// <summary>Agent id stamped on every log event.</summary>
    public string? AgentId { get; set; }

    /// <summary>Lowest level sent. Logging configuration filters still apply on top.</summary>
    public LogLevel MinimumLevel { get; set; } = LogLevel.Information;

    /// <summary><see cref="EventType.AppLog"/> (default) or <see cref="EventType.AgentLog"/>.</summary>
    public string EventType { get; set; } = AxonPush.EventType.AppLog;

    /// <summary>Records buffered for the background sender. The oldest are dropped when full.</summary>
    public int QueueCapacity { get; set; } = 2048;

    /// <summary>How long a record may wait for others to share its request.</summary>
    public TimeSpan FlushInterval { get; set; } = TimeSpan.FromMilliseconds(200);

    /// <summary>How long disposal waits for buffered records to be sent. What is left is dropped and counted.</summary>
    public TimeSpan ShutdownTimeout { get; set; } = TimeSpan.FromSeconds(5);

    /// <summary>Include values from <see cref="ILogger.BeginScope{TState}"/> scopes as attributes.</summary>
    public bool IncludeScopes { get; set; } = true;
}
