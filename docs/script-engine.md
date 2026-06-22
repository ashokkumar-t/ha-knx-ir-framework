# Script engine

`framework/scripts/ir_commands.yaml` contains two parameterized scripts.

- `knx_ir_execute` validates and dispatches a command through the transport selected by the device definition.
- `knx_ir_apply_operation` maps the common operations `power`, `toggle`, `increase`, `decrease`, and `set_value` to command keys.

Neither script contains entity IDs or device-specific branches. Device modules supply all values at invocation time.

## Example invocation

```yaml
action: script.knx_ir_apply_operation
data:
  device: "{{ device_definition }}"
  operation: increase
```

For a value-bearing command, the operation and value form a command key such as `set_value_hdmi_1`. The device definition owns the mapping from that stable key to an IR payload.

Transport scripts are separate because scripts cannot safely assume that every IR endpoint uses Home Assistant's `remote.send_command` service.
