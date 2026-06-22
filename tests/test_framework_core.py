"""Contract tests for the reusable YAML core framework."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from framework.utils.validate_config import ConfigurationError, validate_device

ROOT = Path(__file__).parents[1]
FRAMEWORK = ROOT / "framework"
EXAMPLE = ROOT / "examples" / "devices" / "media_room_display.yaml"


def load_yaml(path: Path) -> object:
    """Load one YAML fixture."""
    return yaml.safe_load(path.read_text(encoding="utf-8"))


class HomeAssistantLoader(yaml.SafeLoader):
    """Safe YAML loader that preserves Home Assistant include paths as strings."""


HomeAssistantLoader.add_constructor(
    "!include", lambda loader, node: loader.construct_scalar(node)
)


def test_every_framework_yaml_document_parses() -> None:
    """All framework documents use valid YAML and contain data."""
    paths = sorted(FRAMEWORK.rglob("*.yaml"))
    assert paths
    for path in paths:
        assert load_yaml(path) is not None, path


def test_every_example_yaml_document_parses() -> None:
    """Sample configurations remain syntactically valid Home Assistant YAML."""
    paths = sorted((ROOT / "examples").rglob("*.yaml"))
    assert paths
    for path in paths:
        document = yaml.load(
            path.read_text(encoding="utf-8"), Loader=HomeAssistantLoader
        )
        assert document is not None, path


def test_example_conforms_to_generic_device_model() -> None:
    """The sample demonstrates a valid data-only device module."""
    schema = load_yaml(FRAMEWORK / "common" / "device_model.yaml")
    document = load_yaml(EXAMPLE)

    validate_device(document["device"], schema)


def test_invalid_device_reports_actionable_errors() -> None:
    """Configuration errors identify every broken contract field."""
    schema = load_yaml(FRAMEWORK / "common" / "device_model.yaml")

    with pytest.raises(ConfigurationError) as error:
        validate_device(
            {
                "id": "Invalid ID",
                "name": "Broken",
                "room": "Lab",
                "transport": {"type": "test", "dispatcher": "remote.test"},
                "capabilities": ["power", "power"],
                "commands": {"power": "POWER"},
            },
            schema,
        )

    message = str(error.value)
    assert "does not match" in message
    assert "must be a script entity ID" in message
    assert "capabilities must be unique" in message


def test_engine_is_transport_and_device_family_agnostic() -> None:
    """Core dispatch policy contains no vendor or device-family branches."""
    engine = (FRAMEWORK / "engines" / "ir_engine.yaml").read_text(encoding="utf-8")
    forbidden = ("global_cache", "broadlink", "television", "projector", "avr")

    assert all(term not in engine.lower() for term in forbidden)
    assert "dispatch_transport" in engine


def test_transport_implements_stable_contract() -> None:
    """The initial transport accepts the normalized engine payload."""
    contract = load_yaml(FRAMEWORK / "transports" / "transport_contract.yaml")
    transport = load_yaml(FRAMEWORK / "transports" / "global_cache_itach.yaml")
    script = transport["knx_ir_transport_global_cache"]

    assert set(contract["contract"]["input"]["required"]) <= set(script["fields"])
    assert contract["contract"]["rules"]["knows_device_family"] is False


def test_generic_scripts_have_no_hardcoded_entity_ids() -> None:
    """Installation-specific IDs enter only through device definitions."""
    scripts = (FRAMEWORK / "scripts" / "ir_commands.yaml").read_text(encoding="utf-8")

    assert "remote." not in scripts
    assert "input_boolean." not in scripts
    assert "input_number." not in scripts


def test_all_required_generic_operations_are_available() -> None:
    """One parameterized operation script covers the reusable action set."""
    scripts = load_yaml(FRAMEWORK / "scripts" / "ir_commands.yaml")
    options = scripts["knx_ir_apply_operation"]["fields"]["operation"]["selector"]
    options = options["select"]["options"]

    assert options == ["power", "toggle", "increase", "decrease", "set_value"]
