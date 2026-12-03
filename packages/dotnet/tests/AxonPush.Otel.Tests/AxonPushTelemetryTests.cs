using System.Diagnostics;
using System.IO.Compression;
using System.Net;
using System.Text;
using AxonPush.Otel.Telemetry;
using Xunit;

namespace AxonPush.Otel.Tests;

/// <summary>
/// Exercises the OTel-native telemetry path against a mock OTLP/HTTP receiver, mirroring the
/// Python SDK's telemetry test: it asserts the exporter posts to <c>/v1/traces</c> with the
/// AxonPush headers and that the exported protobuf carries the <c>gen_ai.*</c> attributes.
/// </summary>
public sealed class AxonPushTelemetryTests
{
    [Fact]
    public async Task ExportsGenAiSpan_WithHeadersAndAttributes()
    {
        using var receiver = new MockOtlpReceiver();
        receiver.Start();

        var source = new ActivitySource("axonpush");
        using var handle = AxonPushTelemetry.ConfigureTelemetry(o =>
        {
            o.BaseUrl = receiver.BaseUrl;
            o.ApiKey = "test-key-123";
            o.ChannelId = "chan-abc";
            o.ServiceName = "telemetry-test";
            o.Environment = "test";
            o.ServiceVersion = "9.9.9";
        });

        using (var activity = GenAi.StartSpan(source, operation: "chat", requestModel: "gpt-4o", system: "openai"))
        {
            Assert.NotNull(activity);
            GenAi.RecordResponse(
                activity,
                responseModel: "gpt-4o",
                inputTokens: 12,
                outputTokens: 48,
                cacheWriteTokens: 7);
            GenAi.RecordContent(
                activity,
                inputMessages: "[{\"role\":\"user\",\"parts\":[{\"type\":\"text\",\"content\":\"hello world\"}]}]",
                outputMessages: "[{\"role\":\"assistant\",\"parts\":[{\"type\":\"text\",\"content\":\"hi there\"}]}]",
                handle: handle);
        }

        Assert.True(handle.Flush(5000), "telemetry flush timed out");

        var request = await receiver.WaitForRequestAsync(TimeSpan.FromSeconds(5));

        Assert.Equal("/v1/traces", request.Path);
        Assert.Equal("test-key-123", request.Headers["X-API-Key"]);
        Assert.Equal("chan-abc", request.Headers["X-Axonpush-Channel"]);
        Assert.Contains("application/x-protobuf", request.ContentType);

        // OTLP protobuf embeds attribute keys and string values as UTF-8; assert on the wire bytes.
        var body = Encoding.UTF8.GetString(request.Body);
        Assert.Contains("gen_ai.operation.name", body);
        Assert.Contains("gen_ai.request.model", body);
        Assert.Contains("gen_ai.system", body);
        Assert.Contains("gen_ai.response.model", body);
        Assert.Contains("gen_ai.usage.input_tokens", body);
        Assert.Contains("gen_ai.usage.output_tokens", body);
        Assert.Contains("gen_ai.usage.cache_creation.input_tokens", body);
        Assert.Contains("gen_ai.input.messages", body);
        Assert.Contains("hello world", body);
        Assert.Contains("gen_ai.output.messages", body);
        Assert.Contains("hi there", body);
        Assert.Contains("telemetry-test", body); // service.name resource attribute
    }

    [Fact]
    public void OtlpExporter_DoesNotForwardCredentialOnRedirect()
    {
        using var destination = new MockOtlpReceiver();
        destination.Start();
        using var origin = new MockOtlpReceiver { RedirectLocation = destination.BaseUrl + "/v1/traces" };
        origin.Start();
        using var source = new ActivitySource("axonpush");
        using var handle = AxonPushTelemetry.ConfigureTelemetry(o =>
        {
            o.BaseUrl = origin.BaseUrl;
            o.ApiKey = "ak_synthetic";
        });
        using (source.StartActivity("redirect-test")) { }
        handle.Flush(5000);
        Assert.True(origin.Received);
        Assert.False(destination.Received);
    }

    [Fact]
    public void RecordContent_SetsSemanticConventionAttributesInFull()
    {
        var source = new ActivitySource("axonpush.content-test");
        using var listener = new ActivityListener
        {
            ShouldListenTo = s => s.Name == source.Name,
            Sample = (ref ActivityCreationOptions<ActivityContext> _) => ActivitySamplingResult.AllDataAndRecorded,
        };
        ActivitySource.AddActivityListener(listener);

        using var activity = GenAi.StartSpan(source, operation: "chat", requestModel: "gpt-4o");
        Assert.NotNull(activity);
        var longText = new string('x', 20000);
        GenAi.RecordContent(
            activity,
            inputMessages: new List<object?>
            {
                new Dictionary<string, object?>
                {
                    ["role"] = "user",
                    ["parts"] = new List<object?> { new Dictionary<string, object?> { ["type"] = "text", ["content"] = longText } },
                },
            },
            systemInstructions: "You are terse.",
            toolDefinitions: new List<object?> { new Dictionary<string, object?> { ["type"] = "function", ["name"] = "weather" } },
            toolCallArguments: new Dictionary<string, object?> { ["city"] = "Leeds", ["api_key"] = "sk-should-be-masked" },
            toolCallResult: "sunny");

        Assert.Empty(activity.Events);
        Assert.Contains(longText, Assert.IsType<string>(activity.GetTagItem("gen_ai.input.messages")));
        Assert.Equal("You are terse.", activity.GetTagItem("gen_ai.system_instructions"));
        Assert.Contains("weather", Assert.IsType<string>(activity.GetTagItem("gen_ai.tool.definitions")));
        var arguments = Assert.IsType<string>(activity.GetTagItem("gen_ai.tool.call.arguments"));
        Assert.Contains("Leeds", arguments);
        Assert.Contains("[REDACTED]", arguments);
        Assert.DoesNotContain("sk-should-be-masked", arguments);
        Assert.Equal("sunny", activity.GetTagItem("gen_ai.tool.call.result"));
        Assert.Null(activity.GetTagItem("gen_ai.output.messages"));
    }
}

/// <summary>Minimal in-process OTLP/HTTP receiver backed by <see cref="HttpListener"/>.</summary>
internal sealed class MockOtlpReceiver : IDisposable
{
    private readonly HttpListener _listener = new();
    private readonly TaskCompletionSource<CapturedRequest> _received =
        new(TaskCreationOptions.RunContinuationsAsynchronously);
    private readonly int _port;

    public MockOtlpReceiver()
    {
        _port = GetFreePort();
        _listener.Prefixes.Add($"http://127.0.0.1:{_port}/");
    }

    public string? RedirectLocation { get; init; }
    public bool Received => _received.Task.IsCompletedSuccessfully;

    public string BaseUrl => $"http://127.0.0.1:{_port}";

    public void Start()
    {
        _listener.Start();
        _ = Task.Run(AcceptLoop);
    }

    public Task<CapturedRequest> WaitForRequestAsync(TimeSpan timeout) =>
        _received.Task.WaitAsync(timeout);

    private async Task AcceptLoop()
    {
        try
        {
            var context = await _listener.GetContextAsync();
            var request = context.Request;

            byte[] body;
            using (var ms = new MemoryStream())
            {
                await request.InputStream.CopyToAsync(ms);
                body = ms.ToArray();
            }

            if (string.Equals(request.Headers["Content-Encoding"], "gzip", StringComparison.OrdinalIgnoreCase))
            {
                body = Decompress(body);
            }

            var headers = new Dictionary<string, string?>(StringComparer.OrdinalIgnoreCase);
            foreach (string key in request.Headers.AllKeys!)
            {
                headers[key] = request.Headers[key];
            }

            _received.TrySetResult(new CapturedRequest(
                request.Url!.AbsolutePath,
                request.ContentType ?? string.Empty,
                headers,
                body));

            // A valid empty ExportTraceServiceResponse is zero bytes; 200 with empty body is fine.
            context.Response.StatusCode = RedirectLocation is null ? 200 : 307;
            if (RedirectLocation is not null) context.Response.RedirectLocation = RedirectLocation;
            context.Response.ContentType = "application/x-protobuf";
            context.Response.Close();
        }
        catch (Exception ex)
        {
            _received.TrySetException(ex);
        }
    }

    private static byte[] Decompress(byte[] data)
    {
        using var input = new MemoryStream(data);
        using var gzip = new GZipStream(input, CompressionMode.Decompress);
        using var output = new MemoryStream();
        gzip.CopyTo(output);
        return output.ToArray();
    }

    private static int GetFreePort()
    {
        var l = new System.Net.Sockets.TcpListener(IPAddress.Loopback, 0);
        l.Start();
        var port = ((IPEndPoint)l.LocalEndpoint).Port;
        l.Stop();
        return port;
    }

    public void Dispose()
    {
        if (_listener.IsListening)
        {
            _listener.Stop();
        }
        ((IDisposable)_listener).Dispose();
    }
}

internal sealed record CapturedRequest(
    string Path,
    string ContentType,
    IReadOnlyDictionary<string, string?> Headers,
    byte[] Body);
