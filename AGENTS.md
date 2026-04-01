# AGENTS.md

Read [CONTRIBUTING.md](./CONTRIBUTING.md) first. It is the canonical workflow contract for this repository.

## Repo map

- Rust library and core logic: `src/`
- CLI binary entrypoint: `cli/`
- Integration and unit tests: `tests/`
- CI utilities and benchmark scripts: `ci/github-actions/`
- GitHub automation and templates: `.github/`

## Guardrails

- For non-trivial work, create or reuse a GitHub issue and ensure it has a milestone.
- Use milestone `Backlog` when no milestone fits.
- Create a branch before editing. Avoid direct non-trivial work on `master`.
- Keep this fork reasonably upstream-compatible.

