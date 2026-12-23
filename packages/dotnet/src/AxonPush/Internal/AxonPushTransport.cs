using AxonPush.Operations;
using Polly;
using Polly.Retry;
using System.Diagnostics;
using System.Net;
using System.Net.Http.Headers;
using System.Net.Http.Json;
using System.Reflection;
using System.Text.Json;
using AxonPush.Events;
using Microsoft.Extensions.Logging;
using Microsoft.Extensions.Logging.Abstractions;

namespace AxonPush.Internal;

/// <summary>
/// Inner HTTP machinery used by <see cref="EventsResource"/>. Owns the retry loop, header stamping,
/// JSON serialisation, and fail-open logic.
/// </summary>
internal sealed class AxonPushTransport : IDisposable
{
    /// <summary>
    /// Publish route, singular. This read "events" and 404ed against
    /// <c>GET /events/search</c>, the only route on that plural path.
    /// ContractTests asserts it against contract/openapi.sdk.json.
    /// </summary>
    internal const string EventsPath = "event";

    internal const string EventBatchPath = "events/batch";

    internal const int MaxBatchEvents = 50;

    /// <summary>Leaves room for the envelope under the route's 1 MiB limit.</summary>
    internal const int MaxBatchBytes = 1000 * 1024;

    private static readonly string UserAgent =
        $"axonpush-dotnet/{typeof(AxonPushTransport).Assembly.GetName().Version?.ToString(3) ?? "0.0.0"}";

    private readonly HttpClient _httpClient;
    private readonly bool _ownsHttpClient;
    private readonly AxonPushOptions _options;
    private readonly ILogger<AxonPushTransport> _logger;

    public AxonPushTransport(AxonPushOptions options, HttpClient? injectedClient, ILoggerFactory? loggerFactory)
    {
        options.Validate();
        _options = options;
        _logger = (loggerFactory ?? NullLoggerFactory.Instance).CreateLogger<AxonPushTransport>();

        if (injectedClient is not null)
        {
            _httpClient = injectedClient;
            _ownsHttpClient = false;
        }
        else
        {
            // Redirect handlers preserve custom API-key headers. Never send them to
            // a redirect target; callers must configure the canonical API URL.
            _httpClient = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false })
            {
                BaseAddress = options.BaseUrl,
                Timeout = options.Timeout,
            };
            _ownsHttpClient = true;
        }

        if (_httpClient.BaseAddress is null)
        {
            _httpClient.BaseAddress = options.BaseUrl;
        }
    }

    private async Task<(HttpResponseMessage Response, int Attempts)> SendWithRetryAsync(
        Func<HttpRequestMessage> create, bool retrySafe, CancellationToken userCancellation)
    {
        using var budget = CancellationTokenSource.CreateLinkedTokenSource(userCancellation);
        budget.CancelAfter(_options.Timeout);
        var attempts = 0;
        var pipeline = new ResiliencePipelineBuilder<HttpResponseMessage>()
            .AddRetry(new RetryStrategyOptions<HttpResponseMessage>
            {
                MaxRetryAttempts = Math.Max(1, _options.MaxRetries),
                Delay = TimeSpan.FromMilliseconds(250),
                MaxDelay = TimeSpan.FromSeconds(4),
                BackoffType = DelayBackoffType.Exponential,
                UseJitter = true,
                ShouldHandle = args => ValueTask.FromResult(retrySafe && _options.MaxRetries > 0 &&
                    (args.Outcome.Result is { } response ? RetryPolicy.ShouldRetry(response) :
                    args.Outcome.Exception is { } ex && RetryPolicy.ShouldRetry(ex, budget.Token))),
                DelayGenerator = args => ValueTask.FromResult<TimeSpan?>(args.Outcome.Result is { } response && response.Headers.RetryAfter is not null
                    ? RetryPolicy.ParseRetryAfter(response, TimeSpan.Zero) : null),
                OnRetry = args => { args.Outcome.Result?.Dispose(); return default; },
            }).Build();
        try
        {
            var result = await pipeline.ExecuteAsync(async token =>
            {
                attempts++;
                using var message = create();
                StampHeaders(message);
                return await _httpClient.SendAsync(message, token).ConfigureAwait(false);
            }, budget.Token).ConfigureAwait(false);
            return (result, attempts);
        }
        catch (OperationCanceledException) when (!userCancellation.IsCancellationRequested)
        {
            throw new AxonPushException("AxonPush invocation timed out.") { Data = { ["AxonPush.Attempts"] = attempts } };
        }
        catch (Exception ex) { ex.Data["AxonPush.Attempts"] = attempts; throw; }
    }

    private PublishRequest WithDefaults(PublishRequest request) => request with
    {
        DedupKey = string.IsNullOrEmpty(request.DedupKey) ? Guid.NewGuid().ToString() : request.DedupKey,
        ChannelId = string.IsNullOrWhiteSpace(request.ChannelId) ? _options.ChannelId : request.ChannelId,
    };

    public void ReportLosses(long failed, long dropped, string reason) =>
        AxonPushTransportLogs.RecordsLost(_logger, failed, dropped, reason);

    public async Task<PublishResult> PostEventAsync(PublishRequest request, CancellationToken userCancellation)
    {
        request = WithDefaults(request);
        var attempts = 0;
        try
        {
            var result = await SendWithRetryAsync(() =>
            {
                var message = new HttpRequestMessage(HttpMethod.Post, EventsPath) { Content = JsonContent.Create(request, options: AxonPushJsonOptions.Default) };
                if (!string.IsNullOrWhiteSpace(request.Environment)) message.Headers.Add("X-Axonpush-Environment", request.Environment);
                return message;
            }, true, userCancellation).ConfigureAwait(false);
            attempts = result.Attempts;
            using var response = result.Response;
            if (response.IsSuccessStatusCode) return PublishResult.Ok(response.StatusCode, attempts);
            return HandleFailure(AxonPushException.FromResponse("AxonPush publish", response.StatusCode, response.ReasonPhrase,
                await ReadBodyAsync(response).ConfigureAwait(false)), attempts);
        }
        catch (OperationCanceledException) when (userCancellation.IsCancellationRequested) { throw; }
        catch (AxonPushException ex) { return HandleFailure(ex, ex.Data["AxonPush.Attempts"] as int? ?? attempts); }
        catch (Exception ex) { return HandleFailure(new AxonPushException("AxonPush publish failed.", ex), ex.Data["AxonPush.Attempts"] as int? ?? attempts); }
    }

    /// <summary>Delivers events in as few requests as the server's limits allow and reports the losses.</summary>
    public async Task<BatchLoss> PostEventBatchAsync(IEnumerable<PublishRequest> requests, CancellationToken cancellationToken)
    {
        var loss = BatchLoss.None;
        foreach (var group in requests.GroupBy(request => request.Environment))
        {
            var chunk = new List<byte[]>();
            var bytes = 0;
            foreach (var request in group)
            {
                byte[] json;
                try { json = JsonSerializer.SerializeToUtf8Bytes(WithDefaults(request), AxonPushJsonOptions.Default); }
                catch (Exception ex) { loss = loss.Plus(1, ex.Message); continue; }
                if (chunk.Count == MaxBatchEvents || (chunk.Count > 0 && bytes + json.Length + 1 > MaxBatchBytes))
                {
                    loss = loss.Plus(await SendBatchAsync(chunk, group.Key, cancellationToken).ConfigureAwait(false));
                    chunk = [];
                    bytes = 0;
                }
                chunk.Add(json);
                bytes += json.Length + 1;
            }
            if (chunk.Count > 0) loss = loss.Plus(await SendBatchAsync(chunk, group.Key, cancellationToken).ConfigureAwait(false));
        }
        return loss;
    }

    private async Task<BatchLoss> SendBatchAsync(List<byte[]> events, string? environment, CancellationToken cancellationToken)
    {
        var loss = BatchLoss.None;
        for (var attempt = 0; ; attempt++)
        {
            List<BatchResult>? results;
            try
            {
                results = await PostBatchAsync(events, environment, cancellationToken).ConfigureAwait(false);
            }
            catch (AxonPushException ex) when (events.Count > 1 && ex.StatusCode is HttpStatusCode.BadRequest or HttpStatusCode.RequestEntityTooLarge or HttpStatusCode.UnprocessableEntity)
            {
                // One bad event fails the whole request; halve it to keep the good ones.
                var half = events.Count / 2;
                loss = loss.Plus(await SendBatchAsync(events[..half], environment, cancellationToken).ConfigureAwait(false));
                return loss.Plus(await SendBatchAsync(events[half..], environment, cancellationToken).ConfigureAwait(false));
            }
            catch (Exception ex)
            {
                return loss.Plus(events.Count, ex.Message);
            }

            if (results is not { Count: > 0 }) return loss;
            var again = new List<byte[]>();
            string? reason = null;
            for (var i = 0; i < events.Count; i++)
            {
                var result = results.Find(r => r.Index == i);
                if (result?.Status == "accepted") continue;
                reason = $"event {result?.ErrorCode ?? "not accepted"}";
                if (result?.Status == "retryable") again.Add(events[i]);
                else loss = loss.Plus(1, reason);
            }
            if (again.Count == 0) return loss;
            if (attempt >= _options.MaxRetries) return loss.Plus(again.Count, reason);
            events = again;
            try { await Task.Delay(RetryPolicy.DelayFor(attempt + 1), cancellationToken).ConfigureAwait(false); }
            catch (OperationCanceledException ex) { return loss.Plus(events.Count, ex.Message); }
        }
    }

    private async Task<List<BatchResult>?> PostBatchAsync(List<byte[]> events, string? environment, CancellationToken cancellationToken)
    {
        using var body = new MemoryStream();
        body.Write("{\"events\":["u8);
        for (var i = 0; i < events.Count; i++)
        {
            if (i > 0) body.Write(","u8);
            body.Write(events[i]);
        }
        body.Write("]}"u8);
        var bytes = body.ToArray();
        var (response, _) = await SendWithRetryAsync(() =>
        {
            var message = new HttpRequestMessage(HttpMethod.Post, EventBatchPath) { Content = new ByteArrayContent(bytes) };
            message.Content.Headers.ContentType = new MediaTypeHeaderValue("application/json") { CharSet = "utf-8" };
            if (!string.IsNullOrWhiteSpace(environment)) message.Headers.Add("X-Axonpush-Environment", environment);
            return message;
        }, true, cancellationToken).ConfigureAwait(false);
        using (response)
        {
            var text = await ReadBodyAsync(response).ConfigureAwait(false);
            if (!response.IsSuccessStatusCode)
                throw AxonPushException.FromResponse("AxonPush batch publish", response.StatusCode, response.ReasonPhrase, text);
            if (string.IsNullOrWhiteSpace(text)) return null;
            return JsonSerializer.Deserialize<BatchReply>(text, AxonPushJsonOptions.Default)?.Results;
        }
    }

    private sealed record BatchReply(List<BatchResult>? Results);

    private sealed record BatchResult(int Index, string? Status, string? ErrorCode);

    /// <summary>Typed control-plane operations never fail open.</summary>
    public async Task<TResponse?> SendAsync<TResponse>(HttpMethod method, string path, object? body, CancellationToken userCancellation) where TResponse : class
    {
        try
        {
            var result = await SendWithRetryAsync(() => new HttpRequestMessage(method, path)
            { Content = body is null ? null : JsonContent.Create(body, body.GetType(), options: AxonPushJsonOptions.Default) }, method == HttpMethod.Get || method == HttpMethod.Head ||
                (method == HttpMethod.Post && path.StartsWith("workspaces/", StringComparison.Ordinal) && path.EndsWith("/observations", StringComparison.Ordinal) && body is WorkspaceIngestInputBody batch && batch.Observations is not null && batch.Observations.All(item => !string.IsNullOrEmpty(item.SourceEventId))), userCancellation).ConfigureAwait(false);
            using var response = result.Response;
            if (!response.IsSuccessStatusCode) throw AxonPushException.FromResponse($"AxonPush request to {path}", response.StatusCode, response.ReasonPhrase,
                await ReadBodyAsync(response).ConfigureAwait(false));
            if (response.StatusCode == HttpStatusCode.NoContent) return null;
            return await response.Content.ReadFromJsonAsync<TResponse>(AxonPushJsonOptions.Default, userCancellation).ConfigureAwait(false);
        }
        catch (OperationCanceledException) when (userCancellation.IsCancellationRequested) { throw; }
        catch (AxonPushException) { throw; }
        catch (Exception ex) { throw new AxonPushException($"AxonPush request to {path} failed.", ex); }
    }

    /// <summary>Observation acceptance fails open on connection failure when configured.</summary>
    public async Task<TResponse?> SendObservationAsync<TResponse>(
        HttpMethod method, string path, object? body, CancellationToken cancellationToken)
        where TResponse : class
    {
        try
        {
            return await SendAsync<TResponse>(method, path, body, cancellationToken).ConfigureAwait(false);
        }
        catch (AxonPushException ex) when (_options.FailOpen && ex.StatusCode is null)
        {
            AxonPushTransportLogs.PublishFailedFailOpen(_logger, ex);
            return null;
        }
    }

    private void StampHeaders(HttpRequestMessage message)
    {
        if (!string.IsNullOrWhiteSpace(_options.ApiKey))
        {
            // pt_ public ingest tokens go on X-Public-Token; ak_ API keys on x-axonpush-api-key.
            var authHeader = _options.ApiKey!.StartsWith("pt_", StringComparison.Ordinal)
                ? "X-Public-Token"
                : "x-axonpush-api-key";
            if (!message.Headers.Contains(authHeader))
            {
                message.Headers.Add(authHeader, _options.ApiKey);
            }
        }

        if (!message.Headers.Contains("x-tenant-id") && !string.IsNullOrWhiteSpace(_options.TenantId))
        {
            message.Headers.Add("x-tenant-id", _options.TenantId);
        }

        if (!string.IsNullOrWhiteSpace(_options.Environment) && !message.Headers.Contains("X-Axonpush-Environment"))
        {
            message.Headers.Add("X-Axonpush-Environment", _options.Environment);
        }

        var current = Activity.Current;
        if (current is not null && current.TraceId != default && !message.Headers.Contains("X-Axonpush-Trace-Id"))
        {
            message.Headers.Add("X-Axonpush-Trace-Id", current.TraceId.ToHexString());
        }

        if (message.Headers.UserAgent.Count == 0)
        {
            message.Headers.TryAddWithoutValidation("User-Agent", UserAgent);
        }
    }

    private PublishResult HandleFailure(AxonPushException ex, int attempts)
    {
        if (_options.FailOpen)
        {
            AxonPushTransportLogs.PublishFailedFailOpen(_logger, ex);
            return PublishResult.Failed(ex.Message, ex.StatusCode, attempts);
        }

        throw ex;
    }

    private static async Task<string?> ReadBodyAsync(HttpResponseMessage response)
    {
        try
        {
            return await response.Content.ReadAsStringAsync().ConfigureAwait(false);
        }
        catch (Exception)
        {
            return null;
        }
    }

    public void Dispose()
    {
        if (_ownsHttpClient)
        {
            _httpClient.Dispose();
        }
    }
}

/// <summary>Events lost while sending a batch, with the latest reason.</summary>
internal sealed record BatchLoss(int Count, string? Reason)
{
    public static BatchLoss None { get; } = new(0, null);

    public BatchLoss Plus(int count, string? reason) => new(Count + count, reason ?? Reason);

    public BatchLoss Plus(BatchLoss other) => Plus(other.Count, other.Reason);
}
