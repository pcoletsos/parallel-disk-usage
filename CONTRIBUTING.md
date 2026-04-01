# Contributing to parallel-disk-usage

This repository is a fork. Keep changes practical for upstream compatibility unless a fork-specific requirement is explicitly needed.

## Source of truth

GitHub is the live source of truth for:

- Issues and milestones
- Pull requests and review state
- CI and release status

If markdown docs drift from GitHub metadata, GitHub wins.

## Contribution operating system

For non-trivial work, use this sequence:

1. Find an existing issue or open a new one.
2. Ensure the issue has a milestone.
3. Use milestone `Backlog` when no thematic milestone fits.
4. Create a branch before editing code.

Branch naming format:

```text
<actor>/<type>/<scope>/<task>-<id>
```

Examples:

- `codex/fix/cli/windows-arg-parsing-142`
- `dev/chore/ci/update-rust-actions-203`

## Pull request expectations

- Keep PRs single-purpose and reviewable.
- Link the issue (`Closes #<id>` when appropriate).
- Update tests/docs for behavior changes.
- Keep release and benchmark workflows intact unless the change explicitly targets them.

## Local validation

Preferred local checks before proposing a PR:

```sh
cargo fmt -- --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace --all-targets --locked
python .github/scripts/validate_contribution_guardrails.py
```

Use `cargo test --release --workspace --all-targets --locked` for release-sensitive changes.

## Canonical shorthand prompts

- `start <task>`: issue + milestone + branch, then begin work
- `record it`: commit current changes
- `publish it`: push current branch
- `propose it`: open or update PR
- `ship it`: commit + push + PR
- `finish it`: commit + push + PR + merge (after approvals/checks)

