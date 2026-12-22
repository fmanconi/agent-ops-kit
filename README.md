<p align="center">
  <img src="docs/assets/banner.png" alt="Agent Ops Kit: rules, skills and guardrails for multi-agent coding" width="100%"/>
</p>

<h1 align="center">Agent Ops Kit</h1>

<h3 align="center"><em>A lightweight, cross-harness blueprint, skill pack, and deterministic guardrail kit to run multiple coding AIs without context drift or broken rules.</em></h3>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/fmanconi/agent-ops-kit" alt="License"/></a>
  &nbsp;
  <a href="docs/Agent-Ops-Kit-Guide.pdf"><img src="https://img.shields.io/badge/PDF-English%20Guide-2563eb" alt="English PDF"/></a>
  &nbsp;
  <a href="docs/it/Guida-Integrazione-IA-Efficiente.pdf"><img src="https://img.shields.io/badge/PDF-Guida%20Italiana-059669" alt="Guida PDF IT"/></a>
</p>

<p align="center">
  <a href="https://fmanconi.github.io/agent-ops-kit/"><strong>Documentation</strong></a> ·
  <a href="agent-setup/README.md"><strong>AI Agent Setup Pack</strong></a> ·
  <a href="docs/Agent-Ops-Kit-Guide.pdf"><strong>English PDF Guide</strong></a> ·
  <a href="docs/it/index.md"><strong>Introduzione &amp; Guida Extra (IT)</strong></a> ·
  <a href="#quick-start">Quick start</a>
</p>

---

**In one sentence:** `agent-ops-kit` gives you a single source of truth for workspace rules (`AGENTS.md`), portable `SKILL.md` workflows, and three zero-dependency Python guardrails. The rules files and skills work with **Claude Code, OpenAI Codex, Antigravity/Gemini, Cursor, and GitHub Copilot**; the `PreToolUse` guard hook is wired for Claude Code (see [harness adapters](agent-setup/HARNESS-ADAPTERS.md)).

**The problem it starts from:** when you use several coding AIs every day, each one has its own rules, each one starts every session by re-reading everything, and a rule written in a file is only a request. This kit puts the rules in one place and moves the few that must never break into code.

- **Zero framework bloat:** Plain Markdown + Python standard library. No Node/WASM runtime, no silent background token burn.
- **Deterministic guardrails:** Enforce read-only mounts, lint config protection, secret scanning, and `--no-verify` blocks in code—not polite prose.
- **Ready in 60 seconds:** Try everything in an isolated `--demo` sandbox before touching your real workspace.

> **Versione italiana (Extra):** Se preferisci leggere in italiano, trovi l'introduzione dedicata in [docs/it/index.md](docs/it/index.md) la guida per neofiti [Primi passi](docs/it/primi-passi.md) ([PDF](docs/it/Primi-Passi-con-le-IA.pdf)) e il manuale completo scaricabile in PDF: [Guida-Integrazione-IA-Efficiente.pdf](docs/it/Guida-Integrazione-IA-Efficiente.pdf).

## Why Agent Ops Kit

| Approach | What you get | What stays on your plate |
|---|---|---|
| **Ad-hoc chat prompts** | Fast start on one task | Rules drift across tools; agents re-scan huge folders every session |
| **Monorepo "OS" bundles (300+ skills)** | Everything pre-installed | Context bloat, hidden background LLM calls, brittle cross-OS hooks |
| **Agent Ops Kit** | **5-layer architecture, 8 curated skills, 3 stdlib hooks, EN+IT PDF guides** | **Fill in your own project paths & run one bootstrap command** |

## What's Inside

- **`agent-setup/`** — **AI Implementation Pack** for agents asked to install this kit (`README.md` playbook, `PROMPT-PACK.md` copy-paste prompts, `HARNESS-ADAPTERS.md` for Claude/Codex/Gemini/Cursor/Copilot, `AUDIT-CHECKLIST.md`, `VERIFICATION-SPEC.md`).
- **`docs/Agent-Ops-Kit-Guide.pdf`** (+ `docs/GUIDE.md`) — Complete English handbook on the 5-layer architecture, Brain/Arm orchestration, prompt-cache discipline, and external patterns (`AGENTS.md`, `agentskills.io`, Verification Loop, RED/GREEN handoffs).
- **`docs/it/Guida-Integrazione-IA-Efficiente.pdf`** (+ `docs/it/index.md`) — Extra Italian guide and introduction.
- **`templates/`** — Copy-paste root & project cards (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `OBJECTIVES.md`, `PROFILE.md`, `CONTEXT.md`, `HANDOFF.md`, `ROADMAP.md`, `_discarded/DISCARDED.md`).
- **`skills/`** — 8 portable `agentskills.io` skills (`verification-loop`, `grill-me`, `diagnosing-bugs`, `writing-for-agents`, `handoff`, `retro`, `research`, `secure-web-checklist`).
- **`hooks/`** — 3 zero-dependency Python scripts (`guard_pretool.py`, `check_secrets.py`, `sync_stato.py`).

## Let Your AI Set This Up For You

Open this repository with **Claude Code, Codex, Antigravity/Gemini, Cursor, or Copilot** and paste:

```text
Read agent-setup/README.md, agent-setup/HARNESS-ADAPTERS.md, and agent-setup/AUDIT-CHECKLIST.md.
Audit my existing AI configs in read-only mode first (skip secrets/credentials), ask up to 5 alignment questions, then implement and verify the kit in my workspace.
```

More ready-to-paste prompts (including Italian): [agent-setup/PROMPT-PACK.md](agent-setup/PROMPT-PACK.md).

## Quick Start

### 1. Clone and run tests

```bash
git clone https://github.com/fmanconi/agent-ops-kit.git
cd agent-ops-kit
python -m unittest discover -s tests -v
```

### 2. Zero-config demo mode

Generate a self-contained demo workspace (`./demo-workspace`) without touching anything else:

```bash
python scripts/bootstrap.py --demo
```

### 3. Bootstrap your real workspace

```bash
# Preview changes first
python scripts/bootstrap.py --target /path/to/workspace --harnesses claude codex gemini --mode symlink --dry-run

# Apply (never overwrites existing files)
python scripts/bootstrap.py --target /path/to/workspace --harnesses claude codex gemini --mode symlink
```

Generate a zero-AI `STATUS.md` across your repositories anytime:

```bash
python hooks/sync_stato.py /path/to/workspace --out STATUS.md
```

## Limits

Read this before you rely on it:

- **The guard is a safety net, not a sandbox.** `guard_pretool.py` matches patterns in the command text. It blocks `git commit --no-verify`, edits to protected paths and edits to lint configs. It does **not** catch a deletion done through an interpreter (for example a Python one-liner), and it does not block `git push --no-verify`.
- **A `Read` deny rule is not a full boundary.** The example in [`agent-setup/claude-settings.example.json`](agent-setup/claude-settings.example.json) stops the agent's file tools and common file commands from reading `.env` and keys, but a script that opens the file itself can still read it. For a real boundary use the Claude Code sandbox and keep production keys outside the working folder.
- **Only Claude Code is wired.** The `PreToolUse` hook is set up for Claude Code. For the other agents, the kit gives you the rules files and skills; enforcement is by instruction, not by code.
- **The secret scan is pattern-based.** `check_secrets.py` finds the patterns it knows and will miss the rest.
- **The tests cover the three hooks**, not the instructions in the Markdown files and skills. Those are written from daily use and are not benchmarked.
- **The skills are short.** They are one-page rewrites of ideas from other people's work (see [CREDITS](CREDITS.md)). If you want the full version, use the originals.

## Credits

Several skills (`grill-me`, `diagnosing-bugs`, `writing-for-agents`, `handoff`, `retro`, `research`) are inspired by Matt Pocock's [mattpocock/skills](https://github.com/mattpocock/skills), which is worth reading on its own. Details in [CREDITS.md](CREDITS.md).

## Documentation & Contributions

- [Online Documentation](https://fmanconi.github.io/agent-ops-kit/) · [English PDF Guide](docs/Agent-Ops-Kit-Guide.pdf) · [Guida Extra (IT)](docs/it/Guida-Integrazione-IA-Efficiente.pdf)
- [CHANGELOG](CHANGELOG.md)
- [CONTRIBUTING](CONTRIBUTING.md)
- [LICENSE (MIT)](LICENSE)
