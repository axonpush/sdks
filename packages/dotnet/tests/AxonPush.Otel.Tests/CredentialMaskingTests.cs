using System.Text.Json;
using System.Text.Json.Nodes;
using AxonPush.Otel.Internal;
using Xunit;

namespace AxonPush.Otel.Tests;

public class CredentialMaskingTests
{
    private static readonly JsonNode Fixture = LoadFixture();

    private static JsonNode LoadFixture()
    {
        var suffix = Path.Combine("contract", "fixtures", "credential-masking.json");
        var dir = new DirectoryInfo(AppContext.BaseDirectory);
        while (dir is not null && !File.Exists(Path.Combine(dir.FullName, suffix)))
        {
            dir = dir.Parent;
        }
        Assert.NotNull(dir);
        return JsonNode.Parse(File.ReadAllText(Path.Combine(dir.FullName, suffix)))!;
    }

    public static TheoryData<string> MaskedKeys() => Strings("keys", "masked");

    public static TheoryData<string> KeptKeys() => Strings("keys", "kept");

    public static TheoryData<string, string> StringVectors()
    {
        var data = new TheoryData<string, string>();
        foreach (var vector in Fixture["strings"]!.AsArray())
        {
            data.Add(vector!["in"]!.GetValue<string>(), vector["out"]!.GetValue<string>());
        }
        return data;
    }

    private static TheoryData<string> Strings(string group, string name)
    {
        var data = new TheoryData<string>();
        foreach (var key in Fixture[group]![name]!.AsArray())
        {
            data.Add(key!.GetValue<string>());
        }
        return data;
    }

    [Theory]
    [MemberData(nameof(MaskedKeys))]
    public void MasksSecretNamedKeys(string key)
    {
        var output = Assert.IsType<Dictionary<string, object?>>(
            TelemetryRedactor.Redact(new Dictionary<string, object?> { [key] = "value" }));
        Assert.Equal("[REDACTED]", output[key]);
    }

    [Theory]
    [MemberData(nameof(KeptKeys))]
    public void KeepsOrdinaryKeys(string key)
    {
        var output = Assert.IsType<Dictionary<string, object?>>(
            TelemetryRedactor.Redact(new Dictionary<string, object?> { [key] = "value" }));
        Assert.Equal("value", output[key]);
    }

    [Theory]
    [MemberData(nameof(StringVectors))]
    public void MasksCredentialsInFreeText(string input, string expected)
    {
        Assert.Equal(expected, TelemetryRedactor.Redact(input));
    }

    [Fact]
    public void MasksDocumentsAndKeepsContentInFull()
    {
        foreach (var vector in Fixture["documents"]!.AsArray())
        {
            var input = ToClr(vector!["in"]);
            var output = TelemetryRedactor.Redact(input);
            Assert.Equal(vector["out"]!.ToJsonString(), JsonSerializer.Serialize(output));
        }
    }

    [Fact]
    public void NeverTruncates()
    {
        var text = string.Concat(Enumerable.Repeat("😀", 50000));
        var output = Assert.IsType<Dictionary<string, object?>>(
            TelemetryRedactor.Redact(new Dictionary<string, object?> { ["gen_ai.input.messages"] = text }));
        Assert.Equal(text, output["gen_ai.input.messages"]);
    }

    [Fact]
    public void MasksConfiguredKeysCaseInsensitively()
    {
        var output = Assert.IsType<Dictionary<string, object?>>(
            TelemetryRedactor.Redact(new Dictionary<string, object?> { ["Customer-Ref"] = "c1", ["note"] = "n" }, ["customer-ref"]));
        Assert.Equal("[REDACTED]", output["Customer-Ref"]);
        Assert.Equal("n", output["note"]);
    }

    private static object? ToClr(JsonNode? node) => node switch
    {
        null => null,
        JsonObject obj => obj.ToDictionary(p => p.Key, p => ToClr(p.Value)),
        JsonArray arr => arr.Select(ToClr).ToList(),
        JsonValue value => value.GetValueKind() switch
        {
            JsonValueKind.String => value.GetValue<string>(),
            JsonValueKind.True => true,
            JsonValueKind.False => false,
            JsonValueKind.Number => value.GetValue<double>(),
            _ => null,
        },
        _ => null,
    };
}
