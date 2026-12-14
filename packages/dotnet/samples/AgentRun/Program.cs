using AxonPush;
using AxonPush.Agents;
using AxonPush.Logging;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;

// A travel agent with no real model: it records what a real one would.
// Set AXONPUSH_API_KEY (and AXONPUSH_BASE_URL for a self-hosted API) before running.
var builder = Host.CreateApplicationBuilder(args);
builder.Services.AddSingleton(_ => new AxonPushClient(AxonPushOptions.FromEnvironment()));
builder.Logging.AddAxonPush();
using var host = builder.Build();

var client = host.Services.GetRequiredService<AxonPushClient>();
var logger = host.Services.GetRequiredService<ILogger<Program>>();
var user = args.FirstOrDefault() ?? "user-42";

using (client.BeginContext(new RequestContext
{
    WorkspaceId = Environment.GetEnvironmentVariable("AXONPUSH_WORKSPACE_ID") ?? "default",
    Environment = Environment.GetEnvironmentVariable("AXONPUSH_ENVIRONMENT") ?? "dev",
    Subjects = new Dictionary<string, string> { ["user"] = user },
}))
{
    try
    {
        await client.Agents.RunAsync("planner", async run =>
        {
            if (logger.IsEnabled(LogLevel.Information))
            {
                logger.LogInformation("Planning a trip for {User}", user);
            }
            run.ModelCall("gpt-4o-mini", provider: "openai", inputTokens: 120, outputTokens: 45, costUsd: 0.0123,
                inputMessages: "Find me a flight from Kolkata to Leeds", outputMessages: "Searching flights.",
                duration: TimeSpan.FromMilliseconds(850));

            var flights = await run.ToolAsync("search_flights", new { from = "CCU", to = "LBA" },
                () => Task.FromResult(new[] { "AI-161", "BA-256" }));
            if (logger.IsEnabled(LogLevel.Information))
            {
                logger.LogInformation("Found {Count} flights", flights.Length);
            }

            await run.SubAgentAsync("booker", async booker =>
            {
                booker.ModelCall("claude-sonnet-4-5", provider: "anthropic", inputTokens: 300, outputTokens: 80);
                await booker.ToolAsync("charge_card", new { amount = 412.50 }, async () =>
                {
                    await Task.Delay(50);
                    throw new InvalidOperationException("card declined by issuer");
                });
            });
        }, input: "Plan a trip to Leeds");
    }
    catch (InvalidOperationException ex)
    {
        logger.LogError(ex, "Trip planning failed");
    }
}

await host.Services.GetServices<ILoggerProvider>().OfType<AxonPushLoggerProvider>().Single().FlushAsync(TimeSpan.FromSeconds(5));
