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
        public List<JsonElement> Bodies { get; } = new();

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            if (OnSend is not null) await OnSend();
            var body = JsonDocument.Parse(await request.Content!.ReadAsStringAsync(cancellationToken)).RootElement.Clone();
            lock (Bodies) Bodies.Add(body);
            return new HttpResponseMessage(HttpStatusCode.OK);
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

    private static AxonPushClient Client(Capture capture) =>
        new(new AxonPushOptions { ApiKey = "ak_test", MaxRetries = 0 }, new HttpClient(capture) { BaseAddress = new Uri("https://example.test/") });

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

    public void Dispose()
    {
        _listener.Dispose();
        _source.Dispose();
    }
}
