# Architecture

## Context

The framework receives events from a KNX installation, resolves them to device-independent commands, and sends the corresponding infrared payload through a configured IR adapter. Home Assistant owns lifecycle and configuration; the framework owns mapping and dispatch behavior.

The YAML framework in `framework/` is the portable public core. The custom integration is its Home Assistant lifecycle boundary; future device modules are data providers and must not copy orchestration logic.

```text
KNX bus -> KNX adapter -> application use case -> domain mapping -> IR adapter -> device
                              ^
                              |
                       Home Assistant lifecycle
```

## Layers

### Domain

`domain/` contains commands, device profiles, mappings, and protocols. It is pure Python and must not import Home Assistant, KNX libraries, or IR vendor SDKs.

### Application

`application/` coordinates use cases such as resolving a KNX event and dispatching an IR command. It may depend on domain contracts, but not concrete infrastructure.

### Infrastructure

`infrastructure/` implements domain contracts for KNX transport, IR transmitters, and mapping persistence. Vendor-specific code stays behind an adapter.

### Home Assistant boundary

The integration package root owns setup, teardown, configuration entry wiring, services, and entity exposure. It translates Home Assistant lifecycle events into application calls.

## Dependency rule

Dependencies point inward:

```text
Home Assistant boundary ─┐
Infrastructure adapters ─┴─> Application ─> Domain
```

The domain never imports from an outer layer. Cross-layer communication uses typed protocols and immutable value objects. Hardware access is asynchronous and must not block Home Assistant's event loop.

## Planned package structure

```text
custom_components/knx_ir_framework/
├── __init__.py
├── manifest.json
├── application/
│   └── __init__.py
├── domain/
│   └── __init__.py
└── infrastructure/
    ├── __init__.py
    ├── ir/
    │   └── __init__.py
    ├── knx/
    │   └── __init__.py
    └── storage/
        └── __init__.py
```

Tests mirror this structure. Contract tests may be shared across adapter implementations.

## Architectural decisions

Significant decisions should be recorded in `docs/decisions/` using the existing template. A decision record is immutable after acceptance; superseding decisions link to the record they replace.

## Device extension contract

A new device family contributes only:

1. A definition conforming to `framework/common/device_model.yaml`.
2. A mapping of stable command names to transport payloads.
3. A list of capabilities used to select an entity profile.

The IR engine resolves and dispatches commands without knowing the device family. The transport dispatcher owns vendor I/O. Helper, logging, retry, and validation behavior remains in the core.
