# Copy-Paste Prompts for Humans (Delegate Setup to Your AI)

Paste one of the prompts below into **Claude Code, OpenAI Codex, Antigravity/Gemini, Cursor, or Copilot**.

---

## 1. Full Workspace Setup (Greenfield or Existing Messy Setup)

```text
Read agent-setup/README.md, agent-setup/HARNESS-ADAPTERS.md, and agent-setup/AUDIT-CHECKLIST.md in this repository.
First perform Step 0 (read-only audit of my OS, workspace, and ~/.claude, ~/.codex, ~/.gemini, ~/.copilot configs without reading any .env, key, or credential files).
Then run Step 1: present your findings and at most 5 concrete alignment questions with recommendations.
Once I confirm, implement the 5-layer architecture, link shared skills across my active harnesses, wire the Python guardrails, and verify everything against agent-setup/VERIFICATION-SPEC.md.
```

## 2. Audit & Clean Up Divergent AI Configs Only

```text
Read agent-setup/AUDIT-CHECKLIST.md and agent-setup/README.md.
Audit all AI instruction files, skills, hooks, and repository branches on my machine in read-only mode (skip secrets and credentials).
Deliver a clear table of duplicate skills, rule drift across tools, stale paths in settings, and unguarded harnesses, plus a proposed cleanup plan before modifying anything.
```

## 3. Add Agent Ops Kit to a Single Repository

```text
Read templates/AGENTS.md, templates/CONTEXT.md, templates/ROADMAP.md, skills/verification-loop/SKILL.md, and hooks/check_secrets.py in agent-ops-kit.
Adapt them to this repository without overwriting existing code:
- Keep AGENTS.md/CLAUDE.md under 100 lines with exact build/test commands.
- Add verification-loop and check_secrets.py.
- Verify with the existing test suite and secret scan before finishing.
```

## 4. Prompt Pronto in Italiano (Extra)

```text
Leggi agent-setup/README.md, agent-setup/HARNESS-ADAPTERS.md e docs/it/index.md in questa repository.
Esegui prima una scansione in sola lettura (Step 0) del mio workspace e delle configurazioni ~/.claude, ~/.codex, ~/.gemini e ~/.copilot (senza leggere .env, chiavi o file di credenziali).
Poi fammi al massimo 5 domande mirate (Step 1) con la tua proposta per ogni scelta.
Dopo il mio ok, implementa l'architettura a 5 strati, collega le skill condivise tra le IA attive, attiva gli hook Python in hooks/ e verifica tutto secondo agent-setup/VERIFICATION-SPEC.md.
```

## 5. Primo Prompt per Neofiti (Italiano, senza il kit già scaricato)

Non serve avere clonato la repository: il prompt completo, con spiegazioni su IA principali e integrazione in VS Code/Antigravity, è in [`docs/it/primi-passi.md`](../docs/it/primi-passi.md).
