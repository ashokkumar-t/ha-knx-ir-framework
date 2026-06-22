# Home Assistant KNX IR Framework

[![CI](https://github.com/ashokkumar-t/ha-knx-ir-framework/actions/workflows/ci.yml/badge.svg)](https://github.com/ashokkumar-t/ha-knx-ir-framework/actions/workflows/ci.yml)
[![CodeQL](https://github.com/ashokkumar-t/ha-knx-ir-framework/actions/workflows/codeql.yml/badge.svg)](https://github.com/ashokkumar-t/ha-knx-ir-framework/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A Home Assistant custom integration framework for translating KNX events into infrared commands. The project is at its repository-foundation stage; runtime device support will arrive in later sprints.

## Goals

- Keep Home Assistant, KNX transport, and IR hardware concerns independently testable.
- Model commands and mappings without coupling them to a particular IR controller.
- Make new device profiles and transport adapters straightforward to add.
- Ship changes through repeatable quality and security checks.

## Repository layout

```text
custom_components/knx_ir_framework/
  application/      Use cases and orchestration
  domain/           Transport-independent models and contracts
  infrastructure/   KNX, IR, and persistence adapters
  manifest.json     Home Assistant integration metadata
framework/          Reusable YAML core, engines, transports, and utilities
examples/           Portable device definitions and package composition
docs/               Architecture and development guidance
tests/              Automated tests mirroring the integration layers
```

See [Architecture](docs/architecture.md) for dependency rules and [Development](docs/development.md) for local setup.

## Status

Sprint 2 provides the `v0.2.0-alpha` device-agnostic core, including command dispatch, transport and helper contracts, validation, logging, templates, scripts, examples, and tests. It remains an alpha release and is not yet recommended for production installations.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a change. By participating, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md). Please report vulnerabilities using the process in [SECURITY.md](SECURITY.md).

## License

Licensed under the [MIT License](LICENSE).
