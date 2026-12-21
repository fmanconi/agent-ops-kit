# Introduzione & Guida Extra in Italiano

Questa sezione raccoglie la **versione italiana completa** dell'architettura e del metodo dietro `agent-ops-kit`.

- **Manuale completo in PDF (8 pagine A4, pronto da leggere o stampare):** [Scarica Guida-Integrazione-IA-Efficiente.pdf](Guida-Integrazione-IA-Efficiente.pdf)
- **Versione inglese principale del kit:** [Documentazione EN](../index.md) · [English PDF Guide](../Agent-Ops-Kit-Guide.pdf)

---

> **Crediti:** diverse skill sono ispirate a [mattpocock/skills](https://github.com/mattpocock/skills) di Matt Pocock (MIT). Vedi [CREDITS](https://github.com/fmanconi/agent-ops-kit/blob/main/CREDITS.md).

## Perché questo kit (in 30 secondi)

Lavorare con una sola chat IA è semplice. Far convivere **più strumenti insieme** (Claude Code, OpenAI Codex, Antigravity/Gemini, Cursor, GitHub Copilot) su progetti reali senza duplicare istruzioni, dimenticare vincoli o bruciare token richiede un sistema minimo ma rigoroso:

1. **Architettura a 5 strati (`Single Source of Truth`):**
   - `PROFILE.md` + `OBJECTIVES.md` (`≤ 80` righe) per direzione e vincoli;
   - `AGENTS.md` (`< 100` righe) come fonte unica, con wrapper sottili `CLAUDE.md` / `GEMINI.md` e schede locali `CONTEXT.md` (`~20` righe);
   - Skill portabili `SKILL.md` (`agentskills.io`) collegate via symlink/junction;
   - Guardrail deterministici in Python stdlib (`hooks/guard_pretool.py`, `hooks/check_secrets.py`);
   - Stato automatico zero-IA (`hooks/sync_stato.py`).
2. **Orchestrazione *Cervello vs Braccio*:** letture lunghe (>100 pagine), ricerca e architettura stanno nel ramo di regia/analisi (`HANDOFF.md`); l'implementazione chirurgica e i test nel runner di codice con prompt compatti per massimizzare la prompt cache.
3. **Pattern esterni selezionati senza bloat:** `AGENTS.md`, `Agent Skills`, *Verification Loop* a 6 fasi (`Local Checks` vs `Target Acceptance`), *Plan Handoff* `RED → GREEN`, *Config Protection* (impedisce di indebolire i linter) e blocco `--no-verify`.

---

**Parti da zero?** Leggi [Primi passi](primi-passi.md): un primo prompt da incollare, le IA principali a confronto e come integrarle con VS Code e Antigravity.

---

## Novità (v1.1.0): note dal campo

Aggiunta la sezione 6 della guida inglese, qui in sintesi:

- **Report scritti da script, non dal modello.** Due soli tipi: controlli automatici di verità (percorsi citati che non esistono più, file di radice oltre il tetto, repo rimasti su un ramo d'agente, cartelle senza `CONTEXT.md`, voci «In corso» ferme) che stampano `OK` o le righe da sistemare; e fotografie datate di fine fase, mai a calendario.
- **Quattro regole per ogni numero:** esce da uno script; la soglia si scrive *prima* del risultato (con dispersione se c'è campionamento: dentro il rumore si scrive «non stabilito»); un report non si riscrive, se ne fa uno nuovo; sorgente Markdown, PDF solo in uscita.
- **Cinque guardie per i progetti sempre accesi:** logica pura con confini tra strati verificati da test; fixture sintetiche congelate per le migrazioni dei dati; budget di durata, RAM e timeout nei test; soglie in configurazione con unità e perché; prove di invarianti.
- **Abitudini piccole che rendono:** file dei vicoli ciechi; chiudere la sessione scrivendo nel piano; un solo comando di avvio nella scheda; con più agenti sullo stesso repo mai `git add -A` e staging+commit nello stesso comando; controllare junction/symlink prima di scrivere in cartelle sincronizzate; su Windows attenzione a CRLF, ai backslash negli heredoc e a `Move-Item` con l'editor aperto; errori di certificato → `cafile`, mai SSL spento; deleghe con CLI one-shot (`claude -p`) e brief chirurgico.

> Il PDF italiano è ancora quello della v1.0.0; la sezione 6 completa è nel [PDF inglese](../Agent-Ops-Kit-Guide.pdf).

---

## Avvio rapido con i file del kit

```bash
git clone https://github.com/fmanconi/agent-ops-kit.git
cd agent-ops-kit

# 1. Verifica test e assenza segreti
python -m unittest discover -s tests -v
python hooks/check_secrets.py --git

# 2. Prova isolata in ./demo-workspace senza toccare nulla
python scripts/bootstrap.py --demo

# 3. Applica al tuo workspace reale (non sovrascrive file esistenti)
python scripts/bootstrap.py --target /percorso/workspace --harnesses claude codex gemini --mode symlink
```

Per leggere tutta la guida approfondita con diagrammi, tabelle comparative e template pronti da copiare, scarica il PDF: **[Guida-Integrazione-IA-Efficiente.pdf](Guida-Integrazione-IA-Efficiente.pdf)**.

Se vuoi far fare tutta la configurazione direttamente alla tua IA (Claude Code, Codex, Gemini, Cursor o Copilot), usa il pacco istruzioni dedicato in [`agent-setup/`](https://github.com/fmanconi/agent-ops-kit/tree/main/agent-setup) (include il prompt pronto in italiano in `PROMPT-PACK.md`).
