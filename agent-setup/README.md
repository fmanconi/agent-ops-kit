# AI Agent Implementation Playbook (`agent-setup/`)

> **Audience:** You are an AI coding or workspace agent (Claude Code, OpenAI Codex, Antigravity/Gemini, Cursor, or Copilot) tasked by the user with reading `agent-ops-kit` and implementing this architecture inside **their** workspace and global tool configs.

Follow this protocol in exact order. **Never** overwrite existing user files blindly, **never** read `.env`/credential files, and **never** report setup complete without running the verification checks at the end.

---

## Step 0 · Read-Only Environment Discovery (Before Asking Questions)

Inspect what already exists on the user's machine before asking anything they shouldn't have to look up manually:

1. **Detect OS & Shell:** Windows (`PowerShell`), macOS (`zsh`), or Linux (`bash`), plus `python --version` and `git --version`.
2. **Detect Installed AI Harnesses (metadata & rule files only—skip `.credentials.json`, `auth.json`, `oauth_creds.json`, `.env`, session logs):**
   - Claude Code: `~/.claude/` (`CLAUDE.md`, `settings.json`, `skills/`, `hooks/`)
   - OpenAI Codex: `~/.codex/` (`AGENTS.md`, `config.toml`, `skills/`)
   - Antigravity / Gemini: `~/.gemini/` (`GEMINI.md`, `config/skills/`)
   - GitHub Copilot / Cursor: `~/.copilot/`, `.github/copilot-instructions.md`, `.cursor/`
3. **Check Existing Workspace:** Identify top-level folders, git repositories, existing `README.md` / `AGENTS.md` / `CLAUDE.md` / `ROADMAP.md` files, and any duplicate or divergent skills across harnesses.
4. **Read the Kit Specs:** Read `templates/`, `skills/`, `hooks/`, `scripts/bootstrap.py`, and `agent-setup/HARNESS-ADAPTERS.md` in this repository.

---

## Step 1 · Round-Based Alignment Interview (Max 5 Questions)

Present only the forks you could **not** resolve on disk, paired with your recommended default:

1. **Target workspace root:** Confirm the main workspace folder (e.g., `~/workspace`) and whether `tools/` (redownloadable binaries) should stay separate from `projects/`.
2. **Read-only mounts & privacy exclusions:** Which directories must be blocked from writes/deletes (`shared-drive/`, `backups/`) and never opened/sent to models (`personal/`, `secrets/`, `.env`)?
3. **Active AI harnesses & skill linking mode:** Confirm which tools are in scope and whether to use `symlink`/junctions (single source of truth, recommended) or `copy`.
4. **Existing config conflicts (if found):** For any existing `CLAUDE.md` / `AGENTS.md` / duplicate skills, confirm whether to merge into `AGENTS.md` and archive superseded copies in `_discarded/`.
5. **Language preference:** Keep templates/skills in English or adapt user-facing notes to the user's native language (see `docs/it/` for Italian extra resources).

Wait for user confirmation before editing files outside an isolated demo.

---

## Step 2 · Deterministic Implementation Sequence

1. **Dry-run first:**
   ```bash
   python scripts/bootstrap.py --target "<WORKSPACE>" --harnesses <HARNESSES> --mode <symlink|copy> --dry-run
   ```
2. **Install core templates non-destructively:**
   - Run `bootstrap.py` without `--dry-run`, or merge manually if `AGENTS.md` / `OBJECTIVES.md` / `PROFILE.md` already exist.
   - Keep root `AGENTS.md` **under 100 lines** and `OBJECTIVES.md` **under 80 lines**.
3. **Wire harness wrappers (`agent-setup/HARNESS-ADAPTERS.md`):**
   - Ensure `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md` (and workspace equivalents) all reference the single source of truth so rules persist even when opening subdirectories.
   - Link shared skills from one canonical folder; keep harness-specific skills separate without overwriting them.
4. **Configure deterministic guardrails (`hooks/`):**
   - Install `guard_pretool.py` (with `AGENT_OPS_PROTECTED_PATHS` set to the user's read-only/private folders) using `agent-setup/HARNESS-ADAPTERS.md`.
   - Install or run `check_secrets.py` before commits and configure `sync_stato.py` to generate `STATUS.md`.
5. **Add `CONTEXT.md` cards & hygiene:**
   - Add concise (~20-line) `CONTEXT.md` cards to top-level directories lacking one (`sync_stato.py` lists them).
   - Never delete rejected user files—move superseded drafts/configs to `_discarded/` with a row in `_discarded/DISCARDED.md`.

---

## Step 3 · Mandatory Verification Gate

Follow `agent-setup/VERIFICATION-SPEC.md` completely after your final edit and report **verbatim** results:

1. Run `python -m unittest discover -s tests -v` inside `agent-ops-kit` (or target `tests/`).
2. Smoke-test `guard_pretool.py` via stdin JSON (confirm exit code `2` on protected path write, existing `.eslintrc.json` edit, and `git commit --no-verify`; exit code `0` on safe read).
3. Run `python hooks/check_secrets.py "<WORKSPACE>"` (or `--git` on repos) and confirm `0 findings`.
4. Run `python hooks/sync_stato.py "<WORKSPACE>" --out STATUS.md` and verify symlink/junction targets resolve cleanly across all configured harnesses.
