# Helper engine

The helper manager centralizes state helpers used by generated entities and automations. Its portable contract is in `framework/helpers/helper_manager.yaml`.

## Responsibilities

- Validate declarative helper definitions.
- Update helpers through their Home Assistant domain services.
- Rely on Home Assistant restore-state behavior after restart.
- Synchronize state from framework dispatch and state-change events.
- Produce clear errors for missing helpers, invalid IDs, and unsupported domains.

Supported alpha domains are `input_boolean`, `input_number`, `input_select`, and `input_text`. Device definitions may reference helpers, but they do not create or manipulate helpers directly.

Helper creation remains declarative because Home Assistant package configuration is deterministic and reviewable. The manager's `create` operation therefore validates configuration rather than creating runtime entities dynamically.
