"""Validate generic KNX IR device definitions against the YAML core contract."""

from __future__ import annotations

import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml


class ConfigurationError(ValueError):
    """Raised when framework configuration violates the public contract."""


def load_yaml(path: Path) -> Any:
    """Load a YAML document from disk."""
    with path.open(encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def validate_device(device: Mapping[str, Any], schema: Mapping[str, Any]) -> None:
    """Validate the portable subset used by the generic device schema."""
    errors: list[str] = []
    required = schema.get("required", [])
    properties = schema.get("properties", {})

    for field in required:
        if field not in device:
            errors.append(f"missing required field '{field}'")

    if schema.get("additional_properties") is False:
        unknown = sorted(set(device) - set(properties))
        if unknown:
            errors.append(f"unknown fields: {', '.join(unknown)}")

    for field, rules in properties.items():
        if field not in device:
            continue
        value = device[field]
        expected = rules.get("type")
        if expected == "string" and not isinstance(value, str):
            errors.append(f"field '{field}' must be a string")
        elif expected == "array" and not isinstance(value, list):
            errors.append(f"field '{field}' must be an array")
        elif expected == "object" and not isinstance(value, Mapping):
            errors.append(f"field '{field}' must be an object")
        if isinstance(value, str) and len(value) < rules.get("min_length", 0):
            errors.append(f"field '{field}' must not be empty")
        if isinstance(value, list) and len(value) < rules.get("min_items", 0):
            errors.append(f"field '{field}' must contain at least one item")
        if isinstance(value, Mapping) and len(value) < rules.get("min_properties", 0):
            errors.append(f"field '{field}' must contain at least one property")
        pattern = rules.get("pattern")
        if isinstance(value, str) and pattern and re.fullmatch(pattern, value) is None:
            errors.append(f"field '{field}' does not match {pattern}")

    transport = device.get("transport")
    if isinstance(transport, Mapping):
        for field in properties["transport"].get("required", []):
            if field not in transport:
                errors.append(f"transport is missing required field '{field}'")
        dispatcher = transport.get("dispatcher")
        if dispatcher is not None and not str(dispatcher).startswith("script."):
            errors.append("transport dispatcher must be a script entity ID")

    capabilities = device.get("capabilities")
    if isinstance(capabilities, list) and len(capabilities) != len(set(capabilities)):
        errors.append("capabilities must be unique")
    if isinstance(capabilities, list):
        item_pattern = properties["capabilities"]["items"].get("pattern")
        invalid = [
            item
            for item in capabilities
            if not isinstance(item, str)
            or (item_pattern and re.fullmatch(item_pattern, item) is None)
        ]
        if invalid:
            errors.append("capabilities contain invalid names")

    commands = device.get("commands")
    if isinstance(commands, Mapping):
        invalid_commands = [
            name
            for name, payload in commands.items()
            if not isinstance(name, str) or not isinstance(payload, str) or not payload
        ]
        if invalid_commands:
            errors.append("commands must map names to non-empty string payloads")

    if errors:
        raise ConfigurationError("Invalid device configuration: " + "; ".join(errors))


def validate_file(device_path: Path, schema_path: Path) -> None:
    """Load and validate a device definition file."""
    device_document = load_yaml(device_path)
    schema = load_yaml(schema_path)
    device = device_document.get("device", device_document)
    if not isinstance(device, Mapping):
        raise ConfigurationError("Device definition must be a mapping")
    validate_device(device, schema)
