using System.Collections;
using System.Collections.Concurrent;
using System.Globalization;
using System.Threading.Channels;
using AxonPush.Events;
using Microsoft.Extensions.Logging;

namespace AxonPush.Logging;

/// <summary>
/// <see cref="ILoggerProvider"/> that publishes log records as <c>app.log</c> events. Records are
/// bound to the caller's Activity and request context when logged, then sent by a background
/// sender, so logging never waits on the network.
/// </summary>
[ProviderAlias("AxonPush")]
public sealed class AxonPushLoggerProvider : ILoggerProvider, ISupportExternalScope
{
    private static readonly AsyncLocal<bool> Sending = new();
    private readonly AxonPushClient _client;
    private readonly bool _ownsClient;
    private readonly AxonPushLoggerOptions _options;
    private readonly Channel<PublishRequest> _queue;
    private readonly ConcurrentDictionary<string, AxonPushLogger> _loggers = new(StringComparer.Ordinal);
    private readonly Task _sender;
    private long _pending;
    private int _disposed;
    private IExternalScopeProvider? _scopes;

    public AxonPushLoggerProvider(AxonPushClient client, AxonPushLoggerOptions? options = null)
        : this(client, options, ownsClient: false)
    {
    }

    internal AxonPushLoggerProvider(AxonPushClient client, AxonPushLoggerOptions? options, bool ownsClient)
    {
        ArgumentNullException.ThrowIfNull(client);
        _client = client;
        _ownsClient = ownsClient;
        _options = options ?? new AxonPushLoggerOptions();
        _queue = Channel.CreateBounded<PublishRequest>(
            new BoundedChannelOptions(Math.Max(1, _options.QueueCapacity)) { FullMode = BoundedChannelFullMode.DropOldest, SingleReader = true },
            _ => Interlocked.Decrement(ref _pending));
        _sender = Task.Run(SendLoopAsync);
    }

    public ILogger CreateLogger(string categoryName) => _loggers.GetOrAdd(categoryName, name => new AxonPushLogger(name, this));

    public void SetScopeProvider(IExternalScopeProvider scopeProvider) => _scopes = scopeProvider;

    /// <summary>Waits until every buffered record has been sent or the timeout passes.</summary>
    public async Task<bool> FlushAsync(TimeSpan timeout)
    {
        var deadline = DateTime.UtcNow + timeout;
        while (Interlocked.Read(ref _pending) > 0)
        {
            if (DateTime.UtcNow >= deadline) return false;
            await Task.Delay(10).ConfigureAwait(false);
        }
        return true;
    }

    public void Dispose()
    {
        if (Interlocked.Exchange(ref _disposed, 1) == 1) return;
        _queue.Writer.TryComplete();
        try { _sender.Wait(_options.ShutdownTimeout); }
        catch (AggregateException) { }
        if (_ownsClient) _client.Dispose();
    }

    private async Task SendLoopAsync()
    {
        Sending.Value = true;
        await foreach (var request in _queue.Reader.ReadAllAsync().ConfigureAwait(false))
        {
            try { await _client.Events.SendPreparedAsync(request, CancellationToken.None).ConfigureAwait(false); }
            catch (Exception) { /* Logging must never fail the application. */ }
            finally { Interlocked.Decrement(ref _pending); }
        }
    }

    private void Enqueue(PublishRequest request)
    {
        if (Volatile.Read(ref _disposed) == 1) return;
        Interlocked.Increment(ref _pending);
        if (!_queue.Writer.TryWrite(request)) Interlocked.Decrement(ref _pending);
    }

    private sealed class AxonPushLogger(string category, AxonPushLoggerProvider provider) : ILogger
    {
        private static readonly string[] SdkCategories = ["AxonPush.Internal.", "AxonPush.Otel.", "AxonPush.SemanticKernel.", "AxonPush.Logging."];
        private readonly bool _internal = SdkCategories.Any(prefix => category.StartsWith(prefix, StringComparison.Ordinal));

        public IDisposable? BeginScope<TState>(TState state) where TState : notnull =>
            provider._scopes?.Push(state);

        public bool IsEnabled(LogLevel logLevel) =>
            logLevel != LogLevel.None && logLevel >= provider._options.MinimumLevel && !_internal && !Sending.Value;

        public void Log<TState>(LogLevel logLevel, EventId eventId, TState state, Exception? exception, Func<TState, Exception?, string> formatter)
        {
            if (!IsEnabled(logLevel)) return;
            try
            {
                var options = provider._options;
                var attributes = new Dictionary<string, object?>(StringComparer.Ordinal) { ["logger.name"] = category };
                if (eventId.Id != 0) attributes["event.id"] = eventId.Id;
                if (!string.IsNullOrEmpty(eventId.Name)) attributes["event.name"] = eventId.Name;
                AddPairs(attributes, state, overwrite: true);
                if (options.IncludeScopes) provider._scopes?.ForEachScope((scope, attrs) => AddPairs(attrs, scope, overwrite: false), attributes);
                if (exception is not null)
                {
                    attributes["exception.type"] = exception.GetType().FullName;
                    attributes["exception.message"] = exception.Message;
                    attributes["exception.stacktrace"] = exception.ToString();
                }

                var (number, text) = Severity(logLevel);
                var now = DateTimeOffset.UtcNow;
                var payload = new Dictionary<string, object?>(StringComparer.Ordinal)
                {
                    ["severityNumber"] = number,
                    ["severityText"] = text,
                    ["body"] = formatter(state, exception),
                    ["timeUnixNano"] = ((now.UtcTicks - DateTime.UnixEpoch.Ticks) * 100).ToString(CultureInfo.InvariantCulture),
                    ["attributes"] = attributes,
                };
                provider.Enqueue(provider._client.Events.Prepare(new PublishRequest
                {
                    Identifier = category,
                    ChannelId = options.ChannelId,
                    AgentId = options.AgentId,
                    EventType = options.EventType,
                    OccurredAt = now,
                    Payload = payload,
                    Metadata = new Dictionary<string, object?> { ["framework"] = "microsoft.extensions.logging" },
                }));
            }
            catch (Exception)
            {
                // A record that cannot be bound (for example a conflicting request identity) is dropped.
            }
        }

        private static void AddPairs(Dictionary<string, object?> attributes, object? state, bool overwrite)
        {
            if (state is not IEnumerable<KeyValuePair<string, object?>> pairs) return;
            foreach (var pair in pairs)
            {
                var key = pair.Key == "{OriginalFormat}" ? "log.template" : pair.Key;
                if (overwrite) attributes[key] = Coerce(pair.Value);
                else attributes.TryAdd(key, Coerce(pair.Value));
            }
        }

        private static object? Coerce(object? value) => value switch
        {
            null => null,
            string or bool or int or long or short or byte or double or float or decimal or uint or ulong => value,
            DateTime d => d.ToUniversalTime().ToString("O", CultureInfo.InvariantCulture),
            DateTimeOffset d => d.ToString("O", CultureInfo.InvariantCulture),
            IEnumerable items => items.Cast<object?>().Select(Coerce).ToArray(),
            IFormattable f => f.ToString(null, CultureInfo.InvariantCulture),
            _ => value.ToString(),
        };

        private static (int Number, string Text) Severity(LogLevel level) => level switch
        {
            LogLevel.Trace => (1, "TRACE"),
            LogLevel.Debug => (5, "DEBUG"),
            LogLevel.Information => (9, "INFO"),
            LogLevel.Warning => (13, "WARN"),
            LogLevel.Error => (17, "ERROR"),
            _ => (21, "FATAL"),
        };
    }
}
