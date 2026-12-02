---
name: verification-loop
description: Run a strict 6-phase verification gate before committing, opening a PR, or reporting a task as complete.
---

# Verification Loop

Never report work as finished based on memory or partial runs. Execute all applicable phases **after the final edit** and report observed outputs verbatim.

## The 6 Phases

1. **Build:** Run the project build (`npm run build`, `python -m build`, `cargo build`) and confirm exit code `0`.
2. **Type Check:** Run static type checking (`tsc --noEmit`, `mypy`, `pyright`).
3. **Lint & Format:** Run the configured linter without modifying lint configs (`ruff check`, `eslint`).
4. **Test Suite:** Run unit/integration tests and report exact passed/failed/skipped counts.
5. **Security & Diff Hygiene:** Inspect `git status` and `git diff --stat`; verify zero `.env`, keys, debug `print`/`console.log` leftovers, or unintended file edits.
6. **Branch Hygiene:** Confirm the repository sits on the intended branch with no unrequested untracked artifacts.

## Local Checks vs. Target Acceptance

Always report two separate statuses:
- **Local Checks:** Results from local unit tests, linters, and mocked runners.
- **Target Acceptance:** Whether the change has been verified against the real runtime target (staging, production, remote server, or hardware). Passing local checks alone does **not** certify target acceptance.
