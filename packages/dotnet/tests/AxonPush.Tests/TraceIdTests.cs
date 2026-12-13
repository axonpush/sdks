using System.Diagnostics;
using System.Text.Json;
using System.Text.RegularExpressions;
using AxonPush.Events;
using Xunit;

namespace AxonPush.Tests;

public sealed partial class TraceIdTests : IDisposable
{
    private readonly ActivitySource _source = new("axonpush.tests.traceids");
    private readonly ActivityListener _listener;
    private readonly TransportTests.BodyCapturingHandler _handler = new();
    private readonly HttpClient _http;
    private readonly AxonPushClient _client;

    public TraceIdTests()
    {
        _listener = new ActivityListener
        {
            ShouldListenTo = s => s.Name == _source.Name,
            Sample = (ref ActivityCreationOptions<ActivityContext> _) => ActivitySamplingResult.AllDataAndRecorded,
        };
        ActivitySource.AddActivityListener(_listener);
        _http = new HttpClient(_handler) { BaseAddress = new Uri("https://example.test/") };
        _client = new AxonPushClient(new AxonPushOptions { ApiKey = "ak_test" }, _http);
    }

    [GeneratedRegex("^[0-9a-f]{32}$")]
    private static partial Regex TraceHex();

    [GeneratedRegex("^[0-9a-f]{16}$")]
    private static partial Regex SpanHex();

    private async Task<JsonElement> Publish(string eventType, string? traceId = null)
    {
        await _client.Events.PublishAsync(new PublishRequest { Identifier = "e", EventType = eventType, TraceId = traceId, Payload = new Dictionary<string, object?>() });
        return _handler.Bodies[^1];
    }

    [Fact]
    public async Task WithoutActivity_MintsW3CIds()
    {
        Assert.Null(Activity.Current);
        var body = await Publish(EventType.AppLog);
        Assert.Matches(TraceHex(), body.GetProperty("traceId").GetString());
        Assert.Matches(SpanHex(), body.GetProperty("spanId").GetString());
        Assert.False(body.TryGetProperty("parentSpanId", out _));
    }

    [Fact]
    public async Task LogInsideActivity_TakesItsTraceAndSpan()
    {
        using var activity = _source.StartActivity("work")!;
        var body = await Publish(EventType.AppLog);
        Assert.Equal(activity.TraceId.ToHexString(), body.GetProperty("traceId").GetString());
        Assert.Equal(activity.SpanId.ToHexString(), body.GetProperty("spanId").GetString());
    }

    [Fact]
    public async Task EventInsideActivity_IsAChildSpanOfIt()
    {
        using var activity = _source.StartActivity("work")!;
        var body = await Publish(EventType.AgentToolCallStart);
        Assert.Equal(activity.TraceId.ToHexString(), body.GetProperty("traceId").GetString());
        Assert.Equal(activity.SpanId.ToHexString(), body.GetProperty("parentSpanId").GetString());
        Assert.NotEqual(activity.SpanId.ToHexString(), body.GetProperty("spanId").GetString());
    }

    [Fact]
    public async Task ExplicitTrace_IsKeptAndNotParentedToAnotherTrace()
    {
        using var activity = _source.StartActivity("work")!;
        var explicitTrace = ActivityTraceId.CreateRandom().ToHexString();
        var body = await Publish(EventType.AppLog, explicitTrace);
        Assert.Equal(explicitTrace, body.GetProperty("traceId").GetString());
        Assert.NotEqual(activity.SpanId.ToHexString(), body.GetProperty("spanId").GetString());
        Assert.False(body.TryGetProperty("parentSpanId", out _));
    }

    [Fact]
    public async Task HierarchicalActivity_IsIgnored()
    {
        var previous = Activity.DefaultIdFormat;
        try
        {
            var activity = new Activity("legacy");
            activity.SetIdFormat(ActivityIdFormat.Hierarchical);
            activity.Start();
            try
            {
                var body = await Publish(EventType.AppLog);
                var trace = body.GetProperty("traceId").GetString();
                Assert.Matches(TraceHex(), trace);
                Assert.NotEqual(new string('0', 32), trace);
            }
            finally { activity.Stop(); }
        }
        finally { Activity.DefaultIdFormat = previous; }
    }

    public void Dispose()
    {
        _client.Dispose();
        _http.Dispose();
        _listener.Dispose();
        _source.Dispose();
    }
}
