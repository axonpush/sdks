using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.DependencyInjection.Extensions;
using Microsoft.Extensions.Logging;

namespace AxonPush.Logging;

public static class AxonPushLoggingBuilderExtensions
{
    /// <summary>Sends log records to axonpush as <c>app.log</c> events. Uses the registered
    /// <see cref="AxonPushClient"/>, or one built from the <c>AXONPUSH_*</c> environment variables.</summary>
    public static ILoggingBuilder AddAxonPush(this ILoggingBuilder builder, Action<AxonPushLoggerOptions>? configure = null)
    {
        ArgumentNullException.ThrowIfNull(builder);
        builder.Services.TryAddEnumerable(ServiceDescriptor.Singleton<ILoggerProvider, AxonPushLoggerProvider>(services =>
        {
            var registered = services.GetService<AxonPushClient>();
            var client = registered ?? new AxonPushClient(AxonPushOptions.FromEnvironment());
            return new AxonPushLoggerProvider(client, Configure(configure), ownsClient: registered is null);
        }));
        return builder;
    }

    /// <summary>Sends log records to axonpush through the given client. The caller owns the client.</summary>
    public static ILoggingBuilder AddAxonPush(this ILoggingBuilder builder, AxonPushClient client, Action<AxonPushLoggerOptions>? configure = null)
    {
        ArgumentNullException.ThrowIfNull(builder);
        ArgumentNullException.ThrowIfNull(client);
        builder.Services.TryAddEnumerable(ServiceDescriptor.Singleton<ILoggerProvider, AxonPushLoggerProvider>(_ => new AxonPushLoggerProvider(client, Configure(configure))));
        return builder;
    }

    private static AxonPushLoggerOptions Configure(Action<AxonPushLoggerOptions>? configure)
    {
        var options = new AxonPushLoggerOptions();
        configure?.Invoke(options);
        return options;
    }
}
