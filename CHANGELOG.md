# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.2.0] - 2026-12-21

### Added
- Skill `secure-web-checklist`: nine phases (supply chain, headers, server-side validation, ownership, file downloads, audit trail, sign-in, housekeeping, secrets and the agent), each with a verifiable "Done when" check. Distilled from hardening a real internal web app, with project details removed.
- `agent-setup/claude-settings.example.json`: `permissions.deny` rules for `.env` and key files, with the limits (Bash, sandbox, `.claudeignore`) documented in `HARNESS-ADAPTERS.md`.
- Tests: the example settings deny `.env` reads, the adapters doc states the sandbox limit, every skill has a matching name and description, and every checklist phase has a "Done when" check.

## [1.1.1] - 2026-12-21

### Added
- `CREDITS.md`: credit to Matt Pocock's `mattpocock/skills` for six skills, with a note in each `SKILL.md`; README and docs index point to it.
- `SCOPE.md`: what the kit accepts and what it will not do.
- README "Limits" section (the guard is a safety net, not a sandbox; only Claude Code is wired; secret scan is pattern-based; tests cover the hooks only).
- GitHub Actions: tests on Linux and Windows, and a workflow that builds and publishes the documentation site.

### Fixed
- `sync_stato.inspect_repo` now resolves both paths, so a repo reached through a Windows short (8.3) path no longer raises `ValueError` (found by the new Windows CI job).

### Changed
- README: the cross-harness claim now separates rules files and skills (all agents) from the guard hook (Claude Code), and starts from the problem.

## [1.1.0] - 2026-12-03

### Added
- Guide section 6 "Field Notes": script-generated truth checks, four rules for reports and measurements, five guards for long-running projects, and weekly habits (dead-ends file, parallel-agent git hygiene, junction checks, Windows shell pitfalls, one-shot delegation).
- `docs/it/primi-passi.md`: beginner guide in Italian with a self-contained first prompt, a tool comparison and VS Code/Antigravity workflow.
- `docs/it/Primi-Passi-con-le-IA.pdf`; `scripts/build_pdf.py --it` builds it.
- Matching Italian summary in `docs/it/index.md`.

### Changed
- Setup checklist is now section 7 and gains a truth-check step.

## [1.0.0] - 2026-12-02

### Added
- Complete 5-layer multi-agent workspace architecture (`templates/`).
- 7 portable `agentskills.io` skills (`verification-loop`, `grill-me`, `diagnosing-bugs`, `writing-for-agents`, `handoff`, `retro`, `research`).
- 3 zero-dependency Python stdlib hooks (`guard_pretool.py`, `check_secrets.py`, `sync_stato.py`) with full `unittest` coverage.
- Safe non-destructive `scripts/bootstrap.py` CLI (`--demo`, `--dry-run`, `--mode symlink|copy`).
- Full English PDF handbook (`docs/Agent-Ops-Kit-Guide.pdf`), MkDocs Material site, and extra Italian introduction + PDF guide (`docs/it/`).
