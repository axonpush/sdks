"""Replay contract/fixtures/credential-masking.json against the Python SDK."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from axonpush._redaction import REDACTED, mask_credentials, mask_text

FIXTURE = json.loads(
    (
        Path(__file__).resolve().parents[4] / "contract" / "fixtures" / "credential-masking.json"
    ).read_text(encoding="utf-8")
)


def test_replacement_matches_the_contract() -> None:
    assert FIXTURE["replacement"] == REDACTED


@pytest.mark.parametrize("key", FIXTURE["keys"]["masked"])
def test_secret_keys_are_masked(key: str) -> None:
    assert mask_credentials({key: "value"}) == {key: REDACTED}


@pytest.mark.parametrize("key", FIXTURE["keys"]["kept"])
def test_ordinary_keys_are_kept(key: str) -> None:
    assert mask_credentials({key: "value"}) == {key: "value"}


@pytest.mark.parametrize("vector", FIXTURE["strings"], ids=lambda v: v["in"][:40])
def test_free_text_vectors(vector: dict[str, str]) -> None:
    assert mask_text(vector["in"]) == vector["out"]


@pytest.mark.parametrize("vector", FIXTURE["documents"])
def test_document_vectors(vector: dict[str, Any]) -> None:
    original = json.loads(json.dumps(vector["in"]))
    assert mask_credentials(vector["in"]) == vector["out"]
    assert vector["in"] == original


def test_long_content_is_never_truncated() -> None:
    long = "界" * 10_000
    value = {
        "gen_ai.input.messages": [{"role": "user", "parts": [{"type": "text", "content": long}]}],
        "gen_ai.tool.call.result": long,
        "note": long,
    }
    assert mask_credentials(value) == value


def test_extra_keys_are_masked_case_insensitively() -> None:
    assert mask_credentials({"Customer_Ref": "c1", "q": "kept"}, ["customer_ref"]) == {
        "Customer_Ref": REDACTED,
        "q": "kept",
    }
