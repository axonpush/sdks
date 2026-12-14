using System.Net;
using System.Text;
using Xunit;

namespace AxonPush.Tests;

public sealed class ErrorParsingTests
{
    private sealed class ProblemHandler(HttpStatusCode status, string body) : HttpMessageHandler
    {
        protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken) =>
            Task.FromResult(new HttpResponseMessage(status) { Content = new StringContent(body, Encoding.UTF8, "application/problem+json") });
    }

    private static async Task<AxonPushException> Fail(HttpStatusCode status, string body)
    {
        using var handler = new ProblemHandler(status, body);
        using var http = new HttpClient(handler) { BaseAddress = new Uri("http://errors.example.test/") };
        using var sdk = new AxonPushClient(new AxonPushOptions { ApiKey = "ak_synthetic", TenantId = "tenant_synthetic", MaxRetries = 0 }, http);
        return await Assert.ThrowsAsync<AxonPushException>(() => sdk.Capabilities.OperationsAsync());
    }

    [Fact]
    public async Task ValidationProblem_NamesTheField()
    {
        var ex = await Fail(HttpStatusCode.UnprocessableEntity,
            """{"title":"Unprocessable Entity","status":422,"detail":"validation failed","errors":[{"message":"expected length >= 1","location":"body.name","value":""}]}""");
        Assert.Equal(HttpStatusCode.UnprocessableEntity, ex.StatusCode);
        Assert.Equal("validation failed", ex.Detail);
        Assert.Equal([new AxonPushFieldError("expected length >= 1", "body.name")], ex.Errors);
        Assert.EndsWith("validation failed: body.name: expected length >= 1", ex.Message);
    }

    [Fact]
    public async Task Detail_IsInTheMessage()
    {
        var ex = await Fail(HttpStatusCode.Unauthorized, """{"title":"Unauthorized","status":401,"detail":"authentication required"}""");
        Assert.Equal("authentication required", ex.Detail);
        Assert.Empty(ex.Errors);
        Assert.EndsWith("authentication required", ex.Message);
    }

    [Fact]
    public async Task NonJsonBody_KeepsTheStatusMessage()
    {
        var ex = await Fail(HttpStatusCode.BadGateway, "<html>bad gateway</html>");
        Assert.Null(ex.Detail);
        Assert.Equal("<html>bad gateway</html>", ex.ResponseBody);
        Assert.Contains("502", ex.Message);
    }
}
