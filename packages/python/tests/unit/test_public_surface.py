"""The package is cheap to import and keeps the names consumers rely on."""

from __future__ import annotations

import importlib
import importlib.util
import subprocess
import sys
import typing

import axonpush
import axonpush.resources
from axonpush._internal.api import models


def _run(code: str) -> str:
    done = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, timeout=60, check=False
    )
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def test_import_loads_nothing_heavy() -> None:
    loaded = _run(
        "import sys, axonpush\n"
        "heavy = ('axonpush._internal', 'axonpush.client', 'pydantic', 'httpx', 'opentelemetry.sdk')\n"
        "print([m for m in sys.modules if m.startswith(heavy)])"
    )
    assert loaded == "[]"


def test_client_loads_only_the_models_it_uses() -> None:
    count = _run(
        "import sys\n"
        "from axonpush import AxonPush\n"
        "AxonPush(api_key='ak_test').events\n"
        "print(sum(m.startswith('axonpush._internal.api.models.') for m in sys.modules))"
    )
    assert int(count) < 40


def test_every_public_name_resolves() -> None:
    for package in (axonpush, axonpush.resources):
        for name in package.__all__:
            assert getattr(package, name) is not None
            assert name in dir(package)


def test_star_import_and_type_hints_resolve() -> None:
    _run("from axonpush import *\nassert AxonPush and Workspaces and __version__")
    assert typing.get_type_hints(axonpush.ObserveParams)


def test_every_generated_model_resolves() -> None:
    for name in models.__all__:
        assert getattr(models, name).__name__ == name


def test_unknown_names_raise_attribute_error() -> None:
    for package in (axonpush, axonpush.resources, models):
        assert not hasattr(package, "NoSuchName")


def test_removed_features_are_gone() -> None:
    client = axonpush.AxonPush(api_key="ak_test")
    for name in ("EvidenceRecorder", "sign_action_envelope", "AuditProduct"):
        assert not hasattr(axonpush, name)
    assert not hasattr(client, "audit_product")
    assert importlib.util.find_spec("axonpush.sar") is None
    assert importlib.util.find_spec("axonpush.evidence") is None


def test_workflow_types_are_public_and_the_private_paths_still_work() -> None:
    private = {
        "axonpush._observe": {"ObserveParams": "ObserveParams"},
        "axonpush._internal.api.models.facts_input_body": {"FactsInputBody": "FactsInputBody"},
        "axonpush._internal.api.models.activate_input_body_1": {
            "ActivateInputBody1": "ActivateWorkflowInputBody"
        },
        "axonpush._internal.api.models.deployment_preview_input_body": {
            "DeploymentPreviewInputBody": "DeploymentPreviewInputBody"
        },
        "axonpush._internal.api.models.register_source_input_body": {
            "RegisterSourceInputBody": "RegisterSourceInputBody"
        },
        "axonpush._internal.api.models.source_input_body": {"SourceInputBody": "SourceInputBody"},
    }
    for path, names in private.items():
        module = importlib.import_module(path)
        for old, public in names.items():
            assert getattr(module, old) is getattr(axonpush, public)
            assert public in axonpush.__all__
    assert callable(importlib.import_module("axonpush.workflow").run)
    assert callable(importlib.import_module("axonpush.exceptions").from_response)
