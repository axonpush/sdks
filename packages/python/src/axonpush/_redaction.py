"""Client-side credential masking for telemetry.

Telemetry is sent in full, as given. The only change made on the way out is
masking credentials, using the same rules as the axonpush server: secret-named
keys, credentials found in free text and the values of secret-looking query
parameters become ``[REDACTED]``.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from typing import Any

REDACTED = "[REDACTED]"

_SECRET_KEY = re.compile(
    r"(^|\.)(authorization|proxy-authorization|cookie|set-cookie|password|passwd|secret|"
    r"client[-_.]?secret|api[-_.]?key|access[-_.]?key|access[-_.]?token|refresh[-_.]?token|"
    r"session[-_.]?token|private[-_.]?key)$",
    re.IGNORECASE,
)
_CREDENTIAL_PATTERNS = (
    re.compile(r"\bBearer\s+[^\s\"'<>]+", re.IGNORECASE),
    re.compile(r"\bBearer(?:%20|%2520)+[^\s\"'<>&%]+", re.IGNORECASE),
    re.compile(r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"),
    re.compile(r"\.eJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bak_[A-Za-z0-9_-]{16,}"),
    re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----.*?"
        r"-----END (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        re.DOTALL,
    ),
)
_QUERY_PARAM = re.compile(
    r"((?:[?&;]|%3F|%26|%253F|%2526)([A-Za-z0-9_.\-\[\]]+)(?:=|%3D|%253D))([^&#;\s\"'<>]+)",
    re.IGNORECASE,
)
_SECRET_PARAM_PARTS = frozenset(
    {
        "token", "secret", "password", "passwd", "pwd", "pass", "passcode", "signature", "sig",
        "credential", "credentials", "session", "sessionid", "sid", "auth", "authorization",
        "apikey", "key", "code", "jwt", "otp",
    }
)  # fmt: skip
_SECRET_PARAM_WORDS = (
    "token", "secret", "passw", "signature", "credential", "apikey", "accesskey", "privatekey",
    "sessionid", "authorization",
)  # fmt: skip
_PARAM_SEPARATORS = re.compile(r"[-_.\[\]]+")


def _secret_param(name: str) -> bool:
    name = name.lower()
    if any(part in _SECRET_PARAM_PARTS for part in _PARAM_SEPARATORS.split(name)):
        return True
    joined = _PARAM_SEPARATORS.sub("", name)
    return any(word in joined for word in _SECRET_PARAM_WORDS)


def _mask_query(match: re.Match[str]) -> str:
    return match.group(1) + REDACTED if _secret_param(match.group(2)) else match.group(0)


def mask_text(value: str) -> str:
    """Mask credentials embedded in free text, leaving everything else as is."""
    for pattern in _CREDENTIAL_PATTERNS:
        value = pattern.sub(REDACTED, value)
    return _QUERY_PARAM.sub(_mask_query, value)


def is_secret_key(key: str) -> bool:
    return bool(_SECRET_KEY.search(key))


def mask_credentials(value: Any, extra_keys: Iterable[str] = ()) -> Any:
    """Return a recursively copied value with credentials masked.

    ``extra_keys`` names further keys to mask, matched case-insensitively.
    """
    extra = {key.casefold() for key in extra_keys}

    def visit(current: Any) -> Any:
        if isinstance(current, str):
            return mask_text(current)
        if isinstance(current, (list, tuple)):
            return [visit(item) for item in current]
        if isinstance(current, dict):
            output: dict[Any, Any] = {}
            for key, child in current.items():
                text = str(key)
                masked = is_secret_key(text) or text.casefold() in extra
                output[key] = REDACTED if masked else visit(child)
            return output
        return current

    return visit(value)


__all__ = ["REDACTED", "is_secret_key", "mask_credentials", "mask_text"]
