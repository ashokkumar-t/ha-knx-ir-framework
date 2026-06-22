# Validation examples

## Missing field

Input:

```yaml
device:
  id: display
```

Result includes each missing required field, for example `missing required field 'transport'`.

## Invalid dispatcher

Input:

```yaml
transport:
  type: global_cache_itach
  dispatcher: remote.media_room_ir
```

Result: `transport dispatcher must be a script entity ID`.

## Duplicate capability

Input:

```yaml
capabilities: [power, power]
```

Result: `capabilities must be unique`.

See `examples/devices/media_room_display.yaml` for a complete valid definition.
