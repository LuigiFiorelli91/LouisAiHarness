# LouisAiHarness — AI Harness Universale per Sviluppo Software con Agenti AI

**LouisAiHarness** è un **AI Harness generico, auto-contenuto e verificabile**, progettato per trasformare qualsiasi agente AI di coding (Claude Code, Codex, Cursor, Windsurf, GitHub Copilot, Antigravity, Gemini CLI, OpenCode, ecc.) da semplice generatore di codice in un **team ingegneristico disciplinato**.

L'idea è semplicissima: **copi e incolli un'unica cartella (`harness/`)** in un repository vuoto (o già esistente), descrivi la tua idea in `request.md`, la rifinisci con l'assistente guidato `check-request.md` e lanci `start.md` per progettare, costruire, verificare e far evolvere la tua applicazione in modo ordinato e ripetibile.

> **In breve, cosa ti offre:**
> - **1 sola cartella da copiare (`harness/`):** la root del tuo progetto rimane 100% pulita per il codice applicativo.
> - **Universale:** indipendente da linguaggio, framework, tipo di app (Web, Mobile, Desktop, API, CLI, Bot, SaaS, app AI) e agente AI.
> - **Stateful tra sessioni:** memoria persistente (`progress.md`, `features.json`, `lessons-learned.md`) e caricamento mirato (*Context Map*) per evitare perdita di contesto.
> - **Verificabile meccanicamente:** script deterministico zero-dipendenze (`validate_harness.py`), verifica runtime reale, guardrail anti-test-gaming e review indipendente (*Adversarial QA*).

---

## Indice

1. [Guida Rapida (Quick Start in 4 Passi)](#guida-rapida-quick-start-in-4-passi)
2. [A Cosa Serve Davvero](#a-cosa-serve-davvero)
3. [Cosa Fa e Come Funziona](#cosa-fa-e-come-funziona)
4. [Profili di Complessità](#profili-di-complessità)
5. [Meccanismi di Qualità, Sicurezza e Guardrail](#meccanismi-di-qualità-sicurezza-e-guardrail)
6. [Validazione Meccanica Deterministica](#validazione-meccanica-deterministica)
7. [Anatomia Completa del Repository](#anatomia-completa-del-repository)
8. [Golden Example Incluso](#golden-example-incluso)
9. [Domande Frequenti (FAQ)](#domande-frequenti-faq)
10. [Licenza](#licenza)

---

## Guida Rapida (Quick Start in 4 Passi)

### Passo 1 — Copia e incolla **solo la cartella `harness/`** nel tuo repository
Crea un nuovo repository vuoto (oppure aprine uno già esistente) e incollaci dentro l'intera cartella [`harness/`](./harness/):

```text
mio-nuovo-progetto/
└── harness/                  <-- Unica cartella da copiare e incollare
    ├── request.md            <-- 1) Qui descrivi la tua idea
    ├── check-request.md      <-- 2) Assistente AI per compilare e validare request.md
    ├── start.md              <-- 3) Avvia progettazione, bootstrap e sviluppo
    ├── mockup/               <-- (Opzionale) inserisci qui schizzi o wireframe
    ├── specs/                <-- 10 specifiche SSOT (compilate dall'AI)
    ├── state/                <-- Memoria operativa (progress, features, lessons-learned)
    ├── protocols/            <-- Review indipendente e Change Request / Bugfix
    ├── prompts/              <-- Prompt pronti copia-incolla per ogni fase
    ├── templates/            <-- AGENTS.md, CLAUDE.md, copilot-instructions.md
    └── scripts/              <-- Validatore automatico (validate_harness.py)
```

> Non serve copiare altro nella root: al primo avvio, `harness/start.md` installa automaticamente nella root del tuo progetto `AGENTS.md`, `CLAUDE.md` e `.github/copilot-instructions.md` prendendoli da `harness/templates/`.

### Passo 2 — Modifica `harness/request.md` *(anche in bozza)*
Apri [`harness/request.md`](./harness/request.md) e descrivi cosa vuoi costruire:
- Compila almeno le sezioni **`[OBBLIGATORIO]`** (1–6) e scegli il **Profilo Harness** (`LITE`, `STANDARD` o `FULL`).
- Non serve scrivere in linguaggio tecnico: su qualsiasi scelta tecnica o dubbio scrivi semplicemente **`proponi tu`**.
- Se hai schizzi, wireframe o screenshot (anche in bianco e nero), mettili in [`harness/mockup/`](./harness/mockup/mockup.md): l'AI li userà come guida generale di layout ottimizzandoli per UX, responsive e accessibilità.
- Se preferisci farti intervistare **da zero**, puoi anche saltare la compilazione manuale e passare direttamente al Passo 3.

### Passo 3 — Lancia `harness/check-request.md` *(Check e compilazione guidata)*
Apri il tuo agente AI e incolla:

```text
Leggi `harness/check-request.md` e aiutami a compilare e validare `harness/request.md`.
```

Cosa fa l'AI in questo passo:
1. Esegue il controllo meccanico `python harness/scripts/validate_harness.py --mode request --strict-warnings`.
2. Ti mostra una tabella di diagnosi rapida (cosa è completo, cosa manca, cosa è vago).
3. Segnala eventuali MVP sovradimensionati o scelte incoerenti (*Challenge & Defer*, es. budget `0 €` con alta disponibilità 24/7).
4. Ti intervista a blocchi brevi (3–5 domande per volta, sempre con **Opzione A Raccomandata**).
5. **Compila e ripulisce direttamente `harness/request.md`** (senza scrivere codice né specifiche tecniche) finché il validatore non dà **semaforo verde (`0` errori, `0` warning)**.

### Passo 4 — Lancia `harness/start.md` *(Specifiche → Sviluppo)*
Quando `request.md` è pronto, invia al tuo agente AI:

```text
Leggi `harness/start.md` e `harness/request.md` e avvia il progetto.
```

Cosa succede da qui in poi:
1. **Auto-bootstrap:** crea `AGENTS.md`, `CLAUDE.md` e `.github/copilot-instructions.md` nella root del tuo repo (se assenti).
2. **Progettazione ordinata (Fase 1):** compila solo i file pertinenti in `harness/specs/` secondo il Profilo (`LITE`/`STANDARD`/`FULL`), inizializza `harness/state/features.json` e `harness/state/progress.md`, esegue `validate_harness.py --mode all` e ti presenta un **Riepilogo Esecutivo** chiaro (stack, decisioni ADR, assunzioni, roadmap milestone).
3. **Sviluppo incrementale (Fase 2):** appena dai l'OK al riepilogo, l'AI marca le specifiche `APPROVATO` e **costruisce l'applicazione nella root del repository una milestone alla volta**, verificando lint, typecheck, test, migrazioni, build e funzionamento reale a runtime prima di passare alla milestone successiva.

### E nelle sessioni successive?
Quando chiudi la chat, cambi strumento/modello o vuoi far evolvere l'app:
- **Riprendere lo sviluppo:** rilancia `Leggi harness/start.md e continua dalla milestone corrente` (oppure usa [`harness/prompts/03-resume-development.md`](./harness/prompts/03-resume-development.md)).
- **Far controllare una milestone a un verificatore indipendente:** apri una **nuova chat pulita** e usa [`harness/prompts/04-milestone-review.md`](./harness/prompts/04-milestone-review.md).
- **Aggiungere una nuova feature dopo la v1:** usa [`harness/prompts/05-change-request.md`](./harness/prompts/05-change-request.md).
- **Correggere un bug senza regressioni:** usa [`harness/prompts/06-bugfix.md`](./harness/prompts/06-bugfix.md).
- **Applicare l'harness a un progetto già esistente (Brownfield):** usa [`harness/prompts/00-brownfield-discovery.md`](./harness/prompts/00-brownfield-discovery.md).

---

## A Cosa Serve Davvero

Quando si sviluppa software con agenti AI senza struttura (*vibe coding*), compaiono quasi sempre gli stessi 6 problemi strutturali. **LouisAiHarness** nasce per eliminarli alla radice:

| Problema tipico con gli agenti AI | Come lo risolve `LouisAiHarness` |
|---|---|
| **Ambiguità e invenzioni silenziose:** l'AI indovina nomi di campi, permessi, stack o regole di business | **Spec-Driven SSOT (`harness/specs/`):** ogni decisione ha un unico file padrone + protocollo **Challenge & Defer** e **Confini di Autonomia** espliciti |
| **Perdita di memoria tra chat/sessioni:** chiudi la chat e il nuovo agente non sa cosa è fatto o cosa si era rotto | **Stato persistente (`harness/state/`):** `progress.md` (handoff), `features.json` (requisiti verificati) e `lessons-learned.md` (trappole già risolte) |
| **Context Rot:** caricare decine di documenti tutti insieme satura la finestra di contesto e fa dimenticare le regole | **Context Map (Progressive Disclosure):** ogni task carica solo i 2–4 file strettamente pertinenti |
| **Auto-certificazione e Test Gaming:** l'AI dice *"tutto fatto"* ma ha skippato test, messo `any` o lasciato `[...]` | **Validazione meccanica (`validate_harness.py`)** + divieto assoluto di `.skip`/mock fittizi + blocco su `features.json` senza evidenze reali |
| **Confirmation Bias:** chi scrive il codice è pessimo nel trovare i propri bug di sicurezza o UX | **Separazione Ruoli (`review-protocol.md`):** un agente Reviewer in sola lettura fa audit adversarial e rilascia `PASS` o `CHANGES REQUESTED` |
| **Loop infiniti di debug e Spec Drift:** l'AI tenta patch casuali all'infinito e dopo la v1 codice e doc divergono | **Circuit Breaker** (stop e diagnosi dopo 3 fallimenti sullo stesso errore) + **Fase 3** (`CR-XXX`, `BUG-XXX` *test-first* e *Spec-Drift Audit*) |

---

## Cosa Fa e Come Funziona

L'harness governa l'intero ciclo di vita del software in **4 fasi** coordinate da [`harness/start.md`](./harness/start.md):

```text
[PREPARAZIONE]
  Copia `harness/` nel repo -> Compila `harness/request.md` -> Rifinisci con `harness/check-request.md`
          │
          ▼
[FASE 0 — BROWNFIELD (solo se esiste già codice)]
  Discovery in sola lettura -> Popola `harness/specs/` (As-Is) e `harness/state/` -> Conferma utente
          │
          ▼
[FASE 1 — SPECIFICA E PROGETTAZIONE (via `harness/start.md`)]
  Auto-bootstrap entrypoint root (AGENTS.md, CLAUDE.md, Copilot)
  -> Verifica `request.md` -> Compila i 10 file SSOT in `harness/specs/` (secondo Profilo)
  -> Inizializza `harness/state/features.json` & `progress.md`
  -> Audit incrociato + `validate_harness.py --mode all` -> Approvazione utente
          │
          ▼
[FASE 2 — SVILUPPO INCREMENTALE, RUNTIME & REVIEW]
  Session Boot -> Context Map -> 1 Milestone alla volta -> Comandi verifica + Verifica Runtime Reale
  -> Adversarial QA Gate (`review-protocol.md`) -> Bump versione & Changelog -> Handoff (`progress.md`)
          │
          ▼
[FASE 3 — MANUTENZIONE ED EVOLUZIONE POST-MVP]
  Change Request (`CR-XXX`) con Impact Analysis SSOT | Bugfix (`BUG-XXX`) Regression-Test-First | Spec-Drift Audit
```

### Dettaglio delle 4 Fasi

1. **Fase 0 — Discovery Brownfield *(progetti già esistenti)*:**
   Se incolli `harness/` in una codebase già avviata, l'AI ispeziona codice, dipendenze, schema DB, endpoint e CI **in sola lettura** e fotografa fedelmente lo stato reale (*As-Is*) dentro `harness/specs/`, senza imporre riscritture distruttive, prima di pianificare qualsiasi evoluzione (*To-Be*).
2. **Fase 1 — Specifiche SSOT e Coerenza Incrociata:**
   L'AI compila in ordine di dipendenza fino a **10 documenti di specifica** (da `functional-spec.md` fino a `implementation-plan.md`), mantenendo un unico padrone per ogni informazione (SSOT). Nessun file viene eliminato se non serve (es. frontend per una CLI): viene marcato esplicitamente `Stato: NON APPLICABILE` con motivazione. Prima dell'approvazione, gira il controllo incrociato + `validate_harness.py --mode all`.
3. **Fase 2 — Motore di Esecuzione Multi-Sessione:**
   - **Session Boot:** all'inizio di ogni sessione l'AI legge `progress.md`, `features.json`, `lessons-learned.md`, controlla `git status`/`git log` e verifica che i test esistenti siano verdi.
   - **Context Map:** carica solo le specifiche utili al task (es. DB → `database-schema.md`; UI → `design-spec.md` + `architecture-frontend.md`; API → `api-spec.md` + `security.md`).
   - **Verifica Runtime Reale:** una milestone non è finita quando "compila" — il backend va avviato verificando `/health/ready` e migrazioni `up -> down -> up`; il frontend va verificato su browser/Playwright (Mobile `375px` + Desktop `1280px+`, zero errori console/network); una CLI va eseguita verificando `stdout`, `stderr` ed exit code.
   - **Adversarial QA Gate:** in una sessione separata o tramite subagent, un **Reviewer indipendente** (sola lettura) verifica `git diff`, specifiche, sicurezza/IDOR, assenza di test gaming e runtime, emettendo un report `PASS` o `CHANGES REQUESTED`.
   - **Session Close (Handoff):** a fine sessione l'AI lascia il repo verde, aggiorna versione, changelog, `implementation-plan.md`, `features.json`, `progress.md` (con il *Next Action* esatto) e `lessons-learned.md`.
4. **Fase 3 — Evoluzione Post-MVP:**
   - **Change Request (`CR-XXX`):** micro-template in [`harness/protocols/change-request.md`](./harness/protocols/change-request.md) che individua quali dei 10 file SSOT sono impattati, aggiorna solo quelli, aggiunge i nuovi requisiti a `features.json` e implementa con test e bump di versione.
   - **Bugfix Strutturato (`BUG-XXX`):** obbligo di scrivere prima un **test di regressione che fallisce (`RED`)**, individuare la causa radice, applicare il fix minimale fino a `GREEN`, fare bump `PATCH` e salvare la trappola in `lessons-learned.md`.
   - **Spec-Drift Audit:** controllo periodico per individuare e riallineare eventuali scostamenti tra codice reale e `harness/specs/`.

---

## Profili di Complessità

Per adattarsi sia a uno script da 300 righe sia a un SaaS enterprise senza burocrazia inutile, `LouisAiHarness` supporta 3 profili selezionabili in `harness/request.md`:

| Profilo | Ideale per | File compilati in `harness/specs/` | Sicurezza tipica | Milestone | Review Indipendente |
|---|---|---|---|---|---|
| **`LITE`** | PoC, CLI, script, micro-tool locale | `functional-spec` (snello), `coding-standards`, `implementation-plan` (+ DB/API/Infra solo se servono; il resto `NON APPLICABILE`) | Preset A *(o B se esposto)* | 1–3 condensate | Consigliata prima del rilascio |
| **`STANDARD`** | MVP, Web App, Mobile App, API, SaaS | Tutti i documenti applicabili al tipo di app | Preset B | 4–6 (`M0`–`M5`) | Su milestone critiche + obbligatoria pre-rilascio |
| **`FULL`** | Enterprise, dati sanitari/finanziari, multi-tenant critico | Tutti i documenti completi + NFR/DR/compliance rigorosi | Preset C | Granulari con gate dedicati | **Obbligatoria alla fine di ogni milestone** |

---

## Meccanismi di Qualità, Sicurezza e Guardrail

### 1. Confini di Autonomia (*Human-in-the-Loop*)
Definiti in [`harness/start.md`](./harness/start.md) (Sezione 9.4):
- **Autonomo:** scrivere codice e test della milestone corrente, eseguire lint/typecheck/test/build/migrazioni locali, aggiornare versione, changelog e `harness/state/*`.
- **Conferma preventiva obbligatoria:** aggiungere librerie fuori specifica, cambiare architettura/contratti API/schema DB, modificare migrazioni già rilasciate, comandi distruttivi (`DROP`, `reset --hard`, `push --force`), segreti/DNS/deploy in produzione, refactoring fuori perimetro.

### 2. Guardrail Anti-Test-Gaming e Circuit Breaker
- **No Test Gaming:** vietato saltare test (`.skip`, `xit`, `@pytest.mark.skip`), commentare assertion, abbassare soglie di coverage/lint o abusare di `any`/`@ts-ignore`/`# type: ignore`. Inoltre `validate_harness.py` **blocca** qualsiasi requisito marcato `verified` in `features.json` privo di evidenze reali (`tests` o `runtimeCheck`).
- **Circuit Breaker (regola dei 3 tentativi):** se lo stesso errore fallisce per 3 volte consecutive, l'AI si ferma, produce una diagnosi della causa radice con 2 opzioni di uscita e scala all'utente invece di fare tentativi casuali.

### 3. Standard Database, Sicurezza, Design, AI/LLM e Versioning
- **Database di default** *(salvo deroga confermata dall'utente)*: chiavi primarie intere (`BIGINT`/`INTEGER`), colonne automatiche `created_at` e `updated_at` gestite a livello DB (default + trigger/`ON UPDATE`), **migrazioni append-only idempotenti** scrivibili/modificabili a mano con coppia **`up` e `down` retrocompatibili** (*expand-and-contract*) e verifica del ciclo `up -> down -> up`.
- **Sicurezza guidata (Preset A–D):** matrice permessi RBAC/ABAC default-deny, test negativi obbligatori (`401`/`403`/IDOR), OWASP Top 10 + sicurezza upload e LLM, gestione deroghe esplicite.
- **Design System & Mockup:** `design-spec.md` definisce token concreti (colori, tipografia, spacing, stati UI, contrasto WCAG, motion) separati dall'implementazione tecnica in `architecture-frontend.md`; i mockup in `harness/mockup/` fungono da guida flessibile ottimizzabile.
- **App con AI / LLM:** sezione dedicata in `architecture-backend.md` (prompt versioning, structured outputs, fallback modelli, budget token/costi e dataset di evals) + contromisure prompt injection/PII in `security.md`.
- **Versionamento continuo & Changelog:** versione SemVer aggiornata ad ogni modifica (esposta via `/health`, `--version` o UI) e changelog configurabile (es. `CHANGELOG.md` o `changelog.json` strutturato con *versione, data, titolo ed elenco puntato*).

---

## Validazione Meccanica Deterministica

Lo script [`harness/scripts/validate_harness.py`](./harness/scripts/validate_harness.py) utilizza solo la libreria standard Python 3.8+ (**zero dipendenze da installare**) e verifica oggettivamente:
- completezza delle sezioni `[OBBLIGATORIO]` di `harness/request.md` (ignorando sottosezioni `[CONSIGLIATO]`/`[FACOLTATIVO]` e checkbox non selezionate);
- esistenza di tutti i 10 file in `harness/specs/`, validità dell'intestazione `Stato:` (`BOZZA` / `APPROVATO` / `NON APPLICABILE`) e assenza di segnaposto residui (`[...]`, `[da compilare]`, `[es. ...]`, `[YYYY-MM-DD]`);
- tracciabilità incrociata: ogni requisito `MVP` (`FR-XXX`) di `functional-spec.md` deve essere assegnato in `implementation-plan.md` e tracciato in `harness/state/features.json`; ogni `ADR-XXX` citato deve esistere nel registro ADR;
- validità di `harness/state/features.json`, controllo **Anti-Test-Gaming** (blocco se `verified` senza evidenze) e assenza segnaposto in `harness/state/progress.md`;
- sincronizzazione tra la tabella `.env` di `harness/specs/infrastructure.md` e `.env.example` nella root (quando presente).

### Comandi principali

```bash
# 1. Valida solo harness/request.md (pre-Fase 1 / usato da check-request.md)
python harness/scripts/validate_harness.py --mode request --strict-warnings

# 2. Controllo completo (durante Fase 1: accetta BOZZA come warning)
python harness/scripts/validate_harness.py --mode all

# 3. Modalità stretta per Fase 2 e pipeline CI (blocca anche file ancora in BOZZA)
python harness/scripts/validate_harness.py --mode all --require-approved

# 4. Output JSON strutturato (ideale per agenti AI e automazioni)
python harness/scripts/validate_harness.py --mode all --json

# 5. Testa subito il validatore sul Golden Example incluso nel repo
python harness/scripts/validate_harness.py --root examples/task-tracker-lite --mode all --require-approved --strict-warnings
```

---

## Anatomia Completa del Repository

### A. File nella root di questo repository generico

| Percorso | Ruolo | Va copiato nel nuovo repo? |
|---|---|---|
| [`harness/`](./harness/) | **L'intero AI Harness auto-contenuto** | **Sì — UNICA cartella necessaria** |
| [`examples/task-tracker-lite/`](./examples/task-tracker-lite/README.md) | Golden Example compilato (Profilo `LITE`) + fixture di test | No (solo riferimento) |
| [`AGENTS.md`](./AGENTS.md), [`CLAUDE.md`](./CLAUDE.md), [`.github/copilot-instructions.md`](./.github/copilot-instructions.md) | Entrypoint multi-agente (se usi questo repo come GitHub Template) | Opzionale (`start.md` li copia in automatico da `harness/templates/`) |
| [`README.md`](./README.md), [`LICENSE`](./LICENSE) | Documentazione del repo generico e licenza MIT | No |

### B. Motore Operativo (`harness/`)

| Percorso | Scopo |
|---|---|
| [`harness/request.md`](./harness/request.md) | Input iniziale dell'utente (idea, Profilo Harness, MVP, ruoli, dati, sicurezza, changelog) |
| [`harness/check-request.md`](./harness/check-request.md) | Playbook AI interattivo per compilare, rifinire e validare `request.md` |
| [`harness/start.md`](./harness/start.md) | Playbook master SSOT (Fasi 0, 1, 2, 3, Context Map, Autonomia, Guardrail) |
| [`harness/mockup/mockup.md`](./harness/mockup/mockup.md) | Indice opzionale di wireframe, schizzi e immagini di riferimento |
| [`harness/state/progress.md`](./harness/state/progress.md) | Stato vivo multi-sessione, evidenze ultima verifica e handoff (*Next Action*) |
| [`harness/state/features.json`](./harness/state/features.json) | Registro macchina-leggibile dei requisiti `FR-XXX`/`BR-XXX` e delle evidenze di test |
| [`harness/state/lessons-learned.md`](./harness/state/lessons-learned.md) | Memoria evolutiva di errori risolti, quirk di librerie e correzioni ricevute |
| [`harness/protocols/review-protocol.md`](./harness/protocols/review-protocol.md) | Protocollo QA / Review indipendente in sola lettura (`PASS` / `CHANGES REQUESTED`) |
| [`harness/protocols/change-request.md`](./harness/protocols/change-request.md) | Template operativi Fase 3 per Change Request (`CR-XXX`) e Bugfix (`BUG-XXX`) |
| [`harness/scripts/validate_harness.py`](./harness/scripts/validate_harness.py) | Validatore meccanico deterministico (Python 3 stdlib) |
| [`harness/templates/`](./harness/templates/) | Entrypoint root pronti (`AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`) |

### C. I 10 Documenti di Specifica SSOT (`harness/specs/`)

| Ordine | File | Responsabilità esclusiva (SSOT) |
|---|---|---|
| 1 | [`functional-spec.md`](./harness/specs/functional-spec.md) | Perimetro MVP/Out of Scope, glossario, ruoli, user stories (`FR-XXX`) con Given/When/Then, flussi, macchine a stati, regole (`BR-XXX`), NFR |
| 2 | [`database-schema.md`](./harness/specs/database-schema.md) | DBMS, diagramma ER, entità (PK intere, `created_at`/`updated_at` automatici DB), multi-tenancy, indici, file storage, migrazioni `up`/`down`, seed |
| 3 | [`api-spec.md`](./harness/specs/api-spec.md) | Contratti REST/GraphQL/gRPC/WebSocket/CLI/IPC, payload, paginazione, codici errore, health check, webhook, API esterne |
| 4 | [`security.md`](./harness/specs/security.md) | Preset A–D, threat model, classificazione dati, auth, matrice permessi RBAC/ABAC, OWASP Top 10, sicurezza upload/AI, segreti, audit, compliance |
| 5 | [`architecture-backend.md`](./harness/specs/architecture-backend.md) | Stack server/core, librerie chiave, moduli e confini, layer, errori, transazioni, resilienza, cache, job, AI/LLM & evals (opz.), test backend |
| 6 | [`design-spec.md`](./harness/specs/design-spec.md) | Identità visiva, design tokens, light/dark mode, griglia responsive, catalogo componenti e stati, pattern UX, motion, microcopy, a11y visiva |
| 7 | [`architecture-frontend.md`](./harness/specs/architecture-frontend.md) | Stack client (Web/Mobile/Desktop), librerie, mappa schermate e stati UI, routing, state management, design system, form, a11y tecnica, i18n, test client |
| 8 | [`infrastructure.md`](./harness/specs/infrastructure.md) | Topologia, ambienti, Docker locale, tabella `.env` (SSOT di `.env.example`), container hardening, cloud/IaC, CI/CD, deploy/rollback, backup/DR, osservabilità, costi |
| 9 | [`coding-standards.md`](./harness/specs/coding-standards.md) | Convenzioni, naming, error handling, lint/typecheck, fitness functions, strategia test, Git, versione/changelog, guardrail AI, command contract, DoD |
| 10 | [`implementation-plan.md`](./harness/specs/implementation-plan.md) | Registro ADR, assunzioni/rischi/deroghe, scaffolding, roadmap a milestone verificabili (con runtime & review gate), checklist di consegna finale |

### D. Libreria di Prompt Pronti (`harness/prompts/`)

Indice completo in [`harness/prompts/README.md`](./harness/prompts/README.md):
- [`00-brownfield-discovery.md`](./harness/prompts/00-brownfield-discovery.md) — Discovery *As-Is* su progetto già esistente
- [`01-check-request.md`](./harness/prompts/01-check-request.md) — Compilazione e validazione guidata di `harness/request.md`
- [`02-start-project.md`](./harness/prompts/02-start-project.md) — Lancio `harness/start.md` (specifiche → approvazione → sviluppo)
- [`03-resume-development.md`](./harness/prompts/03-resume-development.md) — Ripresa sviluppo in una nuova sessione/milestone
- [`04-milestone-review.md`](./harness/prompts/04-milestone-review.md) — Review indipendente (*Adversarial QA Gate*)
- [`05-change-request.md`](./harness/prompts/05-change-request.md) — Nuova Change Request (`CR-XXX`) post-MVP
- [`06-bugfix.md`](./harness/prompts/06-bugfix.md) — Bugfix strutturato (*regression test first*)
- [`07-spec-drift-audit.md`](./harness/prompts/07-spec-drift-audit.md) — Audit di riallineamento codice ↔ specifiche

---

## Golden Example Incluso

In [`examples/task-tracker-lite/`](./examples/task-tracker-lite/README.md) trovi un progetto di riferimento completo e già compilato (**`TaskTrack CLI`**, Profilo `LITE`, Python + SQLite) che mostra concretamente:
- come appare un `harness/request.md` rifinito;
- come vengono compilati i file essenziali in `harness/specs/` e marcati `NON APPLICABILE` gli altri;
- come sono popolati `harness/state/progress.md`, `features.json` (con `verificationEvidence` reali) e `lessons-learned.md`;
- come `.env.example` resta sincronizzato con `infrastructure.md`.

Puoi verificarlo subito eseguendo:

```bash
python harness/scripts/validate_harness.py --root examples/task-tracker-lite --mode all --require-approved --strict-warnings
```

---

## Domande Frequenti (FAQ)

- **Con quali agenti AI funziona?**
  Con qualsiasi agente capace di leggere/scrivere file ed eseguire comandi: Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Antigravity, Gemini CLI, OpenCode, ecc. Gli entrypoint `AGENTS.md`, `CLAUDE.md` e `.github/copilot-instructions.md` sono installati automaticamente nella root al primo lancio di `start.md`.
- **Devo compilare 10 documenti lunghissimi anche per un tool piccolo?**
  No: seleziona il **Profilo `LITE`** in `harness/request.md`. L'AI compilerà solo 3 documenti snelli (più DB/API/Infra solo se realmente presenti) e marcherà il resto `NON APPLICABILE — Profilo Lite`.
- **Posso usarlo su un repository che ha già codice?**
  Sì: incolla la cartella `harness/` nel repo esistente e avvia il prompt [`00-brownfield-discovery.md`](./harness/prompts/00-brownfield-discovery.md) per mappare prima lo stato attuale (*As-Is*) senza toccare il codice in produzione.
- **Serve installare dipendenze per usare `validate_harness.py`?**
  No: richiede solo Python 3.8+ (solo libreria standard, nessun `pip install`). Se lavori in un ambiente privo di Python, le stesse regole restano comunque eseguibili tramite le checklist di `harness/start.md`.
- **Cosa succede se il progetto evolve dopo la v1?**
  Non serve ricominciare da capo: usa `05-change-request.md` per le nuove feature, `06-bugfix.md` per i bug con test di regressione obbligatorio e `07-spec-drift-audit.md` per riallineare periodicamente codice e specifiche.

---

## Licenza

Questo progetto è distribuito con licenza **MIT** — vedi [`LICENSE`](./LICENSE) per i dettagli. Puoi riutilizzare, modificare e distribuire liberamente questo harness e i suoi template, mantenendo l'avviso di copyright.
