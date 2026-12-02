# The Personal AI Ecosystem

> **A practical field guide to integrating multiple coding AIs into daily work: layered architecture, workspace conventions, multi-agent orchestration, and battle-tested external patterns.**

Using one AI assistant in an isolated chat is easy. Running **multiple tools together** (CLI coding agents like Claude Code or OpenAI Codex, agentic IDEs like Antigravity or Cursor, Copilot, and long-context research models) across dozens of real projects without losing track, burning quota, or breaking critical files is a **systems engineering problem**, not a prompt-engineering trick.

This handbook documents a lightweight, tool-agnostic architecture that works on Linux, macOS, and Windows without heavy frameworks.

---

## 1. The Real Bottleneck: Context Entropy

When people adopt multiple AI tools, the same five failure modes appear within weeks:

1. **Rule drift across tools:** Preferences live in one file for Claude, half-copied for Codex, and forgotten for Gemini. Soon every agent follows a different standard.
2. **Blind exploration:** Without a concise map, every fresh session scans dozens of folders to find code, data, and test commands—burning minutes and context before writing a line.
3. **Polite rules ignored:** Writing *"do not touch this folder"* in prose works 95% of the time. The remaining 5% eventually overwrites something expensive.
4. **Mega-framework bloat:** Installing bundles with 300 skills and 50 hooks floods the context window, slows down every tool call, and can trigger silent background token spend.
5. **Stale AI-written summaries:** Hand-maintained or LLM-written status docs rot in 48 hours. Without deterministic checks, tomorrow's agent acts on yesterday's finished work.

The cure is a **5-layer architecture** anchored on a **Single Source of Truth**.

---

## 2. The 5-Layer Architecture (Single Source of Truth)

```text
+-------------------------------------------------------------------------+
| LAYER 5 · Living State & Memory (script-generated, zero AI)             |
|   STATUS.md · Daily Digest · Proposal/Task Queue with human approval    |
+-------------------------------------------------------------------------+
| LAYER 4 · Deterministic Guardrails (PreToolUse / Pre-Commit Hooks)      |
|   Block writes to read-only mounts, secrets, --no-verify, lint configs  |
+-------------------------------------------------------------------------+
| LAYER 3 · Modular Capabilities (Agent Skills — SKILL.md spec)           |
|   Progressive disclosure: metadata (~100 tok) -> body -> scripts/refs   |
+-------------------------------------------------------------------------+
| LAYER 2 · Workspace Map & Conventions (< 100 lines)                     |
|   AGENTS.md (open standard) + thin CLAUDE.md / GEMINI.md wrappers       |
|   Local CONTEXT.md cards (~20 lines per non-trivial directory)          |
+-------------------------------------------------------------------------+
| LAYER 1 · Identity & Direction (< 80 lines)                             |
|   PROFILE.md (stack, constraints) · OBJECTIVES.md (goals + "Done when") |
+-------------------------------------------------------------------------+
```

### Layer 1: Identity & Direction (`PROFILE.md` + `OBJECTIVES.md`)
- **`PROFILE.md`**: Role, available machines, preferred stack, communication style. Never repeat your bio in prompts.
- **`OBJECTIVES.md` (hard cap: ≤ 80 lines)**: 3–5 active macro-goals, each with a dated status line and a measurable **"Done when"** criterion. Every new task states which objective it serves.

### Layer 2: Workspace Map & Local Cards (`AGENTS.md` + `CONTEXT.md`)
- **`AGENTS.md` as the primary source:** Open standard recognized by Codex, Copilot, Cursor, OpenCode, and more. Keep universal rules under **100 lines**: directory layout, read-only mounts, privacy exclusions, test commands.
- **Thin tool-specific wrappers:** `~/.claude/CLAUDE.md` and `~/.gemini/GEMINI.md` import or reference `AGENTS.md` rather than duplicating prose.
- **`CONTEXT.md` (~20-line folder card):** Every important folder states what it is, current status, where code/data live, and what not to touch. Agents read the card before listing files.

### Layer 3: Modular Capabilities (`SKILL.md`)
Store repeatable workflows in `skills/<name>/SKILL.md` following **Agent Skills (`agentskills.io`)**:
1. **Discovery (~100 tokens/skill):** Only `name` and `description` load at startup.
2. **Activation:** The full `SKILL.md` loads only when triggered.
3. **Resources:** `scripts/` and `references/` load strictly on demand.

**Golden rule against drift:** Keep one canonical Git repository for shared skills and link it into `.claude/skills`, `.codex/skills`, and `.gemini/skills` using symlinks/junctions (or `scripts/bootstrap.py`). Manual copying guarantees divergence within a week.

### Layer 4: Deterministic Guardrails (Hooks > Prose)
Text rules are *advice*; hooks are *physics*. Enforce hard boundaries in lightweight `PreToolUse` / `pre-commit` Python scripts:
- Block `Edit`/`Write`/shell writes to shared read-only drives or backups;
- Block edits to existing linter/formatter configs (`.eslintrc*`, `.prettierrc*`, `ruff.toml`, `.markdownlint*`) while allowing initial creation;
- Block `git commit --no-verify`, `-n`, and `core.hooksPath=`;
- Scan staged/tracked files for `.env`, keys, and token patterns before commits.

### Layer 5: Living State (Zero AI Where a Script Suffices)
- **`STATUS.md` (`hooks/sync_stato.py`):** Scans repositories deterministically in <1s for dirty trees, non-base branches, last commit dates, and folders missing `CONTEXT.md`.
- **Human-gated continuous improvement:** Periodic proposals to refine rules or skills go into an approval inbox—the AI proposes a diff with source evidence, the human accepts or discards.

---

## 3. High-Leverage Workspace Conventions

### The 1-Second Backup Test (*Tools vs. Work*)
- **`tools/` (redownloadable):** Third-party binaries, model weights, external repos, generic scripts. If deleting it only costs an internet connection to restore, keep it here and **exclude it from backups**.
- **`projects/` (your work):** Code, project-specific scripts, prompts, generated exports. Everything unique to a deliverable lives inside that project's directory.

### Start an Idea as a File; Start a Project with 5 Files
- Keep unstarted ideas as 3-line files in `ideas/<name>.md`—empty folders linger forever.
- On Day 1 of a real repository, create five essentials: `README.md`, `AGENTS.md` (or `CLAUDE.md`), `.gitignore` (before the first commit), `.env.example`, and `ROADMAP.md`.

### The 3-Section Living Plan (Cut, Don't Accumulate)
Keep `ROADMAP.md` strictly split into **In progress** (1–3 active items), **To do**, and **Done**. When a task finishes, **cut** it from *In progress* and **paste** it into *Done*. Leaving dozens of completed items in *In progress* tricks agents into re-opening closed work.

### Reversible Discards (`_discarded/`)
Move rejected drafts, UI variants, or superseded exports into `_discarded/` (gitignored) with one row in `_discarded/DISCARDED.md` (date, item, user reason, command to regenerate). It doubles as negative memory so agents stop re-proposing rejected styles.

### Writing Instructions Agents Actually Obey
1. **State the consequence, not just the ban:** *"Renaming this section breaks the status parser and returns an empty list"* works far better than *"Do not rename this section."*
2. **Frame positively:** Prompt the target behavior (*"write one-line comments explaining non-obvious invariants"*) instead of reinforcing the unwanted behavior via negation.
3. **Never cache the environment:** Don't copy `package.json` scripts into `AGENTS.md`; document only unwritten conventions and proven dead ends.
4. **Demand runnable completion criteria:** Replace *"improve latency"* with *"p95 latency below 120 ms measured by `bench.py`, full test suite green after final edit."*

---

## 4. Multi-Agent Orchestration, Quotas & Prompt Cache

```text
  +---------------------------+        HANDOFF.md         +---------------------------+
  |  BRAIN · Research & Plan  | ------------------------> |  ARM · Code & Verify      |
  |  • Long docs (>100 pages) |   • Goal & objective ID   |  • Surgical repo edits    |
  |  • Architecture & reviews |   • Decisions + sources   |  • Compact brief (>80%    |
  |  • Second opinion on plan |   • Exact file paths      |    prompt cache hit rate) |
  |  • Isolated sandbox spike |   • RED -> GREEN tests    |  • 6-phase verification   |
  +---------------------------+                           +---------------------------+
               ^                                                        |
               +-------------- Observed test & target acceptance -------+
```

### Four Rules to Cut Token & Quota Waste by Up to 70%
1. **Protect the Prompt Cache:** When delegating to a coding runner, **never forward the whole conversation**. Send a surgical brief: goal, exact file paths, constraints, and verification command.
2. **Route heavy reading out of coding agents:** Send 100+ page PDFs, audio/video transcripts, and multi-source research to dedicated long-context tools first; pass only the structured summary with citations to the coder.
3. **Use fast/light models for orchestration:** Reserve flagship reasoning models for tricky architecture forks, hard bugs, and second-opinion plan reviews.
4. **Track quota resets explicitly:** If using multiple accounts or providers, consume the one resetting soonest—but forbid silent automatic failover on rate limits so budget exhaustion stays visible.

---

## 5. External Tools & Patterns to Copy and Adapt

| Source / Standard | What to Extract | Why It Matters |
|---|---|---|
| **`AGENTS.md`** | Open repo-level agent README read by Codex, Copilot, Cursor, OpenCode. | Single source of truth across tools. |
| **Agent Skills (`agentskills.io`)** | Portable `SKILL.md` packages with 3-stage progressive disclosure. | Minimal baseline context footprint. |
| **6-Phase Verification Loop** | Build -> Typecheck -> Lint -> Tests -> Secret/Diff scan -> Branch check + **Local Checks vs. Target Acceptance**. | Prevents false confidence from mocked local passes. |
| **Plan Handoff (`RED -> GREEN`)** | Map every requirement in `HANDOFF.md` to a failing test before fixing and proving green. | Objective cross-agent contract. |
| **Config Protection Hook** | Block edits to existing linter/formatter configs while allowing initial creation. | Stops agents from lowering lint bars to pass builds. |
| **Block `--no-verify` Hook** | Block `git commit --no-verify`, `-n`, and `core.hooksPath=`. | Keeps pre-commit gates intact. |
| **Grill-Me Interview** | Round-based decision-tree questioning with pre-checked facts and recommendations. | Eliminates mid-flight rework. |
| **Diagnostic Loop** | Reproduce -> isolate -> RED test -> minimal fix -> regression suite. | Prevents symptom-chasing patches. |

### What NOT to Copy
Avoid "all-in-one agent OS" monorepos that inject hundreds of `always_on` rules, spawn silent background summarizers/observers on your subscription quota, or scatter unfiltered logs outside your privacy boundary. Extract the **pattern**, write it in 40–100 clean lines of Markdown + Python stdlib, and discard the rest.

---

## 6. 60-Minute Setup Checklist

1. **Audit active AI harnesses:** Remove dead/unused profiles and ensure every active tool (including Codex and Copilot) points to `AGENTS.md`.
2. **Create one canonical skills repo:** Prune duplicate skills and link shared ones via symlinks/junctions (`scripts/bootstrap.py`).
3. **Trim root instructions under 100 lines:** Push folder details into `CONTEXT.md` and procedures into `SKILL.md`.
4. **Move hard bans into Python hooks:** Enable `hooks/guard_pretool.py` and `hooks/check_secrets.py`.
5. **Automate workspace truth:** Run `hooks/sync_stato.py` on a schedule or pre-session hook.
6. **Enforce `verification-loop`:** Never accept "done" without fresh post-edit command output.

---

### Ready-to-Copy Templates

#### `AGENTS.md` (Workspace Root)
```markdown
# Workspace Agent Instructions

- Read `CONTEXT.md` or `README.md` before exploring any directory.
- **Read-only mounts:** never write or delete inside `shared-drive/` or `backups/`.
- **Privacy exclusions:** never open `personal/`, `secrets/`, `.env`, or `keys/`.
- **Tools vs. Work:** project scripts and generated outputs live in the project folder, never in `tools/`.
- **Discarded variants:** move rejected drafts to `_discarded/` with one line in `_discarded/DISCARDED.md`.
- **Delivery:** run `verification-loop` and return to `main` before finishing.
```

#### `CONTEXT.md` (Project Card)
```markdown
# Project Name
**Status:** active | paused since YYYY-MM-DD
**Linked Objective:** #1

## Layout & Commands
- Code: `src/` · Outputs: `out/` · Plan: `ROADMAP.md`
- Run: `...` · Test: `...`

## Do Not Touch
- Keep frozen `tests/fixtures/` untouched; never commit `.env` or `out/`.
```

#### `SKILL.md` (`agentskills.io` Format)
```markdown
---
name: verification-loop
description: Run a 6-phase verification gate before committing or declaring a task complete.
---

Execute in order and report fresh post-edit output:
1. Build & typecheck · 2. Lint · 3. Test suite · 4. Secret/diff scan · 5. Base branch check
6. Separate **Local Checks** from **Target Acceptance** (staging/production).
```

#### Minimal `PreToolUse` Hook (Python stdlib)
```python
import json, sys

PROTECTED = ("/shared-drive/", "/secrets/", ".eslintrc", ".prettierrc")
data = json.load(sys.stdin)
tool = data.get("tool_name", "")
inp = data.get("tool_input") or {}
target = (inp.get("file_path") or inp.get("command") or "").replace("\\", "/").lower()

if tool in ("Edit", "Write", "Bash") and any(p in target for p in PROTECTED):
    print("BLOCKED: protected path or lint configuration.", file=sys.stderr)
    sys.exit(2)
```
