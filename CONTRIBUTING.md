# Contributing

## Development Setup

1. Use Python 3.11–3.14.
2. Create and activate a virtual environment.
3. Install the project and development dependencies.

## Code Quality

- Follow the project Ruff configuration.
- Keep changes focused and maintainable.
- Add or update tests for behavioral changes.
- Preserve compatibility across supported Python versions.

## Testing

Run the test suite with `pytest`.
Run `ruff check .` and `ruff format --check .` before opening a pull request.

## Pull Requests

- Create a feature branch from `main`.
- Keep pull requests focused and provide a clear description.
- Explain relevant design decisions and compatibility implications.
- Ensure all required CI and security checks pass.
- Do not include real patient data, credentials, secrets, or private datasets.

## Architecture Changes

Changes to the patient-centric domain model, data provenance, security boundaries, or external integrations should include an explanation of the rationale and relevant documentation updates.
