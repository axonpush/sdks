using System.Net;
using System.Text.Json;

namespace AxonPush;

/// <summary>One per-field problem the API reported, such as <c>body.name</c>.</summary>
public sealed record AxonPushFieldError(string Message, string? Location);

/// <summary>
/// Thrown when an AxonPush API call fails and the client is configured with
/// <see cref="AxonPushOptions.FailOpen"/> set to <c>false</c>.
/// </summary>
public class AxonPushException : Exception
{
    public AxonPushException(string message) : base(message) { }

    public AxonPushException(string message, Exception innerException) : base(message, innerException) { }

    public HttpStatusCode? StatusCode { get; init; }

    public string? ResponseBody { get; init; }

    /// <summary>The API's explanation of this failure, from the problem-details <c>detail</c>.</summary>
    public string? Detail { get; init; }

    /// <summary>Per-field problems, empty when the API reported none.</summary>
    public IReadOnlyList<AxonPushFieldError> Errors { get; init; } = [];

    internal static AxonPushException FromResponse(string prefix, HttpStatusCode status, string? reason, string? body)
    {
        var (detail, errors) = ParseProblem(body);
        var message = $"{prefix} failed with {(int)status} {reason}.";
        if (!string.IsNullOrWhiteSpace(detail)) message += $" {detail}";
        if (errors.Count > 0)
        {
            message += (string.IsNullOrWhiteSpace(detail) ? " " : ": ")
                + string.Join("; ", errors.Select(e => e.Location is null ? e.Message : $"{e.Location}: {e.Message}"));
        }
        return new AxonPushException(message) { StatusCode = status, ResponseBody = body, Detail = detail, Errors = errors };
    }

    private static (string? Detail, IReadOnlyList<AxonPushFieldError> Errors) ParseProblem(string? body)
    {
        if (string.IsNullOrWhiteSpace(body)) return (null, []);
        try
        {
            using var doc = JsonDocument.Parse(body);
            var root = doc.RootElement;
            if (root.ValueKind != JsonValueKind.Object) return (null, []);
            string? detail = null;
            foreach (var name in new[] { "message", "detail", "error", "title" })
            {
                if (root.TryGetProperty(name, out var v) && v.ValueKind == JsonValueKind.String && v.GetString() is { Length: > 0 } s)
                {
                    detail = s;
                    break;
                }
            }
            var errors = new List<AxonPushFieldError>();
            if (root.TryGetProperty("errors", out var list) && list.ValueKind == JsonValueKind.Array)
            {
                foreach (var item in list.EnumerateArray())
                {
                    if (item.ValueKind != JsonValueKind.Object || !item.TryGetProperty("message", out var m) || m.ValueKind != JsonValueKind.String) continue;
                    string? location = null;
                    if (item.TryGetProperty("location", out var l) && l.ValueKind == JsonValueKind.String) location = l.GetString();
                    else if (item.TryGetProperty("field", out var f) && f.ValueKind == JsonValueKind.String) location = f.GetString();
                    errors.Add(new AxonPushFieldError(m.GetString()!, string.IsNullOrEmpty(location) ? null : location));
                }
            }
            return (detail, errors);
        }
        catch (JsonException)
        {
            return (null, []);
        }
    }
}
