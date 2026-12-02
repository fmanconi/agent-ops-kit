# Getting Started

Set up `agent-ops-kit` in under 5 minutes without touching existing files.

## 0. Let Your AI Do the Setup (Recommended)

Point Claude Code, Codex, Antigravity/Gemini, Cursor, or Copilot at [`agent-setup/README.md`](https://github.com/fmanconi/agent-ops-kit/blob/main/agent-setup/README.md) using the ready-made prompts in [`agent-setup/PROMPT-PACK.md`](https://github.com/fmanconi/agent-ops-kit/blob/main/agent-setup/PROMPT-PACK.md). The agent will audit your existing setup in read-only mode, ask up to 5 alignment questions, install the kit non-destructively, and run the verification suite.

## 1. Verify the Kit Locally

```bash
git clone https://github.com/fmanconi/agent-ops-kit.git
cd agent-ops-kit
python -m unittest discover -s tests -v
python hooks/check_secrets.py --git
```

## 2. Try the Zero-Config Demo

Create an isolated sandbox workspace (`./demo-workspace`) containing all templates, skills, and hooks:

```bash
python scripts/bootstrap.py --demo
```

## 3. Bootstrap Your Real Workspace

Use `--mode symlink` (recommended on Linux/macOS/Windows with Developer Mode) so all AI tools share one canonical copy of your skills:

```bash
python scripts/bootstrap.py --target /path/to/workspace --harnesses claude codex gemini agents --mode symlink --dry-run
python scripts/bootstrap.py --target /path/to/workspace --harnesses claude codex gemini agents --mode symlink
```

> If symlinks are unavailable on your OS user profile, omit `--mode symlink` to use `--mode copy`.

## 4. Wire the PreToolUse Guardrail

Add `hooks/guard_pretool.py` to your agent hook settings (for example `.claude/settings.json`) and set `AGENT_OPS_PROTECTED_PATHS="shared-drive,backups,secrets"`.

## 5. Generate Zero-AI Workspace Status

```bash
python hooks/sync_stato.py /path/to/workspace --out STATUS.md
```
