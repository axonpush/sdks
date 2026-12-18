"""SAR-Action-v1: Ed25519 signatures over state-changing agent requests."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import time
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

ACTION_PROFILE = "sar-action-v1"
ACTION_MAX_LIFETIME = 60
ACTION_SKEW = 5

_COMPONENTS = '("@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id")'
_SIGNATURE_INPUT = re.compile(
    r'sar=\("@method" "@target-uri" "content-digest" "x-agent-id" "x-agent-run-id"\);'
    r"created=([0-9]{1,15});expires=([0-9]{1,15});"
    r'keyid="([A-Za-z0-9_-]{43})";alg="ed25519";'
    r'nonce="([A-Za-z0-9_-]{22,43})";tag="sar-action-v1"'
)
_SIGNATURE = re.compile(r"sar=:([A-Za-z0-9+/]{86}==):")
_DIGEST = re.compile(r"sha-256=:([A-Za-z0-9+/]{43}=):")
_IDENTIFIER = re.compile(r"[\x21-\x7e]{1,256}")
_METHODS = frozenset({"POST", "PUT", "PATCH", "DELETE"})


@dataclass(frozen=True)
class ActionParams:
    created: int
    expires: int
    key_id: str
    nonce: str


@dataclass(frozen=True)
class ActionEnvelope:
    method: str
    target_uri: str
    content_digest: str
    agent_id: str
    run_id: str
    signature_input: str
    signature: str

    @classmethod
    def from_mapping(cls, value: ActionEnvelope | Mapping[str, Any]) -> ActionEnvelope:
        if isinstance(value, ActionEnvelope):
            return value
        return cls(
            method=str(value.get("method", "")),
            target_uri=str(value.get("targetUri", "")),
            content_digest=str(value.get("contentDigest", "")),
            agent_id=str(value.get("agentId", "")),
            run_id=str(value.get("runId", "")),
            signature_input=str(value.get("signatureInput", "")),
            signature=str(value.get("signature", "")),
        )


@dataclass(frozen=True)
class ActionVerification:
    ok: bool
    params: ActionParams | None = None
    reason: str | None = None


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _unb64url(text: str) -> bytes:
    padding = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(text + padding)


def _body_bytes(body: bytes | bytearray | memoryview | str) -> bytes:
    if isinstance(body, str):
        return body.encode("utf-8")
    return bytes(body)


def action_digest(body: bytes | bytearray | memoryview | str) -> str:
    """Content-Digest header value for the transmitted body bytes."""
    return (
        "sha-256=:"
        + base64.b64encode(hashlib.sha256(_body_bytes(body)).digest()).decode("ascii")
        + ":"
    )


def _raw_public(key: Ed25519PublicKey | Ed25519PrivateKey | bytes | str) -> bytes:
    if isinstance(key, str):
        text = key.strip()
        if re.fullmatch(r"[0-9a-fA-F]{64}", text):
            return _raw_public(bytes.fromhex(text))
        if text.startswith("-----BEGIN"):
            loaded = serialization.load_pem_public_key(text.encode("ascii"))
            if not isinstance(loaded, Ed25519PublicKey):
                raise ValueError("An Ed25519 public key is required")
            return loaded.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
        raw = _unb64url(text)
        if len(raw) != 32 or _b64url(raw) != text:
            raise ValueError("An Ed25519 public key is required")
        return raw
    if isinstance(key, (bytes, bytearray, memoryview)):
        raw = bytes(key)
        if len(raw) != 32:
            raise ValueError("An Ed25519 public key must be 32 bytes")
        return raw
    if isinstance(key, Ed25519PrivateKey):
        return _raw_public(key.public_key())
    if isinstance(key, Ed25519PublicKey):
        return key.public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    raise ValueError("An Ed25519 public key is required")


def _public_key(key: Ed25519PublicKey | Ed25519PrivateKey | bytes | str) -> Ed25519PublicKey:
    if isinstance(key, Ed25519PublicKey):
        return key
    if isinstance(key, Ed25519PrivateKey):
        return key.public_key()
    return Ed25519PublicKey.from_public_bytes(_raw_public(key))


def _private_key(
    key: Ed25519PrivateKey | bytes | bytearray | memoryview | str,
) -> Ed25519PrivateKey:
    if isinstance(key, Ed25519PrivateKey):
        return key
    if isinstance(key, str):
        text = key.strip()
        if re.fullmatch(r"[0-9a-fA-F]{64}", text):
            return Ed25519PrivateKey.from_private_bytes(bytes.fromhex(text))
        if text.startswith("-----BEGIN"):
            loaded = serialization.load_pem_private_key(text.encode("ascii"), password=None)
            if not isinstance(loaded, Ed25519PrivateKey):
                raise ValueError("An Ed25519 private key is required")
            return loaded
        raw = _unb64url(text)
        if len(raw) == 32 and _b64url(raw) == text:
            return Ed25519PrivateKey.from_private_bytes(raw)
        raise ValueError("An Ed25519 private key must be a 32-byte seed")
    if isinstance(key, (bytes, bytearray, memoryview)):
        raw = bytes(key)
        if len(raw) == 32:
            return Ed25519PrivateKey.from_private_bytes(raw)
        if len(raw) == 64:
            seed = Ed25519PrivateKey.from_private_bytes(raw[:32])
            if _raw_public(seed.public_key()) == raw[32:]:
                return seed
        raise ValueError("An Ed25519 private key must be a 32-byte seed")
    raise ValueError("An Ed25519 private key is required")


def action_key_id(public_key: Ed25519PublicKey | Ed25519PrivateKey | bytes | str) -> str:
    """Base64url RFC 7638 JWK thumbprint of an Ed25519 public key."""
    x = _b64url(_raw_public(public_key))
    thumbprint = json.dumps(
        {"crv": "Ed25519", "kty": "OKP", "x": x},
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return _b64url(hashlib.sha256(thumbprint).digest())


def _signature_params(created: int, expires: int, key_id: str, nonce: str) -> str:
    return (
        f'{_COMPONENTS};created={created};expires={expires};keyid="{key_id}";'
        f'alg="ed25519";nonce="{nonce}";tag="{ACTION_PROFILE}"'
    )


def _valid_uri(uri: str) -> bool:
    if not 1 <= len(uri) <= 8192:
        return False
    return all(33 <= ord(char) <= 126 for char in uri)


def _envelope_base(
    envelope: ActionEnvelope,
) -> tuple[str, ActionParams] | None:
    if (
        envelope.method not in _METHODS
        or not _valid_uri(envelope.target_uri)
        or _DIGEST.fullmatch(envelope.content_digest) is None
        or _IDENTIFIER.fullmatch(envelope.agent_id) is None
        or _IDENTIFIER.fullmatch(envelope.run_id) is None
    ):
        return None
    match = _SIGNATURE_INPUT.fullmatch(envelope.signature_input)
    if match is None:
        return None
    created = int(match.group(1))
    expires = int(match.group(2))
    key_id = match.group(3)
    nonce = match.group(4)
    try:
        nonce_raw = _unb64url(nonce)
    except Exception:
        return None
    if len(nonce_raw) < 16 or len(nonce_raw) > 32 or _b64url(nonce_raw) != nonce:
        return None
    if expires <= created or expires - created > ACTION_MAX_LIFETIME:
        return None
    params = ActionParams(created=created, expires=expires, key_id=key_id, nonce=nonce)
    base = (
        f'"@method": {envelope.method}\n'
        f'"@target-uri": {envelope.target_uri}\n'
        f'"content-digest": {envelope.content_digest}\n'
        f'"x-agent-id": {envelope.agent_id}\n'
        f'"x-agent-run-id": {envelope.run_id}\n'
        f'"@signature-params": {_signature_params(created, expires, key_id, nonce)}'
    )
    return base, params


def action_signature_base(
    envelope: ActionEnvelope | Mapping[str, Any],
) -> tuple[str, ActionParams]:
    """RFC 9421 signature base for an envelope, after rejecting malformed fields."""
    parsed = _envelope_base(ActionEnvelope.from_mapping(envelope))
    if parsed is None:
        raise ValueError("Malformed SAR-Action-v1 envelope")
    return parsed


def action_headers(envelope: ActionEnvelope | Mapping[str, Any]) -> dict[str, str]:
    """Header values carrying an envelope on an HTTP request."""
    value = ActionEnvelope.from_mapping(envelope)
    return {
        "content-digest": value.content_digest,
        "x-agent-id": value.agent_id,
        "x-agent-run-id": value.run_id,
        "signature-input": value.signature_input,
        "signature": value.signature,
    }


def sign_action_envelope(
    private_key: Ed25519PrivateKey | bytes | bytearray | memoryview | str,
    *,
    method: str,
    target_uri: str,
    body: bytes | bytearray | memoryview | str,
    agent_id: str,
    run_id: str,
    created: int | None = None,
    lifetime: int = ACTION_MAX_LIFETIME,
    nonce: bytes | bytearray | memoryview | None = None,
) -> ActionEnvelope:
    """Build and sign a SAR-Action-v1 envelope for one HTTP request."""
    if created is None:
        created = int(time.time())
    raw_nonce = bytes(nonce) if nonce is not None else os.urandom(24)
    if (
        not isinstance(created, int)
        or isinstance(created, bool)
        or created < 0
        or created > 999_999_999_999_999
        or not isinstance(lifetime, int)
        or isinstance(lifetime, bool)
        or not 1 <= lifetime <= ACTION_MAX_LIFETIME
        or not 16 <= len(raw_nonce) <= 32
    ):
        raise ValueError("Invalid SAR-Action-v1 signing input")
    key = _private_key(private_key)
    key_id = action_key_id(key)
    unsigned = ActionEnvelope(
        method=method,
        target_uri=target_uri,
        content_digest=action_digest(body),
        agent_id=agent_id,
        run_id=run_id,
        signature_input="sar="
        + _signature_params(created, created + lifetime, key_id, _b64url(raw_nonce)),
        signature="",
    )
    parsed = _envelope_base(unsigned)
    if parsed is None:
        raise ValueError("Invalid SAR-Action-v1 signing input")
    base, _ = parsed
    signature = key.sign(base.encode("utf-8"))
    return ActionEnvelope(
        method=unsigned.method,
        target_uri=unsigned.target_uri,
        content_digest=unsigned.content_digest,
        agent_id=unsigned.agent_id,
        run_id=unsigned.run_id,
        signature_input=unsigned.signature_input,
        signature="sar=:" + base64.b64encode(signature).decode("ascii") + ":",
    )


def verify_action_envelope(
    envelope: ActionEnvelope | Mapping[str, Any],
    *,
    body: bytes | bytearray | memoryview | str,
    public_key: Ed25519PublicKey | Ed25519PrivateKey | bytes | str,
    now: int | float | None = None,
) -> ActionVerification:
    """Verify an envelope and body, classifying failures as format, digest, signature or time."""
    value = ActionEnvelope.from_mapping(envelope)
    parsed = _envelope_base(value)
    if value.content_digest != action_digest(body):
        return ActionVerification(ok=False, reason="digest" if parsed is not None else "format")
    if parsed is None:
        return ActionVerification(ok=False, reason="format")
    base, params = parsed
    key = _public_key(public_key)
    if action_key_id(key) != params.key_id:
        return ActionVerification(ok=False, reason="signature")
    match = _SIGNATURE.fullmatch(value.signature)
    if match is None:
        return ActionVerification(ok=False, reason="signature")
    try:
        signature = base64.b64decode(match.group(1), validate=True)
        key.verify(signature, base.encode("utf-8"))
    except (InvalidSignature, ValueError):
        return ActionVerification(ok=False, reason="signature")
    if now is None:
        now = int(time.time())
    if now != 0:
        if params.created > now + ACTION_SKEW or now >= params.expires:
            return ActionVerification(ok=False, reason="time")
    return ActionVerification(ok=True, params=params)


__all__ = [
    "ACTION_MAX_LIFETIME",
    "ACTION_PROFILE",
    "ACTION_SKEW",
    "ActionEnvelope",
    "ActionParams",
    "ActionVerification",
    "action_digest",
    "action_headers",
    "action_key_id",
    "action_signature_base",
    "sign_action_envelope",
    "verify_action_envelope",
]
