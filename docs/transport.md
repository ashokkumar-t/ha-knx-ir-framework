# Transport layer

Transports implement `framework/transports/transport_contract.yaml`. A transport is a Home Assistant script entity accepting `device_id`, `command`, `payload`, and `transport`.

## Contract

A transport must validate its settings, translate the normalized payload, perform I/O asynchronously through Home Assistant, and expose failures. It must not implement engine retries or contain device-family logic.

## Global Cache iTach

`framework/transports/global_cache_itach.yaml` is the initial implementation. It delegates I/O to a configured Home Assistant `remote` entity and supports repeat count and delay settings:

```yaml
transport:
  type: global_cache_itach
  dispatcher: script.knx_ir_transport_global_cache
  settings:
    remote_entity: remote.media_room_ir
    repeats: 1
    delay_secs: 0.4
```

Entity IDs always come from a device definition; the core contains no installation-specific IDs.

## Adding a transport

Create one transport script implementing the contract, document its settings, and add contract tests. Do not alter `ir_engine.yaml` or generic scripts. A need to modify the engine indicates the transport boundary is leaking.
