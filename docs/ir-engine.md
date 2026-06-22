# IR engine

The IR engine is a device-agnostic dispatch pipeline described by `framework/engines/ir_engine.yaml` and exposed to Home Assistant by `script.knx_ir_execute`.

## Inputs

- `device`: a mapping conforming to the generic device model.
- `command`: a command key declared in `device.commands`.
- `retries`: an optional bounded attempt count from one to five.

The engine resolves the command payload and transport dispatcher from the device definition. It rejects missing commands and dispatchers outside the `script` domain. It never branches on a device family, manufacturer, or model.

## Dispatch flow

1. Validate the generic device and command.
2. Resolve the transport dispatcher and transport settings.
3. Log a structured dispatch message.
4. invoke the transport script with normalized variables.
5. Emit `knx_ir.command_dispatched` for state synchronization and telemetry.

Retry policy belongs to the engine and is passed to the transport as a bounded `retry_attempts` value. Transports decide how to repeat safely for their I/O API; the generic script never blindly sends a successful IR command multiple times. Payload translation and hardware access belong to the transport. This split allows future MQTT, ESPHome, Broadlink, Zigbee, or Matter transports without modifying core command resolution.

## Errors

Machine-stable error keys and human-readable messages are defined under `engine.errors`. Configuration errors identify the field or dependency that failed. Hardware implementations must preserve the command and device context while redacting secrets.
