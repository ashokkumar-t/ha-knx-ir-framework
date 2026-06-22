# Sprint 2 manual test cases

Use a non-production Home Assistant instance and a test IR endpoint. Redact installation-specific data from captured output.

## Valid command dispatch

1. Load the core and Global Cache transport scripts.
2. Supply the example device with a real test `remote` entity.
3. Call `script.knx_ir_execute` with the `power` command.
4. Confirm the remote service receives the mapped payload.
5. Confirm the debug log and `knx_ir.command_dispatched` event include device and command context.

## Unknown command

1. Call the engine with a command absent from `device.commands`.
2. Confirm dispatch stops before transport I/O.
3. Confirm the message identifies the unknown command and device.

## Invalid transport

1. Change `transport.dispatcher` to a non-script entity ID.
2. Confirm validation rejects it with a clear dispatcher error.

## Retry and concurrency

1. Set retries to three and invoke commands for multiple generic devices.
2. Confirm queued engine calls do not overwrite each other's variables.
3. Confirm attempts remain bounded and transports execute independently.

## State restoration

1. Configure a supported helper and update it after dispatch.
2. Restart Home Assistant.
3. Confirm Home Assistant restores the helper and the manager resumes synchronization.
