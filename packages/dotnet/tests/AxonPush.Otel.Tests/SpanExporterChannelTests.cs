using System.Diagnostics;
using System.Net;
using System.Text.Json;
using OpenTelemetry;
using OpenTelemetry.Trace;
using Xunit;

namespace AxonPush.Otel.Tests;

public sealed class SpanExporterChannelTests
{
    private sealed class Capture : HttpMessageHandler
    {
        public List<JsonElement> Bodies { get; } = new();
        public List<int> BatchSizes { get; } = new();
        public string? Path { get; private set; }
        public Func<int, HttpResponseMessage> Reply { get; init; } = _ => new HttpResponseMessage(HttpStatusCode.Accepted);

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            var events = JsonDocument.Parse(await request.Content!.ReadAsStringAsync(cancellationToken)).RootElement.GetProperty("events").Clone();
            Path = request.RequestUri!.AbsolutePath;
            BatchSizes.Add(events.GetArrayLength());
            Bodies.AddRange(events.EnumerateArray());
            return Reply(BatchSizes.Count);
        }
    }

    [Theory]
    [InlineData(null, null, null)]
    [InlineData("chan_client", null, "chan_client")]
    [InlineData("chan_client", "chan_exporter", "chan_exporter")]
    public void ExporterWithoutChannel_FallsBackToClientThenServerDefault(string? clientChannel, string? exporterChannel, string? expected)
    {
        var capture = new Capture();
        using var http = new HttpClient(capture) { BaseAddress = new Uri("https://example.test/") };
        using var client = new AxonPushClient(new AxonPushOptions { ApiKey = "ak_test", ChannelId = clientChannel }, http);
        var sourceName = "exporter-channel-" + Guid.NewGuid().ToString("N");
        using (var provider = Sdk.CreateTracerProviderBuilder()
            .AddSource(sourceName)
            .AddProcessor(new SimpleActivityExportProcessor(new AxonPushSpanExporter(client, new AxonPushSpanExporterOptions { ChannelId = exporterChannel })))
            .Build())
        using (var source = new ActivitySource(sourceName))
        {
            source.StartActivity("work")!.Dispose();
        }

        var body = Assert.Single(capture.Bodies);
        Assert.Equal(expected, body.TryGetProperty("channel_id", out var channel) ? channel.GetString() : null);
    }

    private static (ExportResult Result, AxonPushSpanExporter Exporter) Export(Capture capture, int spans, bool failOpen = true)
    {
        var http = new HttpClient(capture) { BaseAddress = new Uri("https://example.test/") };
        var client = new AxonPushClient(new AxonPushOptions { ApiKey = "ak_test", MaxRetries = 0, FailOpen = failOpen }, http);
        var exporter = new AxonPushSpanExporter(client, new AxonPushSpanExporterOptions());
        var activities = Enumerable.Range(0, spans).Select(i =>
        {
            var activity = new Activity("span " + i).SetIdFormat(ActivityIdFormat.W3C).Start();
            activity.Stop();
            return activity;
        }).ToArray();
        return (exporter.Export(new Batch<Activity>(activities, activities.Length)), exporter);
    }

    [Fact]
    public void OneExportSharesRequests()
    {
        var capture = new Capture();
        var (result, exporter) = Export(capture, 120);

        Assert.Equal(ExportResult.Success, result);
        Assert.Equal("/events/batch", capture.Path);
        Assert.Equal([50, 50, 20], capture.BatchSizes);
        Assert.Equal(120, capture.Bodies.Select(body => body.GetProperty("dedupKey").GetString()).Distinct().Count());
        Assert.Equal(0, exporter.FailedCount);
    }

    [Theory]
    [InlineData(true)]
    [InlineData(false)]
    public void LostSpansFailTheExportAndAreCounted(bool failOpen)
    {
        var capture = new Capture { Reply = n => new HttpResponseMessage(n == 1 ? HttpStatusCode.Unauthorized : HttpStatusCode.OK) };
        var (result, exporter) = Export(capture, 60, failOpen);

        Assert.Equal(ExportResult.Failure, result);
        Assert.Equal(50, exporter.FailedCount);
    }

    [Fact]
    public async Task ShutdownStopsAnExportThatIsStillWaiting()
    {
        using var http = new HttpClient(new Hanging()) { BaseAddress = new Uri("https://example.test/") };
        using var client = new AxonPushClient(new AxonPushOptions { ApiKey = "ak_test" }, http);
        var exporter = new AxonPushSpanExporter(client, new AxonPushSpanExporterOptions());
        using var activity = new Activity("stuck").SetIdFormat(ActivityIdFormat.W3C).Start();
        activity.Stop();
        var export = Task.Run(() => exporter.Export(new Batch<Activity>([activity], 1)));
        await Task.Delay(50);
        exporter.Shutdown(100);

        Assert.Equal(ExportResult.Failure, await export.WaitAsync(TimeSpan.FromSeconds(5)));
        Assert.Equal(1, exporter.FailedCount);
    }

    private sealed class Hanging : HttpMessageHandler
    {
        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            await Task.Delay(Timeout.Infinite, cancellationToken);
            throw new InvalidOperationException();
        }
    }
}
