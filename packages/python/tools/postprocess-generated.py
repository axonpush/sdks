"""Adjust the openapi-python-client output. Runs as a post hook of tools/openapi-config.yaml.

1. ``models/__init__.py`` resolves models on first use. The generated file imports
   every model, which costs seconds and tens of megabytes for a handful of calls.
2. Every 2xx answer is parsed as the documented success model, so a server or
   proxy answering 202 where the contract says 200 is not read as an error.
3. A success answer without a body parses to ``None``.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LAZY_LOADER = """

def __getattr__(name: str) -> Any:
    module = _MODULES.get(name)
    if module is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = getattr(import_module(f".{module}", __name__), name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted({*globals(), *_MODULES})
"""


def lazy_models(init: Path) -> None:
    imports = re.findall(r"^from \.(\w+) import (\w+)$", init.read_text(), re.MULTILINE)
    source = init.read_text()
    joined = re.findall(r"^from \.(\w+) import \(\n\s+(\w+),\n\)$", source, re.MULTILINE)
    models = sorted((name, module) for module, name in [*imports, *joined])
    exported = re.findall(r'^    "(\w+)",$', source, re.MULTILINE)
    if sorted(exported) != [name for name, _ in models]:
        raise SystemExit("models/__init__.py no longer has the expected shape")
    lines = [
        '"""Contains all the data models used in inputs/outputs"""',
        "",
        "from importlib import import_module",
        "from typing import TYPE_CHECKING, Any",
        "",
        "if TYPE_CHECKING:",
        *(
            f"    from .{module} import {name}"
            for module, name in sorted((m, n) for n, m in models)
        ),
        "",
        "_MODULES = {",
        *(f'    "{name}": "{module}",' for name, module in models),
        "}",
        LAZY_LOADER,
        "__all__ = (",
        *(f'    "{name}",' for name, _ in models),
        ")",
        "",
    ]
    init.write_text("\n".join(lines))


def accept_any_success(operation: Path) -> None:
    source = operation.read_text()
    statuses = re.findall(r"if response\.status_code == (2\d\d):", source)
    if not statuses:
        return
    if len(statuses) > 1:
        raise SystemExit(f"{operation}: several success codes need separate parsing")
    source = source.replace(f"if response.status_code == {statuses[0]}:", "if response.is_success:")
    parse = "parsed=_parse_response(client=client, response=response),"
    if source.count(parse) != 1:
        raise SystemExit(f"{operation}: _build_response no longer has the expected shape")
    source = source.replace(
        parse,
        "parsed=None if response.is_success and not response.content "
        "else _parse_response(client=client, response=response),",
    )
    operation.write_text(source)


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    lazy_models(root / "models" / "__init__.py")
    for operation in sorted((root / "api").glob("*/*.py")):
        if operation.name != "__init__.py":
            accept_any_success(operation)


if __name__ == "__main__":
    main()
