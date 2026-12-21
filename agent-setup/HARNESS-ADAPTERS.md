# Harness Wiring Reference (`agent-setup/`)

Use these exact patterns when adapting `agent-ops-kit` to each AI tool on the user's machine.

---

## 1. Claude Code (`~/.claude/`)

### Global Instructions (`~/.claude/CLAUDE.md`)
Claude Code does **not** automatically load instructions from a drive root or outside the current directory tree unless imported:

```markdown
# Global Claude Instructions

@/abs/path/to/workspace/AGENTS.md
```

### Deny reads of secrets (`~/.claude/settings.json` or project `.claude/settings.json`)

Merge the `permissions.deny` rules from [`claude-settings.example.json`](claude-settings.example.json). `.gitignore` keeps `.env` out of Git, not out of the agent's reach, and a line in `CLAUDE.md` is an instruction, not a block.

Limits (from the Claude Code documentation, checked 2026-12-21): a `Read` deny rule applies to the built-in file tools and to file commands Claude Code recognises (`cat`, `head`, `tail`, `sed`, `tee`); it does **not** stop every Bash route, for example a script that opens the file itself. For a real boundary enable the sandbox (`sandbox.filesystem.denyRead`) and keep production keys outside the working folder. `.claudeignore` has no effect.

### Deterministic Hook (`~/.claude/settings.json`)
Merge into existing `hooks.PreToolUse` (never overwrite user permissions/env blindly):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit|NotebookEdit|Bash|PowerShell",
        "hooks": [
          {
            "type": "command",
            "command": "python \"/abs/path/to/workspace/hooks/guard_pretool.py\"",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

Set `AGENT_OPS_PROTECTED_PATHS` in `"env"` inside `settings.json` (e.g., `"shared-drive,backups,secrets"`).

### Skills (`~/.claude/skills/`)
Point or symlink shared skills from one canonical directory (`scripts/bootstrap.py --harnesses claude --mode symlink`).

---

## 2. OpenAI Codex (`~/.codex/`)

### Global Instructions (`~/.codex/AGENTS.md`)
Codex reads `~/.codex/AGENTS.md` and workspace `AGENTS.md`. Keep `~/.codex/AGENTS.md` concise (<50 lines) summarizing non-negotiable privacy exclusions, read-only mounts, `_discarded/`, and referencing `<workspace>/AGENTS.md`.

### Skills (`~/.codex/skills/`)
Link shared `agentskills.io` directories into `~/.codex/skills/<skill-name>` (leaving `.system/` intact).

---

## 3. Antigravity / Gemini (`~/.gemini/`)

### Global Instructions (`~/.gemini/GEMINI.md`)
Place a concise global rule file in `~/.gemini/GEMINI.md` (and/or workspace `GEMINI.md`) pointing to the workspace `AGENTS.md` so rules stay active even when the user opens a subdirectory instead of the workspace root.

### Skills (`~/.gemini/config/skills/` or `<workspace>/.agents/skills/`)
Link portable shared skills via symlink/junction, while preserving Gemini-specific delegation or study skills separately.

---

## 4. Cursor & GitHub Copilot

- **Cursor:** Add `.cursor/rules/workspace.mdc` (or `.cursorrules`) pointing to `AGENTS.md` and `CONTEXT.md`.
- **GitHub Copilot:** Add `.github/copilot-instructions.md` referencing `AGENTS.md` and the repo's exact test/lint commands.

---

## 5. Cross-Platform Symlink / Junction Commands

- **Linux / macOS:**
  ```bash
  ln -s /abs/path/to/skills/<name> ~/.claude/skills/<name>
  ```
- **Windows (PowerShell / CMD, no admin needed for NTFS Directory Junctions):**
  ```cmd
  mklink /J "%USERPROFILE%\.codex\skills\<name>" "C:\path\to\canonical\skills\<name>"
  ```
