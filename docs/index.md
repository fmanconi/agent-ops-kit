# Agent Ops Kit

*A lightweight, cross-harness architecture, skill pack, and deterministic guardrail kit to run multiple coding AIs without context drift or broken rules.*

- **Downloadable Handbook (English):** [Agent-Ops-Kit-Guide.pdf](Agent-Ops-Kit-Guide.pdf)
- **AI Agent Setup Pack:** [agent-setup/ on GitHub](https://github.com/fmanconi/agent-ops-kit/tree/main/agent-setup) (playbook, prompts, harness adapters, verification spec)
- **Guida Extra in Italiano:** [Introduzione & Manuale in Italiano](it/index.md) · [Scarica il PDF (IT)](it/Guida-Integrazione-IA-Efficiente.pdf)

> **Credits:** several skills are inspired by Matt Pocock's [mattpocock/skills](https://github.com/mattpocock/skills) (MIT). See [CREDITS](https://github.com/fmanconi/agent-ops-kit/blob/main/CREDITS.md).

## Why This Exists

Running one AI in a single chat is easy. Running **multiple AI tools** (Claude Code, OpenAI Codex, Antigravity/Gemini, Cursor, GitHub Copilot) across real projects without duplicating instructions, leaking secrets, or wasting tokens is a **systems engineering problem**.

Instead of installing a 300-skill monorepo bundle that floods your context window, `agent-ops-kit` gives you:

1. **A 5-layer Single Source of Truth** centered on `AGENTS.md` + `SKILL.md` (`agentskills.io`).
2. **7 battle-tested portable skills** with progressive disclosure.
3. **3 zero-dependency Python stdlib hooks** (`guard_pretool.py`, `check_secrets.py`, `sync_stato.py`).
4. **A 60-second bootstrap CLI** (`scripts/bootstrap.py --demo`) that never overwrites existing files.

---

## Introduzione in Italiano (Sintesi)

Questo repository è pensato per chi usa **più assistenti IA insieme** (terminale, IDE agentici, strumenti di ricerca) e vuole evitare istruzioni duplicate, file sparsi, contesto bruciato e regole ignorate.

- **Architettura a 5 strati:** Identità e obiettivi corti (`< 80` righe), mappa radice neutra (`AGENTS.md` `< 100` righe) con schede di cartella (`CONTEXT.md` ~20 righe), skill portabili (`SKILL.md`), hook deterministici in Python stdlib e stato automatico zero-IA (`STATUS.md`).
- **Orchestrazione *Cervello vs Braccio*:** separa ricerca, documenti lunghi e architettura (`HANDOFF.md`) dall'esecuzione chirurgica su repository e test.
- **Guida completa in italiano:** leggi la pagina dedicata [Introduzione & Guida Extra (IT)](it/index.md) oppure scarica direttamente il PDF [Guida-Integrazione-IA-Efficiente.pdf](it/Guida-Integrazione-IA-Efficiente.pdf).
