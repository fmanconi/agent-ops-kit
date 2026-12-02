# External Standards & Patterns

`agent-ops-kit` adopts proven open standards and extracts high-leverage engineering patterns—without pulling heavy third-party installers or background daemons.

| Standard / Pattern | What We Adopted | Why It Works |
|---|---|---|
| **`AGENTS.md`** | Single neutral root instruction file supported by Codex, Copilot, Cursor, OpenCode, and imported by Claude/Gemini wrappers. | Eliminates multi-file rule drift. |
| **Agent Skills (`agentskills.io`)** | `SKILL.md` frontmatter + concise body + on-demand `scripts/` and `references/`. | ~100 tokens at startup; zero context bloat until invoked. |
| **6-Phase Verification Loop** | Build -> Typecheck -> Lint -> Tests -> Secret/Diff scan -> Branch check, plus **Local Checks vs. Target Acceptance**. | Stops agents from declaring victory when mocks pass while staging/prod fails. |
| **Plan Handoff (`RED -> GREEN`)** | Every `HANDOFF.md` maps requirement -> target test -> failing proof -> minimal fix -> passing proof. | Turns cross-agent handoffs into objective contracts. |
| **Config Protection Hook** | Blocks edits to existing `.eslintrc*`, `.prettierrc*`, `ruff.toml`, `.markdownlint*` files (allows initial creation). | Prevents agents from weakening linter rules to pass CI. |
| **Block `--no-verify` Hook** | Intercepts `git commit --no-verify`, `-n`, and `core.hooksPath=`. | Keeps pre-commit quality gates inviolable. |
| **Round-Based Grill-Me** | Decision-tree interview before major work where the agent looks up repo facts first and attaches a recommendation to every fork. | Surfaces hidden assumptions before code is written. |
| **Evidence-Driven Diagnostic Loop** | Strict debug order: reproduce -> isolate -> RED test -> minimal fix -> regression check. | Stops random trial-and-error patching. |

## What We Deliberately Excluded

- Mega-bundles injecting hundreds of `always_on` rules that dilute model attention.
- Background `PreCompact` or continuous observer subagents that silently consume API/subscription quotas.
- Telemetry databases storing unfiltered command histories outside your privacy boundary.
