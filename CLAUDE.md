# Agent Ops Kit — AI Context

**One-liner:** Lightweight, cross-harness architecture, `SKILL.md` starter pack, and zero-dependency Python guardrails for multi-agent coding workflows.

## Structure & Commands

- `agent-setup/` — Onboarding & implementation pack for AI agents tasked with installing this kit (`README.md`, `PROMPT-PACK.md`, `HARNESS-ADAPTERS.md`, `AUDIT-CHECKLIST.md`, `VERIFICATION-SPEC.md`)
- `docs/` — English guide + MkDocs documentation (`docs/it/` holds Italian intro & extra PDF guide)
- `templates/` — Copy-paste workspace root & project cards (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTESTO.md`, `HANDOFF.md`)
- `skills/` — Portable skills following the `agentskills.io` spec
- `hooks/` — Zero-dependency Python stdlib hooks (`guard_pretool.py`, `check_secrets.py`, `sync_stato.py`)
- `scripts/` — `bootstrap.py` installer + `build_pdf.py` PDF generator
- `tests/` — Unit tests (`python -m unittest discover -s tests -v`)

## Rules

- Keep everything 100% generic and secret-free (run `python hooks/check_secrets.py` and `python -m unittest discover -s tests -v` before committing).
- Main repo language is English; `docs/it/` hosts the Italian introduction and extra PDF guide.
