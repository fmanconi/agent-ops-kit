---
name: handoff
description: Close a session cleanly by updating the living plan, capturing open decisions, and verifying git hygiene for the next session.
---

# Session Handoff

> Inspired by the [`handoff`](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) skill in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, Matt Pocock). This is a shorter rewrite with the kit's own rules; for the full original, use his.

Leave the workspace ready so the next session (human or agent) resumes in 30 seconds without re-exploring the codebase.

## Checklist

1. **Update the living plan (`ROADMAP.md` / `CONTEXT.md`):**
   - Cut completed items from **In progress** and move them to **Done** with today's date.
   - Record any dead ends tried and rejected (`_discarded/` or `DEAD_ENDS.md`).
2. **Write `HANDOFF.md` if work continues across agents or sessions:**
   - Objective + linked ID from `OBJECTIVES.md`.
   - Decisions made with sources (`file:line` or URL).
   - Exact files to modify and `RED -> GREEN` test criteria.
   - Open human decisions separated from execution steps.
3. **Verify Git & Secret Hygiene:**
   - Check `git status` and ensure zero `.env`, keys, or temporary artifacts are staged.
   - Return to the base branch (`main`) if requested by workspace rules.
