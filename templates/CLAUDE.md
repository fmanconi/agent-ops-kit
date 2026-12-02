# Global Claude Instructions

> Place in `~/.claude/CLAUDE.md` (or project root `CLAUDE.md`).
> Keep it short: import the shared workspace standard instead of duplicating rules.

@/path/to/workspace/AGENTS.md

## Claude-Specific Notes

- Read `OBJECTIVES.md` before proposing new architecture or large tasks.
- Enforce deterministic rules (read-only paths, config protection, `--no-verify` blocks) via `PreToolUse` hooks in `settings.json`, not prose alone.
