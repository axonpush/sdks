using System.Collections;
using System.Text.RegularExpressions;

namespace AxonPush.Otel.Internal;

/// <summary>
/// Client-side credential masking. Telemetry is sent in full, as given; only credentials
/// become <c>[REDACTED]</c>, mirroring the server's <c>MaskCredentials</c>.
/// </summary>
internal static partial class TelemetryRedactor
{
    internal const string Replacement = "[REDACTED]";

    [GeneratedRegex(
        @"(^|\.)(authorization|proxy-authorization|cookie|set-cookie|password|passwd|secret|client[-_.]?secret|api[-_.]?key|access[-_.]?key|access[-_.]?token|refresh[-_.]?token|session[-_.]?token|private[-_.]?key)$",
        RegexOptions.IgnoreCase | RegexOptions.CultureInvariant)]
    private static partial Regex SecretKey();

    [GeneratedRegex(@"\bBearer\s+[^\s""'<>]+", RegexOptions.IgnoreCase | RegexOptions.CultureInvariant)]
    private static partial Regex BearerToken();

    [GeneratedRegex(@"\bBearer(?:%20|%2520)+[^\s""'<>&%]+", RegexOptions.IgnoreCase | RegexOptions.CultureInvariant)]
    private static partial Regex EncodedBearerToken();

    [GeneratedRegex(@"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+", RegexOptions.CultureInvariant)]
    private static partial Regex Jwt();

    [GeneratedRegex(@"\.eJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{20,}", RegexOptions.CultureInvariant)]
    private static partial Regex SignedCookie();

    [GeneratedRegex(@"\bak_[A-Za-z0-9_-]{16,}", RegexOptions.CultureInvariant)]
    private static partial Regex ApiKey();

    [GeneratedRegex(
        @"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----.*?-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        RegexOptions.Singleline | RegexOptions.CultureInvariant)]
    private static partial Regex PrivateKey();

    [GeneratedRegex(
        @"((?:[?&;]|%3F|%26|%253F|%2526)([A-Za-z0-9_.\-\[\]]+)(?:=|%3D|%253D))([^&#;\s""'<>]+)",
        RegexOptions.IgnoreCase | RegexOptions.CultureInvariant)]
    private static partial Regex QueryParam();

    [GeneratedRegex(@"[-_.\[\]]+", RegexOptions.CultureInvariant)]
    private static partial Regex ParamSeparators();

    private static readonly HashSet<string> SecretParamParts = new(StringComparer.Ordinal)
    {
        "token", "secret", "password", "passwd", "pwd", "pass", "passcode",
        "signature", "sig", "credential", "credentials", "session", "sessionid", "sid",
        "auth", "authorization", "apikey", "key", "code", "jwt", "otp",
    };

    private static readonly string[] SecretParamWords =
    [
        "token", "secret", "passw", "signature", "credential", "apikey", "accesskey", "privatekey", "sessionid", "authorization",
    ];

    private static readonly Func<Regex>[] CredentialPatterns =
    [
        BearerToken, EncodedBearerToken, Jwt, SignedCookie, ApiKey, PrivateKey,
    ];

    /// <summary>Return a recursively copied value with credentials masked and everything else unchanged.</summary>
    public static object? Redact(object? value, IReadOnlyCollection<string>? redactKeys = null)
    {
        var configured = new HashSet<string>(
            (redactKeys ?? []).Select(k => k.ToLowerInvariant()),
            StringComparer.Ordinal);
        return Visit(value, configured);
    }

    internal static bool IsSecretKey(string key) => SecretKey().IsMatch(key);

    internal static string MaskString(string value)
    {
        var next = value;
        foreach (var pattern in CredentialPatterns)
        {
            next = pattern().Replace(next, Replacement);
        }
        return QueryParam().Replace(next, m =>
            IsSecretParam(m.Groups[2].Value) ? m.Groups[1].Value + Replacement : m.Value);
    }

    private static bool IsSecretParam(string name)
    {
        name = name.ToLowerInvariant();
        foreach (var part in ParamSeparators().Split(name))
        {
            if (SecretParamParts.Contains(part))
            {
                return true;
            }
        }
        var joined = ParamSeparators().Replace(name, string.Empty);
        return SecretParamWords.Any(word => joined.Contains(word, StringComparison.Ordinal));
    }

    private static object? Visit(object? current, HashSet<string> configured)
    {
        switch (current)
        {
            case string text:
                return MaskString(text);
            case IDictionary<string, object?> map:
                {
                    var output = new Dictionary<string, object?>(map.Count, StringComparer.Ordinal);
                    foreach (var (key, child) in map)
                    {
                        output[key] = IsSecretKey(key) || configured.Contains(key.ToLowerInvariant())
                            ? Replacement
                            : Visit(child, configured);
                    }
                    return output;
                }
            case IEnumerable enumerable:
                {
                    var list = new List<object?>();
                    foreach (var item in enumerable)
                    {
                        list.Add(Visit(item, configured));
                    }
                    return list;
                }
            default:
                return current;
        }
    }
}
