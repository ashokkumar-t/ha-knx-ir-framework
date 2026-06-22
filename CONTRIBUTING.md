# Contributing

Thank you for helping build the Home Assistant KNX IR Framework.

## Before you start

Search existing issues before proposing work. Use a feature request for behavior changes and a bug report for defects. Keep pull requests focused on one concern.

## Development workflow

1. Branch from `develop` using `feature/<short-description>` or `fix/<short-description>`.
2. Create a virtual environment and install the development dependencies:

   ```bash
   python -m venv .venv
   . .venv/bin/activate
   python -m pip install -r requirements-dev.txt
   ```

3. Make the change while respecting the boundaries in `docs/architecture.md`.
4. Run `ruff check .`, `ruff format --check .`, and `pytest`.
5. Update documentation and `CHANGELOG.md` when behavior changes.
6. Open a pull request into `develop` and complete the template.

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

## Commit and review conventions

Use an imperative, scoped commit message such as `feat: add command mapping model` or `docs: clarify adapter contract`. Pull requests require passing automation and review. Do not commit credentials, Home Assistant secrets, KNX addresses from private installations, or captured IR data that you cannot redistribute.

## Testing expectations

- Domain tests must not require Home Assistant or physical hardware.
- Adapters should be exercised through fakes at their contract boundary.
- Bug fixes should include a regression test where practical.
- Tests should be deterministic and must not access a live KNX bus.
