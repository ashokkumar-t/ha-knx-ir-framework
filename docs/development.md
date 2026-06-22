# Development guide

## Prerequisites

- Python 3.12 or newer
- Git
- A Home Assistant development instance for integration testing in later sprints

No KNX bus or IR hardware is required for Sprint 1.

## Setup

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## Quality checks

Run the same checks as continuous integration:

```bash
ruff check .
ruff format --check .
pytest
```

The smoke tests verify repository metadata and package boundaries. Later sprints will add unit, contract, and Home Assistant integration tests.

## Branch model

- `main` contains stable releases.
- `develop` is the integration branch for completed sprint work.
- `feature/*` and `fix/*` branches are short-lived and merge into `develop`.

Release branches and tags will be introduced when the integration reaches its first releasable milestone.
