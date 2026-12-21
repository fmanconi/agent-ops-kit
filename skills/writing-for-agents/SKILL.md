---
name: writing-for-agents
description: Reference for writing or refactoring SKILL.md, AGENTS.md, CLAUDE.md, or GEMINI.md files with minimal context bloat and maximum compliance.
---

# Writing for Agents

> Inspired by the [`writing-for-agents`](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) skill in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, Matt Pocock). This is a shorter rewrite with the kit's own rules; for the full original, use his.

Every line in an always-loaded instruction file competes for attention on every turn.

## Core Principles

1. **Progressive Disclosure:** Keep root `AGENTS.md` / `CLAUDE.md` under 100 lines. Put procedure details in `SKILL.md` and large references in `references/` loaded on demand.
2. **Sharp Triggers:** Front-load skill `description` with *what* it does and *when* to activate it; collapse duplicate branches.
3. **Consequence over Prohibition:** *"Do not rename this section"* gets ignored; *"Renaming this section breaks the status parser and returns an empty list"* sticks.
4. **Positive Framing:** Tell the agent *what to do* ("write one-line comments explaining non-obvious constraints") rather than activating the forbidden behavior via negation.
5. **Environment is Truth:** Never copy `package.json` scripts or directory trees into instruction docs where they go stale; document only unwritten conventions and gotchas.
6. **Prune Ruthlessly:** Delete no-ops (behaviors the model already follows by default) and keep a single source of truth across harnesses.
