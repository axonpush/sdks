using System.Diagnostics;
using System.Net;
using System.Text.Json;
using AxonPush.Logging;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using Xunit;

namespace AxonPush.Tests;

public sealed class LoggerProviderTests : IDisposable
{
    private readonly ActivitySource _source = new("axonpush.tests.logging");
    private readonly ActivityListener _listener;

    public LoggerProviderTests()
    {
        _listener = new ActivityListener
        {
            ShouldListenTo = s => s.Name == _source.Name,
            Sample = (ref ActivityCreationOptions<ActivityContext> _) => ActivitySamplingResult.AllDataAndRecorded,
        };
        ActivitySource.AddActivityListener(_listener);
    }

    private sealed class Capture : HttpMessageHandler
    {
        public Func<Task>? OnSend { get; set; }
        public Func<JsonElement[], CancellationToken, Task<HttpResponseMessage>>? Reply { get; set; }
        public List<JsonElement> Bodies { get; } = new();
        public List<int> BatchSizes { get; } = new();
        public List<string?> Environments { get; } = new();

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            if (OnSend is not null) await OnSend();
            Assert.Equal("/events/batch", request.RequestUri!.AbsolutePath);
            var events = JsonDocument.Parse(await request.Content!.ReadAsStringAsync(cancellationToken)).RootElement.GetProperty("events").Clone().EnumerateArray().ToArray();
            lock (Bodies)
            {
                Bodies.AddRange(events);
                BatchSizes.Add(events.Length);
                Environments.Add(request.Headers.TryGetValues("X-Axonpush-Environment", out var values) ? values.Single() : null);
            }
            return Reply is null ? new HttpResponseMessage(HttpStatusCode.OK) : await Reply(events, cancellationToken);
        }
    }

    private sealed class Host : IDisposable
    {
        private readonly ServiceProvider _services;

        public Host(Action<ILoggingBuilder> configure)
        {
            var services = new ServiceCollection();
            services.AddLogging(configure);
            _services = services.BuildServiceProvider();
            Factory = _services.GetRequiredService<ILoggerFactory>();
            Provider = _services.GetServices<ILoggerProvider>().OfType<AxonPushLoggerProvider>().Single();
        }

        public ILoggerFactory Factory { get; }
        public AxonPushLoggerProvider Provider { get; }
        public void Dispose() => _services.Dispose();
    }

    private static AxonPushClient Client(Capture capture, int maxRetries = 0) =>
        new(new AxonPushOptions { ApiKey = "ak_test", MaxRetries = maxRetries }, new HttpClient(capture) { BaseAddress = new Uri("https://example.test/") });

    [Fact]
    public async Task ErrorLog_CarriesActivityIdsLevelStateScopesAndException()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var host = new Host(b => b.AddAxonPush(client, o => o.AgentId = "billing"));
        var logger = host.Factory.CreateLogger("Billing.Charges");
        string trace, span;
        using (var activity = _source.StartActivity("charge")!)
        using (logger.BeginScope(new Dictionary<string, object?> { ["order.id"] = "o-1" }))
        {
            trace = activity.TraceId.ToHexString();
            span = activity.SpanId.ToHexString();
            logger.LogError(new InvalidOperationException("card declined"), "Charge {ChargeId} failed after {Attempts} tries", "ch_9", 3);
        }
        Assert.True(await host.Provider.FlushAsync(TimeSpan.FromSeconds(5)));

        var body = Assert.Single(capture.Bodies);
        Assert.Equal("app.log", body.GetProperty("eventType").GetString());
        Assert.Equal("Billing.Charges", body.GetProperty("identifier").GetString());
        Assert.Equal("billing", body.GetProperty("agentId").GetString());
        Assert.Equal(trace, body.GetProperty("traceId").GetString());
        Assert.Equal(span, body.GetProperty("spanId").GetString());
        var payload = body.GetProperty("payload");
        Assert.Equal(17, payload.GetProperty("severityNumber").GetInt32());
        Assert.Equal("ERROR", payload.GetProperty("severityText").GetString());
        Assert.Equal("Charge ch_9 failed after 3 tries", payload.GetProperty("body").GetString());
        var attributes = payload.GetProperty("attributes");
        Assert.Equal("ch_9", attributes.GetProperty("ChargeId").GetString());
        Assert.Equal(3, attributes.GetProperty("Attempts").GetInt32());
        Assert.Equal("Charge {ChargeId} failed after {Attempts} tries", attributes.GetProperty("log.template").GetString());
        Assert.Equal("o-1", attributes.GetProperty("order.id").GetString());
        Assert.Equal("System.InvalidOperationException", attributes.GetProperty("exception.type").GetString());
        Assert.Equal("card declined", attributes.GetProperty("exception.message").GetString());
    }

    [Fact]
    public async Task LevelsBelowMinimumAndSdkCategoriesAreSkipped()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var host = new Host(b => b.SetMinimumLevel(LogLevel.Trace).AddAxonPush(client, o => o.MinimumLevel = LogLevel.Warning));
        var factory = host.Factory;
        factory.CreateLogger("App").LogInformation("quiet");
        factory.CreateLogger("AxonPush.Internal.AxonPushTransport").LogWarning("transport noise");
        factory.CreateLogger("App").LogWarning("loud");
        Assert.True(await host.Provider.FlushAsync(TimeSpan.FromSeconds(5)));

        var body = Assert.Single(capture.Bodies);
        Assert.Equal("WARN", body.GetProperty("payload").GetProperty("severityText").GetString());
    }

    [Fact]
    public async Task LogsWrittenWhileSending_DoNotLoop()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var host = new Host(b => b.AddAxonPush(client));
        var factory = host.Factory;
        var http = factory.CreateLogger("System.Net.Http.HttpClient");
        capture.OnSend = () => { http.LogInformation("sending request"); return Task.CompletedTask; };
        factory.CreateLogger("App").LogInformation("one");
        Assert.True(await host.Provider.FlushAsync(TimeSpan.FromSeconds(5)));
        await Task.Delay(100);
        Assert.Single(capture.Bodies);
    }

    [Fact]
    public async Task AddAxonPush_UsesTheRegisteredClient()
    {
        var capture = new Capture();
        var services = new ServiceCollection();
        services.AddSingleton(Client(capture));
        services.AddLogging(b => b.AddAxonPush());
        await using (var provider = services.BuildServiceProvider())
        {
            provider.GetRequiredService<ILogger<LoggerProviderTests>>().LogInformation("from DI");
            Assert.True(await provider.GetServices<ILoggerProvider>().OfType<AxonPushLoggerProvider>().Single().FlushAsync(TimeSpan.FromSeconds(5)));
        }
        Assert.Equal("from DI", Assert.Single(capture.Bodies).GetProperty("payload").GetProperty("body").GetString());
    }

    private static HttpResponseMessage Json(HttpStatusCode status, object body) =>
        new(status) { Content = new StringContent(JsonSerializer.Serialize(body)) };

    private static string Body(JsonElement e) => e.GetProperty("payload").GetProperty("body").GetString()!;

    [Fact]
    public async Task ABurstSharesRequestsInOrderWithUniqueDedupKeys()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var provider = new AxonPushLoggerProvider(client);
        var logger = provider.CreateLogger("App");
        for (var i = 0; i < 120; i++) logger.LogInformation("record {Index}", i);
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));

        Assert.True(capture.BatchSizes.Count <= 4, string.Join(",", capture.BatchSizes));
        Assert.All(capture.BatchSizes, size => Assert.InRange(size, 1, 50));
        Assert.Equal(Enumerable.Range(0, 120).Select(i => $"record {i}"), capture.Bodies.Select(Body));
        Assert.Equal(120, capture.Bodies.Select(b => b.GetProperty("dedupKey").GetString()).Distinct().Count());
        Assert.Equal((0, 0), (provider.DroppedCount, provider.FailedCount));
    }

    [Fact]
    public async Task ALoneRecordIsSentAfterTheFlushInterval()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var provider = new AxonPushLoggerProvider(client, new AxonPushLoggerOptions { FlushInterval = TimeSpan.FromMilliseconds(20) });
        provider.CreateLogger("App").LogInformation("alone");
        for (var i = 0; i < 300 && capture.BatchSizes.Count == 0; i++) await Task.Delay(10);
        Assert.Equal([1], capture.BatchSizes);
    }

    [Fact]
    public async Task OneBadRecordDoesNotLoseTheOthersInItsBatch()
    {
        var accepted = new List<string>();
        var capture = new Capture
        {
            Reply = (events, _) =>
            {
                if (events.Any(e => Body(e) == "bad")) return Task.FromResult(Json(HttpStatusCode.UnprocessableEntity, new { detail = "validation failed" }));
                accepted.AddRange(events.Select(Body));
                return Task.FromResult(Json(HttpStatusCode.OK, new { results = events.Select((_, index) => new { index, status = "accepted" }) }));
            },
        };
        using var client = Client(capture);
        using var provider = new AxonPushLoggerProvider(client);
        var logger = provider.CreateLogger("App");
        foreach (var text in new[] { "a", "b", "bad", "c", "d" }) logger.LogInformation("{Text}", text);
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));

        Assert.Equal(["a", "b", "c", "d"], accepted);
        Assert.Equal(1, provider.FailedCount);
    }

    [Fact]
    public async Task OnlyRetryableRecordsAreSentAgain()
    {
        var sent = new List<string[]>();
        var capture = new Capture
        {
            Reply = (events, _) =>
            {
                sent.Add(events.Select(Body).ToArray());
                return Task.FromResult(Json(HttpStatusCode.OK, new
                {
                    results = events.Select((e, index) => new { index, status = sent.Count > 1 || Body(e) == "ok" ? "accepted" : Body(e) == "again" ? "retryable" : "rejected" }),
                }));
            },
        };
        using var client = Client(capture, maxRetries: 1);
        using var provider = new AxonPushLoggerProvider(client, new AxonPushLoggerOptions { FlushInterval = TimeSpan.FromSeconds(1) });
        var logger = provider.CreateLogger("App");
        foreach (var text in new[] { "ok", "again", "no" }) logger.LogInformation("{Text}", text);
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));

        Assert.Equal([["ok", "again", "no"], ["again"]], sent);
        Assert.Equal(1, provider.FailedCount);
    }

    [Fact]
    public async Task AnOutageIsCountedEvenThoughTheClientFailsOpen()
    {
        var capture = new Capture { Reply = (_, _) => throw new HttpRequestException("connection refused") };
        using var client = Client(capture);
        using var provider = new AxonPushLoggerProvider(client);
        var logger = provider.CreateLogger("App");
        for (var i = 0; i < 3; i++) logger.LogInformation("lost");
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));
        Assert.Equal((0, 3), (provider.DroppedCount, provider.FailedCount));
    }

    private sealed class ThrowingLoggerFactory : ILoggerFactory, ILogger
    {
        private int _calls;
        public int Calls => Volatile.Read(ref _calls);
        public ILogger CreateLogger(string categoryName) => this;
        public void AddProvider(ILoggerProvider provider) { }
        public IDisposable? BeginScope<TState>(TState state) where TState : notnull => null;
        public bool IsEnabled(LogLevel logLevel) => true;
        public void Log<TState>(LogLevel logLevel, EventId eventId, TState state, Exception? exception, Func<TState, Exception?, string> formatter)
        {
            Interlocked.Increment(ref _calls);
            throw new AggregateException("a registered provider threw");
        }
        public void Dispose() { }
    }

    [Fact]
    public async Task AnApplicationLoggerThatThrowsDoesNotStopTheSenderOrDisposal()
    {
        var down = true;
        var capture = new Capture
        {
            Reply = (_, _) => down ? throw new HttpRequestException("connection refused") : Task.FromResult(new HttpResponseMessage(HttpStatusCode.OK)),
        };
        using var throwing = new ThrowingLoggerFactory();
        using var client = new AxonPushClient(new AxonPushOptions { ApiKey = "ak_test", MaxRetries = 0 },
            new HttpClient(capture) { BaseAddress = new Uri("https://example.test/") }, throwing);
        var provider = new AxonPushLoggerProvider(client);
        var logger = provider.CreateLogger("App");
        logger.LogInformation("lost");
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));
        for (var i = 0; i < 500 && throwing.Calls == 0; i++) await Task.Delay(10);
        Assert.Equal(1, throwing.Calls);

        down = false;
        logger.LogInformation("sent");
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));
        Assert.Equal("sent", Body(capture.Bodies[^1]));
        Assert.Equal((0, 1), (provider.DroppedCount, provider.FailedCount));

        provider.Dispose();
        Assert.Equal(2, throwing.Calls);
    }

    [Fact]
    public void DisposalIsBoundedAndCountsWhatItAbandons()
    {
        var capture = new Capture
        {
            Reply = async (_, token) =>
            {
                await Task.Delay(Timeout.Infinite, token);
                throw new InvalidOperationException();
            },
        };
        using var client = Client(capture);
        var provider = new AxonPushLoggerProvider(client, new AxonPushLoggerOptions { ShutdownTimeout = TimeSpan.FromMilliseconds(100) });
        var logger = provider.CreateLogger("App");
        for (var i = 0; i < 70; i++) logger.LogInformation("stuck");
        var clock = Stopwatch.StartNew();
        provider.Dispose();

        Assert.True(clock.Elapsed < TimeSpan.FromSeconds(3), clock.Elapsed.ToString());
        Assert.Equal((70, 0), (provider.DroppedCount, provider.FailedCount));
        logger.LogInformation("late");
        Assert.Equal(71, provider.DroppedCount);
    }

    [Fact]
    public async Task AFullQueueDropsTheOldestAndCountsThem()
    {
        var release = new TaskCompletionSource();
        var capture = new Capture { OnSend = () => release.Task };
        using var client = Client(capture);
        using var provider = new AxonPushLoggerProvider(client, new AxonPushLoggerOptions { QueueCapacity = 2, FlushInterval = TimeSpan.Zero });
        var logger = provider.CreateLogger("App");
        for (var i = 0; i < 200; i++) logger.LogInformation("record {Index}", i);
        release.SetResult();
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));

        Assert.True(provider.DroppedCount > 0);
        Assert.Equal(200, provider.DroppedCount + capture.Bodies.Count);
        Assert.Equal("record 199", Body(capture.Bodies[^1]));
    }

    [Fact]
    public async Task RecordsFromDifferentEnvironmentsDoNotShareARequest()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var provider = new AxonPushLoggerProvider(client, new AxonPushLoggerOptions { FlushInterval = TimeSpan.FromSeconds(1) });
        var logger = provider.CreateLogger("App");
        using (client.BeginContext(new RequestContext { WorkspaceId = "w", Environment = "production" })) logger.LogInformation("one");
        using (client.BeginContext(new RequestContext { WorkspaceId = "w", Environment = "staging" })) logger.LogInformation("two");
        Assert.True(await provider.FlushAsync(TimeSpan.FromSeconds(5)));
        Assert.Equal(["production", "staging"], capture.Environments);
    }

    public void Dispose()
    {
        _listener.Dispose();
        _source.Dispose();
    }
}
