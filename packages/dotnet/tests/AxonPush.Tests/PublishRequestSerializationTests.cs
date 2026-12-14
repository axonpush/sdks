using System.Text.Json;
using AxonPush.Events;
using AxonPush.Internal;
using Xunit;

namespace AxonPush.Tests;

public class PublishRequestSerializationTests
{
    [Fact]
    public void Serializes_With_The_Field_Names_The_Contract_Declares()
    {
        var request = new PublishRequest
        {
            Identifier = "0123456789abcdef",
            Payload = new Dictionary<string, object?>
            {
                ["traceId"] = "abcd",
                ["nested"] = new Dictionary<string, object?> { ["k"] = "v" },
            },
            ChannelId = "ch_1",
            EventType = EventType.AppSpan,
            TraceId = "0123456789abcdef0123456789abcdef",
            SpanId = "fedcba9876543210",
            Environment = "production",
            Metadata = new Dictionary<string, object?> { ["source"] = "test" },
            ParentEventId = "synthetic-parent",
        };

        var json = JsonSerializer.Serialize(request, AxonPushJsonOptions.Default);

        using var doc = JsonDocument.Parse(json);
        var root = doc.RootElement;

        Assert.Equal("0123456789abcdef", root.GetProperty("identifier").GetString());
        Assert.Equal("ch_1", root.GetProperty("channel_id").GetString());
        Assert.Equal(EventType.AppSpan, root.GetProperty("eventType").GetString());
        Assert.Equal("0123456789abcdef0123456789abcdef", root.GetProperty("traceId").GetString());
        Assert.Equal("fedcba9876543210", root.GetProperty("spanId").GetString());
        Assert.False(root.TryGetProperty("environment", out _));
        Assert.False(root.TryGetProperty("parentEventId", out _));
        Assert.Equal("synthetic-parent", root.GetProperty("metadata").GetProperty("axonpush.parent_event_id").GetString());
        Assert.Equal("test", root.GetProperty("metadata").GetProperty("source").GetString());

        Assert.Equal("abcd", root.GetProperty("payload").GetProperty("traceId").GetString());
        Assert.Equal("v", root.GetProperty("payload").GetProperty("nested").GetProperty("k").GetString());
    }

    [Fact]
    public void AgentName_Is_Sent_As_GenAi_Agent_Name()
    {
        var request = new PublishRequest { Identifier = "e", Payload = new { }, AgentName = "planner" };

        using var doc = JsonDocument.Parse(JsonSerializer.Serialize(request, AxonPushJsonOptions.Default));

        Assert.Equal("planner", doc.RootElement.GetProperty("metadata").GetProperty("gen_ai.agent.name").GetString());
        Assert.False(doc.RootElement.TryGetProperty("agentName", out _));
    }

    [Fact]
    public void Omits_Null_Optional_Fields()
    {
        var request = new PublishRequest
        {
            Identifier = "id",
            Payload = new Dictionary<string, object?>(),
            ChannelId = "ch",
        };

        var json = JsonSerializer.Serialize(request, AxonPushJsonOptions.Default);

        using var doc = JsonDocument.Parse(json);
        var root = doc.RootElement;

        Assert.False(root.TryGetProperty("traceId", out _));
        Assert.False(root.TryGetProperty("spanId", out _));
        Assert.False(root.TryGetProperty("environment", out _));
        Assert.False(root.TryGetProperty("parentEventId", out _));
        Assert.False(root.TryGetProperty("metadata", out _));
    }
}
