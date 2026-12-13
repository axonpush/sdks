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

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            Bodies.Add(JsonDocument.Parse(await request.Content!.ReadAsStringAsync(cancellationToken)).RootElement.Clone());
            return new HttpResponseMessage(HttpStatusCode.OK);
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
}
