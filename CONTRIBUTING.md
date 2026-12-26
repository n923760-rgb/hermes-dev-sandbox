# Contributing

## Before you start

- Read `README.md` and `AGENTS.md` when present.
- Never commit `.env` files, environment tokens, databases, customer data,
  SQL exports or local backups.
- Keep changes focused and add or update tests for behavior changes.

## Development workflow

1. Create a focused branch from the latest `main`.
2. Make the smallest safe change.
3. Run the checks documented in the repository (and the CI workflow checks)
   before opening a pull request.
4. Open a pull request describing the change, risk level and verification.

## Pull requests

- Do not add sensitive values to workflow files or test fixtures.
- Keep new dependencies justified; pinned versions and lock files are preferred.
- Preserve existing project conventions and safety boundaries.
- Do not change repository settings or workflow permissions without owner
  approval.

## Reporting safety issues

Do not open a public issue. Use GitHub private vulnerability reporting.
