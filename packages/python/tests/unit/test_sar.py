import base64
import json
from pathlib import Path

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from axonpush.sar import (
    ACTION_MAX_LIFETIME,
    ActionEnvelope,
    action_digest,
    action_headers,
    action_key_id,
    action_signature_base,
    sign_action_envelope,
    verify_action_envelope,
)

FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures" / "sar-action-v1.json").read_text(encoding="utf-8")
)


def test_key_id_matches_fixture():
    assert action_key_id(FIXTURE["publicKeyX"]) == FIXTURE["keyId"]


@pytest.mark.parametrize("vector", FIXTURE["cases"], ids=[c["name"] for c in FIXTURE["cases"]])
def test_vector_signs_and_verifies(vector):
    envelope = sign_action_envelope(
        FIXTURE["privateKeySeedHex"],
        method=vector["method"],
        target_uri=vector["targetUri"],
        body=vector["body"],
        agent_id=vector["agentId"],
        run_id=vector["runId"],
        created=vector["created"],
        lifetime=vector["expires"] - vector["created"],
        nonce=base64.urlsafe_b64decode(vector["nonce"] + "=" * (-len(vector["nonce"]) % 4)),
    )
    assert envelope.method == vector["method"]
    assert envelope.target_uri == vector["targetUri"]
    assert envelope.content_digest == vector["headers"]["content-digest"]
    assert envelope.signature_input == vector["headers"]["signature-input"]
    assert envelope.signature == vector["headers"]["signature"]
    assert action_headers(envelope) == vector["headers"]
    assert action_digest(vector["body"]) == vector["headers"]["content-digest"]
    base, params = action_signature_base(envelope)
    assert base == vector["signatureBase"]
    assert params.created == vector["created"]
    assert params.expires == vector["expires"]
    result = verify_action_envelope(
        envelope,
        body=vector["body"],
        public_key=FIXTURE["publicKeyX"],
        now=vector["created"] + 1,
    )
    assert result.ok is True
    assert result.params is not None
    assert result.params.key_id == FIXTURE["keyId"]
    assert result.params.created == vector["created"]


@pytest.mark.parametrize("vector", FIXTURE["invalid"], ids=[c["name"] for c in FIXTURE["invalid"]])
def test_invalid_vectors_report_exact_reason(vector):
    result = verify_action_envelope(
        vector["envelope"],
        body=vector["body"],
        public_key=FIXTURE["publicKeyX"],
        now=vector["now"],
    )
    assert result.ok is False
    assert result.reason == vector["reason"]


def test_signing_rejects_inputs_outside_profile_bounds():
    common = dict(
        method="POST",
        target_uri="https://api.axonpush.xyz/event",
        body="",
        agent_id="agent",
        run_id="run",
        created=1_797_638_400,
    )
    with pytest.raises(ValueError):
        sign_action_envelope(FIXTURE["privateKeySeedHex"], **{**common, "method": "GET"})
    with pytest.raises(ValueError):
        sign_action_envelope(
            FIXTURE["privateKeySeedHex"], **{**common, "lifetime": ACTION_MAX_LIFETIME + 1}
        )
    with pytest.raises(ValueError):
        sign_action_envelope(FIXTURE["privateKeySeedHex"], **{**common, "nonce": b"\x01" * 15})
    with pytest.raises(ValueError):
        sign_action_envelope(FIXTURE["privateKeySeedHex"], **{**common, "created": -1})


def test_verify_accepts_private_key_and_dict_envelope():
    vector = FIXTURE["cases"][0]
    envelope = ActionEnvelope(
        method=vector["method"],
        target_uri=vector["targetUri"],
        content_digest=vector["headers"]["content-digest"],
        agent_id=vector["headers"]["x-agent-id"],
        run_id=vector["headers"]["x-agent-run-id"],
        signature_input=vector["headers"]["signature-input"],
        signature=vector["headers"]["signature"],
    )
    result = verify_action_envelope(
        envelope,
        body=vector["body"].encode(),
        public_key=Ed25519PrivateKey.from_private_bytes(
            bytes.fromhex(FIXTURE["privateKeySeedHex"])
        ),
        now=vector["created"],
    )
    assert result.ok is True
