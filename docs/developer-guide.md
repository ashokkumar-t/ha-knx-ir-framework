# Core framework developer guide

## Design constraints

- Keep device definitions data-only.
- Keep the IR engine unaware of device families and transport vendors.
- Supply entity IDs through configuration; never hardcode installation details.
- Add reusable operations rather than copying scripts.
- Preserve clear error messages and structured logging context.

## Validate a device definition

The validator can be used from Python:

```python
from pathlib import Path

from framework.utils.validate_config import validate_file

validate_file(
    Path("examples/devices/media_room_display.yaml"),
    Path("framework/common/device_model.yaml"),
)
```

## Add a device family

Create a YAML definition with identity, transport, capabilities, and commands. Validate it and select an entity profile. If this requires changing an engine, helper, or generic script, first revisit the abstraction: Sprint 2's extension contract requires device families to be addable without core changes.

## Add a transport

Implement the transport contract as a parameterized script. Add a configuration example and contract tests. Hardware calls must use asynchronous Home Assistant services and must not expose credentials in logs.

## Quality gates

Run `ruff check .`, `ruff format --check .`, and `pytest`. Tests validate every YAML file, sample configuration, architecture boundary, and user-facing error.
