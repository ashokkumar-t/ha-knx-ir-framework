# Core framework

This directory contains the reusable, device-agnostic KNX-to-IR core. Device modules provide only a device definition, command names, and capabilities; orchestration, transport dispatch, helpers, validation, and logging stay here.

Load the files through a Home Assistant package or copy the relevant mappings into package includes. See `examples/home_assistant_package.yaml` for a minimal composition.

The public configuration contract is versioned independently and currently targets `v0.2.0-alpha`.
