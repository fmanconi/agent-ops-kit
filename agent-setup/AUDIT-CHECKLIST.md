# Existing Workspace Audit Checklist (Read-Only Step 0)

When auditing a user's existing multi-AI setup, check every row below before proposing changes:

| Area | What to Inspect | Common Failure Mode | Fix |
|---|---|---|---|
| **Uncovered Harnesses** | `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`, `.github/copilot-instructions.md` | One AI (e.g. Codex with computer-use) runs with zero workspace rules | Add thin global rule files pointing to `AGENTS.md` |
| **Skill Drift** | Compare directory lists and SHA-256 hashes across `.claude/skills`, `.codex/skills`, `.gemini/config/skills` | Shared skills copied manually diverge within days | Elect one canonical folder and link via junctions/symlinks |
| **Duplicate Skills** | Scan `SKILL.md` descriptions for overlapping triggers (e.g. two interview or execution skills) | Context bloat and inconsistent behavior | Merge/prune duplicates; move retired copies to `_discarded/` |
| **Stale Settings** | `settings.json` `additionalDirectories`, hook script paths, obsolete scripts | Pointers to renamed/deleted folders | Remove stale paths and verify every hook script path exists |
| **Dead Profiles** | Unused directories like `~/.claude-old` or `~/.claude-2` | Confusion over active config/credentials | Propose archiving to backup/sandbox (never delete silently) |
| **Unprotected Paths** | Read-only team shares, lint configs, `--no-verify` | Prose warnings ignored on 5% of runs | Wire `hooks/guard_pretool.py` + unit tests |
| **Repo Hygiene** | Run `hooks/sync_stato.py` across workspace | Forgotten feature branches, dirty trees, folders missing `CONTEXT.md` | Surface list to user; return clean feature branches to `main` if requested |
| **Secret Exposure** | Run `hooks/check_secrets.py --git` on each repo | `.env` or API keys tracked or copied into backup scripts | Exclude from git/backups via `.gitignore` and closed file allowlists |
