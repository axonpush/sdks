using System.Diagnostics;
using System.Net;
using System.Text.Json;
using AxonPush.Events;
using Xunit;

namespace AxonPush.Tests;

public sealed class AgentRunTests
{
    private sealed class Capture : HttpMessageHandler
    {
        public bool Fail { get; init; }
        private readonly List<JsonElement> _bodies = new();

        public List<JsonElement> Bodies
        {
            get { lock (_bodies) return _bodies.ToList(); }
        }

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            var body = JsonDocument.Parse(await request.Content!.ReadAsStringAsync(cancellationToken)).RootElement.Clone();
            lock (_bodies) _bodies.Add(body);
            return new HttpResponseMessage(Fail ? HttpStatusCode.InternalServerError : HttpStatusCode.OK);
        }
    }

    private static AxonPushClient Client(Capture capture, bool failOpen = true) =>
        new(new AxonPushOptions { ApiKey = "ak_test", MaxRetries = 0, FailOpen = failOpen }, new HttpClient(capture) { BaseAddress = new Uri("https://example.test/") });

    private static JsonElement One(List<JsonElement> bodies, string type, string agent, Func<JsonElement, bool>? where = null) =>
        Assert.Single(bodies, b => b.GetProperty("eventType").GetString() == type && b.GetProperty("agentId").GetString() == agent && (where is null || where(b)));

    private static JsonElement Attr(JsonElement body, string key) => body.GetProperty("payload").GetProperty("attributes").GetProperty(key);

    [Fact]
    public async Task Run_RecordsModelToolSubAgentAndLinksEverySpan()
    {
        var capture = new Capture();
        using var client = Client(capture);
        string? innerTrace = null, innerSpan = null;

        var answer = await client.Agents.RunAsync("planner", async run =>
        {
            run.ModelCall("gpt-4o-mini", provider: "openai", inputTokens: 120, outputTokens: 45, costUsd: 0.0123, duration: TimeSpan.FromMilliseconds(800));
            var flights = await run.ToolAsync("search_flights", new { from = "CCU" }, () =>
            {
                innerTrace = Activity.Current!.TraceId.ToHexString();
                innerSpan = Activity.Current.SpanId.ToHexString();
                return Task.FromResult("3 flights");
            });
            await run.SubAgentAsync("booker", async booker =>
            {
                Assert.Equal(run.TraceId, booker.TraceId);
                await client.Events.PublishAsync(new PublishRequest { Identifier = "note", EventType = EventType.AppLog, Payload = new Dictionary<string, object?>() });
            });
            return "booked " + flights;
        }, input: "Plan a trip");

        Assert.Equal("booked 3 flights", answer);
        var bodies = capture.Bodies;
        Assert.Equal(8, bodies.Count);
        var start = One(bodies, "agent.start", "planner");
        var trace = start.GetProperty("traceId").GetString();
        Assert.All(bodies, b => Assert.Equal(trace, b.GetProperty("traceId").GetString()));
        var root = start.GetProperty("spanId").GetString();
        Assert.False(start.TryGetProperty("parentSpanId", out _));
        Assert.Equal("Plan a trip", start.GetProperty("payload").GetProperty("input").GetString());

        var model = One(bodies, "app.span", "planner", b => Attr(b, "gen_ai.operation.name").GetString() == "chat");
        Assert.Equal(root, model.GetProperty("parentSpanId").GetString());
        Assert.Equal(120, Attr(model, "gen_ai.usage.input_tokens").GetInt64());
        Assert.Equal(45, Attr(model, "gen_ai.usage.output_tokens").GetInt64());
        Assert.Equal(0.0123, Attr(model, "gen_ai.usage.cost").GetDouble());
        Assert.Equal("planner", Attr(model, "gen_ai.agent.name").GetString());

        var tool = One(bodies, "app.span", "planner", b => Attr(b, "gen_ai.operation.name").GetString() == "execute_tool");
        Assert.Equal(trace, innerTrace);
        Assert.Equal(innerSpan, tool.GetProperty("spanId").GetString());
        Assert.Equal(root, tool.GetProperty("parentSpanId").GetString());
        Assert.Equal("search_flights", Attr(tool, "gen_ai.tool.name").GetString());
        Assert.Equal("{\"from\":\"CCU\"}", Attr(tool, "gen_ai.tool.call.arguments").GetString());
        Assert.Equal("3 flights", Attr(tool, "gen_ai.tool.call.result").GetString());

        Assert.Equal("booker", One(bodies, "agent.handoff", "planner").GetProperty("payload").GetProperty("to").GetString());
        var booker = One(bodies, "agent.start", "booker");
        Assert.Equal(root, booker.GetProperty("parentSpanId").GetString());
        var log = Assert.Single(bodies, b => b.GetProperty("eventType").GetString() == "app.log");
        Assert.Equal(booker.GetProperty("spanId").GetString(), log.GetProperty("spanId").GetString());
        One(bodies, "agent.end", "booker");
        Assert.Equal("booked 3 flights", One(bodies, "agent.end", "planner").GetProperty("payload").GetProperty("output").GetString());
    }

    [Fact]
    public async Task Failure_IsRecordedAndRethrown()
    {
        var capture = new Capture();
        using var client = Client(capture);

        await Assert.ThrowsAsync<InvalidOperationException>(() => client.Agents.RunAsync("booker", async run =>
        {
            await run.ToolAsync("charge", null, () => Task.FromException<string>(new TimeoutException("gateway timeout"))).ContinueWith(_ => { });
            throw new InvalidOperationException("payment declined");
        }));

        var bodies = capture.Bodies;
        var tool = bodies.Single(b => b.GetProperty("eventType").GetString() == "app.span");
        Assert.Equal(2, tool.GetProperty("payload").GetProperty("status").GetProperty("code").GetInt32());
        Assert.Equal("System.TimeoutException", tool.GetProperty("payload").GetProperty("events")[0].GetProperty("attributes").GetProperty("exception.type").GetString());
        var error = bodies.Single(b => b.GetProperty("eventType").GetString() == "agent.error");
        Assert.Equal("System.InvalidOperationException", error.GetProperty("payload").GetProperty("exception.type").GetString());
        var end = One(bodies, "agent.end", "booker").GetProperty("payload");
        Assert.Equal(2, end.GetProperty("status").GetProperty("code").GetInt32());
        Assert.Equal("System.InvalidOperationException", end.GetProperty("exception.type").GetString());
    }

    [Fact]
    public async Task PropagatingException_IsReportedOnceButFailsEveryAgent()
    {
        var capture = new Capture();
        using var client = Client(capture);

        await Assert.ThrowsAsync<InvalidOperationException>(() => client.Agents.RunAsync("planner", run =>
            run.SubAgentAsync("booker", booker =>
                booker.ToolAsync("charge", null, () => Task.FromException(new InvalidOperationException("declined"))))));

        var bodies = capture.Bodies;
        Assert.DoesNotContain(bodies, b => b.GetProperty("eventType").GetString() == "agent.error");
        foreach (var agent in new[] { "planner", "booker" })
        {
            var end = One(bodies, "agent.end", agent).GetProperty("payload");
            Assert.Equal(2, end.GetProperty("status").GetProperty("code").GetInt32());
            Assert.Equal("declined", end.GetProperty("exception.message").GetString());
        }
    }

    [Fact]
    public async Task PublishFailures_NeverFailTheAgent()
    {
        var capture = new Capture { Fail = true };
        using var client = Client(capture, failOpen: false);
        var result = await client.Agents.RunAsync("planner", run =>
        {
            run.ModelCall("gpt-4o", inputTokens: 1, outputTokens: 1);
            return Task.FromResult(42);
        });
        Assert.Equal(42, result);
    }

    [Fact]
    public async Task Run_JoinsTheCallersActivity()
    {
        var capture = new Capture();
        using var client = Client(capture);
        using var outer = new Activity("request").SetIdFormat(ActivityIdFormat.W3C).Start();
        await client.Agents.RunAsync("planner", _ => Task.CompletedTask);
        var start = One(capture.Bodies, "agent.start", "planner");
        Assert.Equal(outer.TraceId.ToHexString(), start.GetProperty("traceId").GetString());
        Assert.Equal(outer.SpanId.ToHexString(), start.GetProperty("parentSpanId").GetString());
    }
}
