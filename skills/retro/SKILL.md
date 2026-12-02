---
name: retro
description: Conduct a post-session retrospective to turn friction, repeated corrections, or failure modes into concrete improvements to rules, skills, or hooks.
---

# Session Retrospective

Analyze what slowed down or broke during the session and propose **targeted, minimal fixes** to the agent harness—never apply edits silently.

## Steps

1. **Identify friction:** List exact tool failures, repeated user corrections, missing context, or violated constraints observed in the session.
2. **Classify the fix layer:**
   - **Rule (`AGENTS.md`):** Missing convention or unlisted gotcha (pair with consequence).
   - **Skill (`SKILL.md`):** Unclear trigger or missing step in a repeatable workflow.
   - **Hook (`PreToolUse` / `pre-commit`):** Hard constraint that prose failed to enforce reliably.
3. **Draft proposals:** Present at most 3–5 concrete patches with exact target file, diff/lines, and why it prevents recurrence. Wait for user approval before editing.
