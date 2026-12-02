# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-12-02

### Added
- Complete 5-layer multi-agent workspace architecture (`templates/`).
- 7 portable `agentskills.io` skills (`verification-loop`, `grill-me`, `diagnosing-bugs`, `writing-for-agents`, `handoff`, `retro`, `research`).
- 3 zero-dependency Python stdlib hooks (`guard_pretool.py`, `check_secrets.py`, `sync_stato.py`) with full `unittest` coverage.
- Safe non-destructive `scripts/bootstrap.py` CLI (`--demo`, `--dry-run`, `--mode symlink|copy`).
- Full English PDF handbook (`docs/Agent-Ops-Kit-Guide.pdf`), MkDocs Material site, and extra Italian introduction + PDF guide (`docs/it/`).
