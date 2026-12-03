# Primi passi: quale IA, dove, e il primo prompt

Guida per chi parte da zero. Prima il prompt da incollare, poi le spiegazioni per capire cosa sta facendo.

[Scarica questa guida in PDF](Primi-Passi-con-le-IA.pdf)

---

## 1. Il primo prompt (copia e incolla)

Apri **una cartella di lavoro** nel tuo editor (per esempio con VS Code: *File → Apri cartella*), avvia la tua IA (Claude Code, Codex, Antigravity, Cursor o Copilot in modalità agente) e incolla:

```text
Sono alle prime armi e voglio impostare un ambiente di lavoro ordinato per usare più IA insieme.
Procedi così, un passo alla volta, e fermati a ogni passo che modifica qualcosa:

0. Prima di tutto, in SOLA LETTURA: dimmi che sistema operativo uso, quali strumenti IA vedi installati
   (claude, codex, gemini/antigravity, cursor, copilot), che linguaggi e strumenti ci sono (git, python, node)
   e come è fatta questa cartella. NON aprire mai file .env, chiavi, token, password o cartelle personali.
1. Scarica https://github.com/fmanconi/agent-ops-kit in una cartella SEPARATA da questa (non dentro il mio lavoro)
   e leggi README.md, agent-setup/README.md e docs/it/primi-passi.md.
2. Spiegami in italiano semplice cosa hai trovato e cosa proponi, con al massimo 5 domande
   (ognuna con la tua raccomandazione e il motivo). Non usare gergo senza spiegarlo.
3. Quando rispondo "ok", crea SOLO file nuovi: AGENTS.md (sotto le 100 righe), una scheda CONTEXT.md per questa
   cartella e ROADMAP.md. Se esiste già un file con quel nome, non sovrascriverlo: mostrami la differenza.
4. Collega le skill del kit agli strumenti che ho davvero (usa scripts/bootstrap.py con --dry-run prima).
5. Verifica tutto con i controlli del kit e dimmi cosa hai controllato davvero e cosa no.
Regole: niente comandi distruttivi, niente installazioni globali senza chiedermelo, niente invio di dati a servizi esterni.
Se non sei sicuro, chiedi.
```

**Perché è fatto così:** parte in sola lettura, tiene il kit fuori dal tuo lavoro, ti fa decidere prima di scrivere e non tocca mai i segreti. Se qualcosa va storto, `git status` ti mostra cosa è cambiato; **fai un commit (o una copia della cartella) prima di cominciare**.

---

## 2. Le IA principali, in breve

Le caratteristiche cambiano ogni mese: controlla sempre le pagine ufficiali per piani, limiti e modelli disponibili. Qui conta il **ruolo** di ognuna.

| Strumento | Cos'è | Dove brilla | Come lo usi |
|---|---|---|---|
| **Claude Code** (Anthropic) | Agente da terminale con estensione per VS Code e JetBrains | Modifiche chirurgiche al codice, lavori lunghi con test, hook e skill | Estensione VS Code oppure `claude` nel terminale; legge `CLAUDE.md` |
| **Codex** (OpenAI) | Agente da terminale, estensione IDE e versione cloud | Compiti ben delimitati, revisione, secondo parere sul codice | CLI o estensione; legge `AGENTS.md` |
| **Antigravity** (Google) | Editor «agent-first» basato su VS Code, con Gemini | Ricerca e pianificazione, documenti lunghi, agenti in parallelo, browser integrato per provare le web app | Si installa come app; apri la cartella e dai l'obiettivo all'agente |
| **Gemini** (Google) | Modelli e CLI a contesto molto lungo | Leggere PDF lunghi, audio, video, grandi quantità di testo | Dentro Antigravity o da CLI; legge `GEMINI.md` |
| **Cursor** | Editor (derivato da VS Code) pensato attorno all'IA | Modifiche rapide su più file, completamento | App; regole nelle sue impostazioni e in `AGENTS.md` |
| **GitHub Copilot** | Assistente dentro VS Code, JetBrains e GitHub | Completamento mentre scrivi, chat, revisione delle pull request | Estensione VS Code |
| **Chat web** (claude.ai, ChatGPT, Gemini) | Conversazione nel browser | Idee, spiegazioni, bozze, domande che non toccano i tuoi file | Nessuna installazione |

**Regola pratica per chi comincia:** una chat web per capire e decidere, **un solo agente nell'editor** per fare, e un secondo strumento solo quando serve un parere diverso o una lettura lunga. Tre agenti attivi insieme da subito moltiplicano i conflitti, non la produttività.

---

## 3. Come integrarle nel flusso di lavoro

### Il posto giusto: VS Code (o un suo derivato)
VS Code è il punto d'incontro: le estensioni di Claude Code, Codex e Copilot ci stanno tutte, e Antigravity e Cursor ne sono derivati e ne riusano le estensioni e le impostazioni. Il tuo flusso diventa: **una cartella → un editor → più IA che leggono gli stessi file di istruzioni.**

### I file di istruzioni sono il vero «collante»
Ogni IA ha un file che legge da sola a inizio sessione:

| Strumento | File letto |
|---|---|
| Codex, Copilot, Cursor, OpenCode e altri | `AGENTS.md` |
| Claude Code | `CLAUDE.md` |
| Gemini / Antigravity | `GEMINI.md` |

Il kit ti fa scrivere **una sola fonte (`AGENTS.md`)** e due file sottili che la richiamano: così non devi tenere regole diverse in tre posti.

### Un flusso quotidiano concreto
1. **Apri la cartella del progetto in VS Code** (o in Antigravity).
2. **Parti dalla scheda**: l'IA legge `AGENTS.md` e `CONTEXT.md`, non esplora a caso.
3. **Pianifica, poi fai.** Per lavori grandi: prima chiedi un piano (e le domande aperte), tu lo approvi, solo dopo si scrive codice.
4. **Fai fare le letture pesanti allo strumento adatto** (PDF lunghi, audio, ricerche → Gemini/Antigravity) e passa al programmatore solo il riassunto con le fonti, in un file `HANDOFF.md`.
5. **Verifica prima di dire «fatto»**: la skill `verification-loop` esegue build, test, controllo segreti e rilettura delle modifiche.
6. **Chiudi la sessione scrivendo nel piano** (`ROADMAP.md`): 30 secondi che rendono la sessione di domani una continuazione.

### Usare Antigravity accanto a Claude Code o Codex
- **Antigravity come «cervello»:** ricerca, confronto di opzioni, lettura di documenti lunghi, bozza del piano. Output: un `HANDOFF.md` con obiettivo, decisioni con fonte, percorsi esatti dei file e test da far passare.
- **Claude Code o Codex come «braccio»:** implementano il piano nel repository, lanciano i test e riportano l'esito reale.
- **Un solo scrittore per volta** sullo stesso repository: chi legge e studia non modifica i file del programmatore. Se due agenti lavorano insieme, ognuno usa un proprio ramo git.

### Quando le IA lavorano da sole: i paletti
Più autonomia dai a un agente, più contano le protezioni **che non dipendono dalla sua buona volontà**: gli hook del kit bloccano le scritture in cartelle protette, i file con segreti, `git commit --no-verify` e le modifiche ai file di configurazione dei linter. Una regola scritta in prosa vale il 95% delle volte; un hook, il 100%.

---

## 4. Errori tipici dei neofiti

- **Incollare nell'IA password, chiavi o dati personali.** Tutto ciò che scrivi o fai leggere può uscire dal tuo computer. I segreti restano in `.env` ignorato da git.
- **Dare accesso a tutto il disco.** Apri una cartella di lavoro, non la radice del disco.
- **Accettare modifiche senza guardarle.** Leggi il diff; se non lo capisci, chiedi una spiegazione prima di accettare.
- **Nessun commit prima di cominciare.** Con git qualunque errore dell'IA si annulla in un comando; senza, no.
- **Un file di istruzioni lunghissimo.** Sotto le 100 righe; i dettagli di una cartella vanno nella sua scheda.
- **Fidarsi di «fatto».** Pretendi l'output dei comandi di verifica, lanciati dopo l'ultima modifica.
- **Installare pacchetti da 300 skill.** Poche skill, scritte bene, valgono più di molte.

---

## 5. Per andare avanti

1. Incolla il prompt della sezione 1 e rispondi alle domande.
2. Leggi la [guida completa](index.md) e il [PDF inglese](../Agent-Ops-Kit-Guide.pdf).
3. Dopo una settimana, riguarda `AGENTS.md`: cancella ciò che l'IA non ha mai avuto bisogno di sapere.
