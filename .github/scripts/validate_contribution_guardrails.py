#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = [
    "CONTRIBUTING.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".github/copilot-instructions.md",
    ".github/pull_request_template.md",
    ".github/CODEOWNERS",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/task.yml",
    ".github/workflows/contribution-guardrails.yml",
]

REQUIRED_TEXT = {
    "README.md": ["GitHub is the live source of truth", "CONTRIBUTING.md"],
    "CONTRIBUTING.md": ["Backlog", "<actor>/<type>/<scope>/<task>-<id>"],
    "AGENTS.md": ["CONTRIBUTING.md"],
    "CLAUDE.md": ["CONTRIBUTING.md"],
    "GEMINI.md": ["CONTRIBUTING.md"],
    ".github/copilot-instructions.md": ["CONTRIBUTING.md"],
    ".github/pull_request_template.md": ["milestone", "issue"],
    ".github/CODEOWNERS": ["/.github/", "CONTRIBUTING.md"],
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main() -> int:
    errors: list[str] = []

    for relative_path in REQUIRED_FILES:
        path = ROOT / relative_path
        if not path.is_file():
            errors.append(f"Missing required file: {relative_path}")

    for relative_path, snippets in REQUIRED_TEXT.items():
        path = ROOT / relative_path
        if not path.is_file():
            continue
        content = read(path)
        for snippet in snippets:
            if snippet not in content:
                errors.append(
                    f"Missing required text in {relative_path!s}: {snippet!r}"
                )

    workflow_path = ROOT / ".github/workflows/contribution-guardrails.yml"
    if workflow_path.is_file():
        workflow = read(workflow_path)
        if "validate_contribution_guardrails.py" not in workflow:
            errors.append(
                "Workflow does not run validate_contribution_guardrails.py"
            )
        if "name: Contribution Guardrails" not in workflow:
            errors.append("Workflow should be named 'Contribution Guardrails'")

    if errors:
        print("Contribution guardrails validation failed:")
        for item in errors:
            print(f"- {item}")
        return 1

    print("Contribution guardrails validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

