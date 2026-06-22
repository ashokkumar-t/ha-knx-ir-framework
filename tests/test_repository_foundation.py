"""Smoke tests for repository and integration metadata."""

import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
INTEGRATION = ROOT / "custom_components" / "knx_ir_framework"


def test_manifest_metadata() -> None:
    """The integration manifest contains its stable public identity."""
    manifest_path = INTEGRATION / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest["domain"] == "knx_ir_framework"
    assert manifest["name"] == "KNX IR Framework"
    assert manifest["iot_class"] == "local_push"
    assert manifest["version"] == "0.2.0-alpha"


def test_architecture_packages_exist() -> None:
    """Every foundation-layer package is importable in future sprints."""
    packages = (
        "application",
        "domain",
        "infrastructure",
        "infrastructure/ir",
        "infrastructure/knx",
        "infrastructure/storage",
    )

    for package in packages:
        assert (INTEGRATION / package / "__init__.py").is_file()
