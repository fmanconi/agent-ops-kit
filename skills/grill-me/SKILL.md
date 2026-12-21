---
name: grill-me
description: Stress-test a plan, architecture, or design decision through round-based decision-tree questioning until implicit assumptions are resolved.
---

# Grill-Me — Decision-Tree Interview

> Inspired by the [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) skill in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, Matt Pocock). This is a shorter rewrite with the kit's own rules; for the full original, use his.

Challenge the proposed plan relentlessly until every ambiguous fork is resolved and backed by an objective completion criterion.

## Rules

1. **Look up facts before asking:** Inspect the repository (`README.md`, `AGENTS.md`, `ROADMAP.md`, code, recent commits) first; never ask the user what you can read on disk.
2. **Anchor to objectives:** Ask which goal in `OBJECTIVES.md` this work advances. If none, call it out explicitly.
3. **Work in rounds:** Present the current decision frontier as numbered questions, each paired with your recommended answer (`->`) and brief rationale.
4. **Check safety boundaries:** Identify read-only mounts, secrets, production DBs, or irreversible operations upfront.
5. **Lock "Done When":** Demand a concrete, runnable verification criterion before ending the interview.

## Question Format

```markdown
1. **<Decision title>:** <fork and options considered>
   -> **Recommendation:** <option> because <concise reason>.
```

Finish only when the decision frontier is empty and the user confirms alignment.
