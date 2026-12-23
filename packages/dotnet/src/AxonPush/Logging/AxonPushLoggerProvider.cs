using System.Collections;
using System.Collections.Concurrent;
using System.Globalization;
using System.Threading.Channels;
using AxonPush.Events;
using AxonPush.Internal;
using Microsoft.Extensions.Logging;

namespace AxonPush.Logging;

/// <summary>
/// <see cref="ILoggerProvider"/> that publishes log records as <c>app.log</c> events. Records are
/// bound to the caller's Activity and request context when logged, then sent in batches by a
/// background sender, so logging never waits on the network. Lost records are counted.
/// </summary>
[ProviderAlias("AxonPush")]
public sealed class AxonPushLoggerProvider : ILoggerProvider, ISupportExternalScope
{
    private const int ReportIntervalMs = 10_000;
    private const int PollMs = 10;
    private static readonly TimeSpan CancelGrace = TimeSpan.FromMilliseconds(250);
    private static readonly AsyncLocal<bool> Sending = new();
    private readonly AxonPushClient _client;
    private readonly bool _ownsClient;
    private readonly AxonPushLoggerOptions _options;
    private readonly Channel<PublishRequest> _queue;
    private readonly ConcurrentDictionary<string, AxonPushLogger> _loggers = new(StringComparer.Ordinal);
    private readonly Task _sender;
    private readonly CancellationTokenSource _stop = new();
    private long _pending;
    private long _dropped;
    private long _failed;
    private long _reportedAt = Environment.TickCount64 - ReportIntervalMs;
    private long _reported;
    private int _flushing;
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
            _ =>
            {
                Interlocked.Decrement(ref _pending);
                Interlocked.Increment(ref _dropped);
            });
        _sender = Task.Run(SendLoopAsync);
    }

    public ILogger CreateLogger(string categoryName) => _loggers.GetOrAdd(categoryName, name => new AxonPushLogger(name, this));

    public void SetScopeProvider(IExternalScopeProvider scopeProvider) => _scopes = scopeProvider;

    /// <summary>Records never sent: the queue was full, or the provider was disposed first.</summary>
    public long DroppedCount => Interlocked.Read(ref _dropped);

    /// <summary>Records lost because axonpush refused them or could not be reached.</summary>
    public long FailedCount => Interlocked.Read(ref _failed);

    /// <summary>Waits until every buffered record has been sent or the timeout passes.</summary>
    /// <returns>False when records were still pending at the deadline.</returns>
    public async Task<bool> FlushAsync(TimeSpan timeout)
    {
        var deadline = Environment.TickCount64 + (long)timeout.TotalMilliseconds;
        Interlocked.Increment(ref _flushing);
        try
        {
            while (Interlocked.Read(ref _pending) > 0)
            {
                if (Environment.TickCount64 >= deadline) return false;
                await Task.Delay(PollMs).ConfigureAwait(false);
            }
            return true;
        }
        finally { Interlocked.Decrement(ref _flushing); }
    }

    public void Dispose()
    {
        if (Interlocked.Exchange(ref _disposed, 1) == 1) return;
        _queue.Writer.TryComplete();
        if (!SenderFinished(_options.ShutdownTimeout))
        {
            _stop.Cancel();
            Interlocked.Add(ref _dropped, Interlocked.Read(ref _pending));
            SenderFinished(CancelGrace);
        }
        if (DroppedCount > 0 || FailedCount > 0) WriteLossReport("the logger provider was disposed");
        if (_ownsClient) _client.Dispose();
    }

    private bool SenderFinished(TimeSpan timeout)
    {
        try { return _sender.Wait(timeout); }
        catch (AggregateException) { return false; }
    }

    private async Task SendLoopAsync()
    {
        Sending.Value = true;
        var batch = new List<PublishRequest>(AxonPushTransport.MaxBatchEvents);
        while (await _queue.Reader.WaitToReadAsync().ConfigureAwait(false))
        {
            await FillAsync(batch).ConfigureAwait(false);
            var loss = await _client.Events.SendBatchAsync(batch, _stop.Token).ConfigureAwait(false);
            Interlocked.Add(ref _pending, -batch.Count);
            if (!_stop.IsCancellationRequested && loss.Count > 0) Interlocked.Add(ref _failed, loss.Count);
            if (!_stop.IsCancellationRequested) ReportLosses(loss.Reason);
            batch.Clear();
        }
    }

    private async Task FillAsync(List<PublishRequest> batch)
    {
        var deadline = Environment.TickCount64 + (long)_options.FlushInterval.TotalMilliseconds;
        while (batch.Count < AxonPushTransport.MaxBatchEvents)
        {
            if (_queue.Reader.TryRead(out var request))
            {
                batch.Add(request);
                continue;
            }
            var wait = deadline - Environment.TickCount64;
            if (wait <= 0 || Volatile.Read(ref _flushing) > 0 || Volatile.Read(ref _disposed) == 1) return;
            await Task.Delay((int)Math.Min(wait, PollMs)).ConfigureAwait(false);
        }
    }

    private void ReportLosses(string? reason)
    {
        var losses = FailedCount + DroppedCount;
        if (losses == _reported || Environment.TickCount64 - _reportedAt < ReportIntervalMs) return;
        _reported = losses;
        _reportedAt = Environment.TickCount64;
        WriteLossReport(reason ?? "the queue is full");
    }

    private void WriteLossReport(string reason)
    {
        try { _client.Events.ReportLosses(FailedCount, DroppedCount, reason); }
        catch (Exception)
        {
            // The application's ILogger throws when one of its providers does. That must not end the sender.
        }
    }

    private void Enqueue(PublishRequest request)
    {
        Interlocked.Increment(ref _pending);
        if (Volatile.Read(ref _disposed) == 0 && _queue.Writer.TryWrite(request)) return;
        Interlocked.Decrement(ref _pending);
        Interlocked.Increment(ref _dropped);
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
                // For example a conflicting request identity. Logging must never fail the application.
                Interlocked.Increment(ref provider._failed);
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
