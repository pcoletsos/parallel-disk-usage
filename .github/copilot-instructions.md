# Copilot Instructions

Read [CONTRIBUTING.md](../CONTRIBUTING.md) before making non-trivial changes.

Key rules:

- Track non-trivial work in a GitHub issue with a milestone (`Backlog` when no better fit exists).
- Use a branch named `<actor>/<type>/<scope>/<task>-<id>`.
- Preserve existing CI expectations and status checks (`Test`, `Fmt`, `Clippy`).
- Keep changes practical for upstream compatibility because this repository is a fork.
- Validate locally with `cargo fmt`, `cargo clippy`, `cargo test`, and `.github/scripts/validate_contribution_guardrails.py`.

