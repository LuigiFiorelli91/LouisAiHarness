# LouisAiHarness — AI Harness Universale per Sviluppo Software con Agenti AI

**LouisAiHarness** è un **AI Harness generico, multimodello, auto-contenuto e verificabile**, progettato per trasformare qualsiasi agente AI di coding (**Google Antigravity, Anthropic Claude Code, OpenAI Codex / ChatGPT, GitHub Copilot, OpenCode, Gemini CLI, Cursor, Windsurf, Cline, Roo Code**, ecc.) e qualsiasi famiglia di modelli (**Gemini, ChatGPT/GPT, Claude, DeepSeek, Qwen, Llama, ecc.**) da semplice generatore di codice in un **team ingegneristico disciplinato**.

L'idea è semplicissima: **copi e incolli il contenuto della cartella [`template/`](./template/)** nella root di un repository vuoto (o già esistente). Gli **entrypoint multi-agente sono già inclusi nella root di `template/`** (e installabili/verificabili automaticamente anche via `harness/scripts/setup_agents.py`), quindi il tuo agente AI si **aggancia automaticamente fin dal primo messaggio** senza dover ripetere *"leggi AGENTS.md"* ogni volta. Poi descrivi la tua idea in `architecture/request.md`, la rifinisci con `harness/check-request.md` e lanci `harness/start.md` per progettare, costruire, verificare e far evolvere la tua applicazione in modo ordinato e ripetibile.

> **In breve, cosa ti offre:**
> - **Separazione netta (`harness/` 100% stateless vs `architecture/` stato del progetto):** `harness/` è puro motore AI riusabile — puoi aggiornarlo o sostituirlo in blocco in qualsiasi momento senza toccare nulla del tuo progetto. `architecture/` contiene tutto lo stato e la documentazione applicativa, mentre il codice dell'app nasce pulito nella root.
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

### Passo 1 — Copia e incolla il contenuto di [`template/`](./template/) nel tuo repository
Crea un nuovo repository vuoto (oppure aprine uno già esistente) e incollaci nella root tutto il contenuto della cartella [`template/`](./template/) (le 2 cartelle [`harness/`](./template/harness/) e [`architecture/`](./template/architecture/) + gli entrypoint di aggancio automatico per tutti gli strumenti AI):

```text
mio-nuovo-progetto/
├── AGENTS.md                         <-- Auto-hook universale (Codex/ChatGPT, OpenCode, Antigravity, Copilot, Cursor, Windsurf, Cline, Roo, Aider)
├── CLAUDE.md                         <-- Auto-hook Anthropic (Claude Code, Claude Desktop / Agent SDK)
├── GEMINI.md                         <-- Auto-hook Google (Antigravity, Gemini CLI, Gemini Code Assist)
├── .github/copilot-instructions.md   <-- Auto-hook GitHub Copilot (VS Code, JetBrains, CLI, GitHub.com)
├── .cursor/rules/harness.mdc         <-- Auto-hook Cursor (alwaysApply: true)
├── .windsurf/rules/harness.md        <-- Auto-hook Windsurf (trigger: always_on)
├── .clinerules/harness.md            <-- Auto-hook Cline (DeepSeek, Gemini, Claude, GPT, OpenRouter, Ollama)
├── .roo/rules/harness.md             <-- Auto-hook Roo Code (DeepSeek, Gemini, Claude, GPT, OpenRouter, Ollama)
├── harness/                          <-- Motore AI 100% STATELESS (aggiornabile in blocco!)
│   ├── check-request.md              <-- 2) Assistente AI per compilare e validare architecture/request.md
│   ├── security-audit.md             <-- Audit di sicurezza on-demand (Veloce / Medio / Completo) + remediation
│   ├── start.md                      <-- 3) Avvia progettazione, bootstrap e sviluppo
│   ├── protocols/                    <-- Review indipendente e Triage/Change Request
│   ├── prompts/                      <-- Prompt pronti copia-incolla per ogni fase
│   ├── templates/                    <-- Sorgente SSOT di tutti gli entrypoint multi-agente
│   └── scripts/                      <-- setup_agents.py + validate_harness.py
└── architecture/                     <-- Workspace persistente del progetto (stato + architettura)
    ├── request.md                    <-- 1) Qui descrivi la tua idea
    ├── functional-spec.md            <-- I 10 documenti SSOT (compilati dall'AI)
    ├── database-schema.md
    ├── api-spec.md
    ├── security.md
    ├── architecture-backend.md
    ├── design-spec.md
    ├── architecture-frontend.md
    ├── infrastructure.md
    ├── coding-standards.md
    ├── implementation-plan.md
    ├── mockup/                       <-- Mockup utente (o proposte AI) per design e architettura
    │   └── mockup.md
    ├── changes/                      <-- Storico (HISTORY.md) + piani persistenti CR-XXX / BUG-XXX
    │   └── HISTORY.md
    └── state/                        <-- Memoria operativa del progetto (multi-sessione)
        ├── progress.md
        ├── features.json
        └── lessons-learned.md
```

> **Aggancio 100% automatico (zero "leggi AGENTS.md"):** copiando il contenuto di `template/`, tutti gli entrypoint sono già pronti nella root. Se invece copi solo `harness/` e `architecture/` in un repo già esistente, al primo avvio `harness/start.md` esegue `python harness/scripts/setup_agents.py` per installare solo gli entrypoint mancanti senza sovrascrivere eventuali file già personalizzati.

#### Compatibilità Multi-Strumento e Multi-Modello

| Strumento / Agente AI | File agganciato automaticamente | Modelli supportati |
|---|---|---|
| **Google Antigravity / Gemini CLI / Gemini Code Assist** | `GEMINI.md` + `AGENTS.md` | Gemini (e modelli configurati in Antigravity) |
| **Anthropic Claude Code / Claude Desktop / Agent SDK** | `CLAUDE.md` | Claude (Opus, Sonnet, Haiku) |
| **OpenAI Codex (CLI, IDE, ChatGPT Cloud)** | `AGENTS.md` | ChatGPT / GPT / o-series |
| **OpenCode** | `AGENTS.md` *(fallback `CLAUDE.md`)* | Gemini, ChatGPT/GPT, Claude, DeepSeek, Qwen, Llama, Ollama |
| **GitHub Copilot (VS Code, JetBrains, CLI, Web)** | `.github/copilot-instructions.md` + `AGENTS.md` | GPT/ChatGPT, Claude, Gemini, BYOK (DeepSeek, ecc.) |
| **Cursor** | `.cursor/rules/harness.mdc` + `AGENTS.md` | Claude, GPT/ChatGPT, Gemini, DeepSeek |
| **Windsurf** | `.windsurf/rules/harness.md` + `AGENTS.md` | Claude, GPT/ChatGPT, Gemini, DeepSeek |
| **Cline / Roo Code** | `.clinerules/harness.md` / `.roo/rules/harness.md` + `AGENTS.md` | DeepSeek, Gemini, Claude, GPT, OpenRouter, Ollama |

### Passo 2 — Modifica `architecture/request.md` *(anche in bozza)*
Apri [`architecture/request.md`](./template/architecture/request.md) e descrivi cosa vuoi costruire:
- Compila almeno le sezioni **`[OBBLIGATORIO]`** (1–6) e scegli il **Profilo Harness** (`LITE`, `STANDARD` o `FULL`).
- Non serve scrivere in linguaggio tecnico: su qualsiasi scelta tecnica o dubbio scrivi semplicemente **`proponi tu`**.
- Se hai schizzi, wireframe o screenshot (anche in bianco e nero), mettili in [`architecture/mockup/`](./template/architecture/mockup/mockup.md): l'AI li userà per scrivere architettura e design ottimizzandoli per UX, responsive e accessibilità. Se non ne inserisci, **anche l'AI può proporre mockup lì dentro** prima dello sviluppo.
- Se preferisci farti intervistare **da zero**, puoi anche saltare la compilazione manuale e passare direttamente al Passo 3.

### Passo 3 — Lancia `harness/check-request.md` *(Check e compilazione guidata)*
Apri il tuo agente AI e incolla:

```text
Leggi `harness/check-request.md` e aiutami a compilare e validare `architecture/request.md`.
```

Cosa fa l'AI in questo passo:
1. Esegue il controllo meccanico `python harness/scripts/validate_harness.py --mode request --strict-warnings`.
2. Ti mostra una tabella di diagnosi rapida (cosa è completo, cosa manca, cosa è vago).
3. Segnala eventuali MVP sovradimensionati o scelte incoerenti (*Challenge & Defer*, es. budget `0 €` con alta disponibilità 24/7).
4. Ti intervista a blocchi brevi (3–5 domande per volta, sempre con **Opzione A Raccomandata**).
5. **Compila e ripulisce direttamente `architecture/request.md`** (senza scrivere codice né specifiche tecniche) finché il validatore non dà **semaforo verde (`0` errori, `0` warning)**.

### Passo 4 — Lancia `harness/start.md` *(Specifiche → Sviluppo)*
Quando `request.md` è pronto, invia al tuo agente AI:

```text
Leggi `harness/start.md` e `architecture/request.md` e avvia il progetto.
```

Cosa succede da qui in poi:
1. **Auto-bootstrap:** verifica e installa eventuali entrypoint multi-agente mancanti nella root (`python harness/scripts/setup_agents.py`: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/harness.mdc`, `.windsurf/rules/harness.md`, `.clinerules/harness.md`, `.roo/rules/harness.md`).
2. **Progettazione ordinata (Fase 1):** compila solo i file pertinenti in `architecture/` secondo il Profilo (`LITE`/`STANDARD`/`FULL`), inizializza `architecture/state/features.json` e `architecture/state/progress.md`, esegue `validate_harness.py --mode all` e ti presenta un **Riepilogo Esecutivo** chiaro (stack, decisioni ADR, assunzioni, roadmap milestone).
3. **Sviluppo incrementale (Fase 2):** appena dai l'OK al riepilogo, l'AI marca le specifiche `APPROVATO` e **costruisce l'applicazione nella root del repository una milestone alla volta**, verificando lint, typecheck, test, migrazioni, build e funzionamento reale a runtime prima di passare alla milestone successiva.

### E nelle sessioni successive (Ulteriori Sviluppi e Manutenzione)?
L'harness funziona in modo continuo **sia per lo sviluppo iniziale sia per ogni modifica successiva**:
- **Riprendere una milestone in corso:** rilancia `Leggi harness/start.md e continua dalla milestone corrente` (o [`03-resume-development.md`](./template/harness/prompts/03-resume-development.md)).
- **Chiedere nuove feature, modifiche o fix (Triage Autonomo):** l'AI decide **autonomamente** come procedere (`harness/start.md` Sezione 10.0):
  - **Modifica piccola (`SMALL`):** singolo modulo, nessun cambio DB/API breaking/sicurezza/infra → la **esegue direttamente** (con test, bump versione/changelog e 1 riga nello storico [`architecture/changes/HISTORY.md`](./template/architecture/changes/HISTORY.md)).
  - **Modifica complessa (`COMPLEX`):** DB/migrazioni, nuovi endpoint/contratti, sicurezza, multi-modulo o nuove feature → **salva prima un piano persistito** in `architecture/changes/CR-XXX-<slug>.md` (o `BUG-XXX-<slug>.md`), chiede conferma, aggiorna i file impattati in `architecture/`, implementa e registra il link nello storico [`architecture/changes/HISTORY.md`](./template/architecture/changes/HISTORY.md) (senza mai eliminare i piani completati).
- **Far controllare una milestone a un verificatore indipendente:** apri una **nuova chat pulita** e usa [`harness/prompts/04-milestone-review.md`](./template/harness/prompts/04-milestone-review.md).
- **Eseguire un audit di sicurezza completo sul repository in qualsiasi momento:** lancia [`harness/security-audit.md`](./template/harness/security-audit.md) (scegliendo controllo `VELOCE`, `MEDIO` o `COMPLETO`, oppure usa [`harness/prompts/08-security-audit.md`](./template/harness/prompts/08-security-audit.md)).
- **Applicare l'harness a un progetto già esistente (Brownfield):** usa [`harness/prompts/00-brownfield-discovery.md`](./template/harness/prompts/00-brownfield-discovery.md).

---

## A Cosa Serve Davvero

Quando si sviluppa software con agenti AI senza struttura (*vibe coding*), compaiono quasi sempre gli stessi 6 problemi strutturali. **LouisAiHarness** nasce per eliminarli alla radice:

| Problema tipico con gli agenti AI | Come lo risolve `LouisAiHarness` |
|---|---|
| **Ambiguità e invenzioni silenziose:** l'AI indovina nomi di campi, permessi, stack o regole di business | **Spec-Driven SSOT (`architecture/`):** ogni decisione ha un unico file padrone + protocollo **Challenge & Defer** e **Confini di Autonomia** espliciti |
| **Perdita di memoria tra chat/sessioni:** chiudi la chat e il nuovo agente non sa cosa è fatto o cosa si era rotto | **Stato persistente (`architecture/state/`):** `progress.md` (handoff), `features.json` (requisiti verificati) e `lessons-learned.md` (trappole già risolte) |
| **Context Rot:** caricare decine di documenti tutti insieme satura la finestra di contesto e fa dimenticare le regole | **Context Map (Progressive Disclosure):** ogni task carica solo i 2–4 file strettamente pertinenti |
| **Auto-certificazione e Test Gaming:** l'AI dice *"tutto fatto"* ma ha skippato test, messo `any` o lasciato `[...]` | **Validazione meccanica (`validate_harness.py`)** + divieto assoluto di `.skip`/mock fittizi + blocco su `features.json` senza evidenze reali |
| **Confirmation Bias:** chi scrive il codice è pessimo nel trovare i propri bug di sicurezza o UX | **Separazione Ruoli (`review-protocol.md`):** un agente Reviewer in sola lettura fa audit adversarial e rilascia `PASS` o `CHANGES REQUESTED` |
| **Loop infiniti di debug e Spec Drift:** l'AI tenta patch casuali all'infinito e dopo la v1 codice e doc divergono | **Circuit Breaker** (stop e diagnosi dopo 3 fallimenti sullo stesso errore) + **Fase 3** (`CR-XXX`, `BUG-XXX` *test-first* e *Spec-Drift Audit*) |

---

## Cosa Fa e Come Funziona

L'harness governa l'intero ciclo di vita del software in **4 fasi** coordinate da [`harness/start.md`](./template/harness/start.md):

```text
[PREPARAZIONE]
  Copia `harness/` + `architecture/` nel repo -> Compila `architecture/request.md` -> Rifinisci con `harness/check-request.md`
          │
          ▼
[FASE 0 — BROWNFIELD (solo se esiste già codice)]
  Discovery in sola lettura -> Popola `architecture/` (As-Is) e `architecture/state/` -> Conferma utente
          │
          ▼
[FASE 1 — SPECIFICA E PROGETTAZIONE (via `harness/start.md`)]
  Auto-bootstrap entrypoint multi-agente (AGENTS.md, CLAUDE.md, GEMINI.md, Copilot, Cursor, Windsurf, Cline, Roo)
  -> Verifica `request.md` -> Compila i 10 file SSOT in `architecture/` (secondo Profilo)
  -> Inizializza `architecture/state/features.json` & `progress.md`
  -> Audit incrociato + `validate_harness.py --mode all` -> Approvazione utente
          │
          ▼
[FASE 2 — SVILUPPO INCREMENTALE, RUNTIME & REVIEW]
  Session Boot -> Context Map -> 1 Milestone alla volta -> Comandi verifica + Verifica Runtime Reale
  -> Adversarial QA Gate (`review-protocol.md`) -> Bump versione & Changelog -> Handoff (`progress.md`)
          │
          ▼
[FASE 3 — ULTERIORI SVILUPPI, TRIAGE AUTONOMO E STORICO CONTINUO]
  Triage autonomo AI: SMALL (esecuzione diretta + HISTORY.md) | COMPLEX (piano persistito in `architecture/changes/CR-XXX-*.md` -> conferma -> update `architecture/` -> esecuzione -> `HISTORY.md`) | Spec-Drift Audit
```

### Dettaglio delle 4 Fasi

1. **Fase 0 — Discovery Brownfield *(progetti già esistenti)*:**
   Se incolli `harness/` in una codebase già avviata, l'AI ispeziona codice, dipendenze, schema DB, endpoint e CI **in sola lettura** e fotografa fedelmente lo stato reale (*As-Is*) dentro `architecture/`, senza imporre riscritture distruttive, prima di pianificare qualsiasi evoluzione (*To-Be*).
2. **Fase 1 — Specifiche SSOT e Coerenza Incrociata:**
   L'AI compila in ordine di dipendenza fino a **10 documenti di specifica** (da `functional-spec.md` fino a `implementation-plan.md`), mantenendo un unico padrone per ogni informazione (SSOT). Nessun file viene eliminato se non serve (es. frontend per una CLI): viene marcato esplicitamente `Stato: NON APPLICABILE` con motivazione. Prima dell'approvazione, gira il controllo incrociato + `validate_harness.py --mode all`.
3. **Fase 2 — Motore di Esecuzione Multi-Sessione:**
   - **Session Boot:** all'inizio di ogni sessione l'AI legge `progress.md`, `features.json`, `lessons-learned.md`, controlla `git status`/`git log` e verifica che i test esistenti siano verdi.
   - **Context Map:** carica solo le specifiche utili al task (es. DB → `database-schema.md`; UI → `design-spec.md` + `architecture-frontend.md`; API → `api-spec.md` + `security.md`).
   - **Verifica Runtime Reale:** una milestone non è finita quando "compila" — il backend va avviato verificando `/health/ready` e migrazioni `up -> down -> up`; il frontend va verificato su browser/Playwright (Mobile `375px` + Desktop `1280px+`, zero errori console/network); una CLI va eseguita verificando `stdout`, `stderr` ed exit code.
   - **Adversarial QA Gate:** in una sessione separata o tramite subagent, un **Reviewer indipendente** (sola lettura) verifica `git diff`, specifiche, sicurezza/IDOR, assenza di test gaming e runtime, emettendo un report `PASS` o `CHANGES REQUESTED`.
   - **Session Close (Handoff):** a fine sessione l'AI lascia il repo verde, aggiorna versione, changelog, `implementation-plan.md`, `features.json`, `progress.md` (con il *Next Action* esatto) e `lessons-learned.md`.
4. **Fase 3 — Ulteriori Sviluppi, Triage Autonomo e Storico Persistente:**
   - **Triage Autonomo (`SMALL` vs `COMPLEX`):** su ogni nuova richiesta l'AI valuta oggettivamente l'impatto. Se la modifica è **`SMALL`** (locale, ≤ 3–4 file, nessun cambio DB/API breaking/sicurezza/infra) la esegue direttamente; se è **`COMPLEX`** (DB/migrazioni, nuovi contratti API/CLI, sicurezza, multi-modulo, nuove dipendenze/infra o scelte architetturali) crea **prima** un piano persistito in `architecture/changes/CR-XXX-<slug>.md` (o `BUG-XXX-<slug>.md`), chiede conferma, aggiorna i soli file SSOT impattati in `architecture/` e poi esegue.
   - **Bugfix Strutturato (*Regression Test First*):** sia in `SMALL` sia in `COMPLEX`, obbligo di scrivere prima un test di regressione che fallisce (`RED`), applicare il fix minimale fino a `GREEN`, fare bump `PATCH` e annotare eventuali trappole in `lessons-learned.md`.
   - **Storico Permanente (`architecture/changes/HISTORY.md`):** ogni modifica (`SMALL` o `COMPLEX`) viene registrata in ordine cronologico inverso con versione, file aggiornati e link al relativo piano (i piani completati non vengono mai eliminati).
   - **Spec-Drift Audit:** controllo periodico per riallineare codice, `architecture/` e storico.

---

## Profili di Complessità

Per adattarsi sia a uno script da 300 righe sia a un SaaS enterprise senza burocrazia inutile, `LouisAiHarness` supporta 3 profili selezionabili in `architecture/request.md`:

| Profilo | Ideale per | File compilati in `architecture/` | Sicurezza tipica | Milestone | Review Indipendente |
|---|---|---|---|---|---|
| **`LITE`** | PoC, CLI, script, micro-tool locale | `functional-spec` (snello), `coding-standards`, `implementation-plan` (+ DB/API/Infra solo se servono; il resto `NON APPLICABILE`) | Preset A *(o B se esposto)* | 1–3 condensate | Consigliata prima del rilascio |
| **`STANDARD`** | MVP, Web App, Mobile App, API, SaaS | Tutti i documenti applicabili al tipo di app | Preset B | 4–6 (`M0`–`M5`) | Su milestone critiche + obbligatoria pre-rilascio |
| **`FULL`** | Enterprise, dati sanitari/finanziari, multi-tenant critico | Tutti i documenti completi + NFR/DR/compliance rigorosi | Preset C | Granulari con gate dedicati | **Obbligatoria alla fine di ogni milestone** |

---

## Meccanismi di Qualità, Sicurezza e Guardrail

### 1. Confini di Autonomia (*Human-in-the-Loop*)
Definiti in [`harness/start.md`](./template/harness/start.md) (Sezione 9.4):
- **Autonomo:** scrivere codice e test della milestone corrente, eseguire lint/typecheck/test/build/migrazioni locali, aggiornare versione, changelog e `architecture/state/*`.
- **Conferma preventiva obbligatoria:** aggiungere librerie fuori specifica, cambiare architettura/contratti API/schema DB, modificare migrazioni già rilasciate, comandi distruttivi (`DROP`, `reset --hard`, `push --force`), segreti/DNS/deploy in produzione, refactoring fuori perimetro.

### 2. Guardrail Anti-Test-Gaming e Circuit Breaker
- **No Test Gaming:** vietato saltare test (`.skip`, `xit`, `@pytest.mark.skip`), commentare assertion, abbassare soglie di coverage/lint o abusare di `any`/`@ts-ignore`/`# type: ignore`. Inoltre `validate_harness.py` **blocca** qualsiasi requisito marcato `verified` in `features.json` privo di evidenze reali (`tests` o `runtimeCheck`).
- **Circuit Breaker (regola dei 3 tentativi):** se lo stesso errore fallisce per 3 volte consecutive, l'AI si ferma, produce una diagnosi della causa radice con 2 opzioni di uscita e scala all'utente invece di fare tentativi casuali.

### 3. Standard Database, Sicurezza, Design, AI/LLM e Versioning
- **Database di default** *(salvo deroga confermata dall'utente)*: chiavi primarie intere (`BIGINT`/`INTEGER`), colonne automatiche `created_at` e `updated_at` gestite a livello DB (default + trigger/`ON UPDATE`), **migrazioni append-only idempotenti** scrivibili/modificabili a mano con coppia **`up` e `down` retrocompatibili** (*expand-and-contract*) e verifica del ciclo `up -> down -> up`.
- **Sicurezza guidata (Preset A–D):** matrice permessi RBAC/ABAC default-deny, test negativi obbligatori (`401`/`403`/IDOR), OWASP Top 10 + sicurezza upload e LLM, gestione deroghe esplicite.
- **Design System & Mockup:** `design-spec.md` definisce token concreti (colori, tipografia, spacing, stati UI, contrasto WCAG, motion) separati dall'implementazione tecnica in `architecture-frontend.md`; i mockup in `architecture/mockup/` (forniti dall'utente o proposti dall'AI) fungono da guida flessibile ottimizzabile.
- **App con AI / LLM:** sezione dedicata in `architecture-backend.md` (prompt versioning, structured outputs, fallback modelli, budget token/costi e dataset di evals) + contromisure prompt injection/PII in `security.md`.
- **Versionamento continuo & Changelog:** versione SemVer aggiornata ad ogni modifica (esposta via `/health`, `--version` o UI) e changelog configurabile (es. `CHANGELOG.md` o `changelog.json` strutturato con *versione, data, titolo ed elenco puntato*).

---

## Validazione Meccanica Deterministica

Lo script [`harness/scripts/validate_harness.py`](./template/harness/scripts/validate_harness.py) utilizza solo la libreria standard Python 3.8+ (**zero dipendenze da installare**) e verifica oggettivamente:
- completezza delle sezioni `[OBBLIGATORIO]` di `architecture/request.md` (ignorando sottosezioni `[CONSIGLIATO]`/`[FACOLTATIVO]` e checkbox non selezionate);
- esistenza di tutti i 10 file in `architecture/`, validità dell'intestazione `Stato:` (`BOZZA` / `APPROVATO` / `NON APPLICABILE`) e assenza di segnaposto residui (`[...]`, `[da compilare]`, `[es. ...]`, `[YYYY-MM-DD]`);
- tracciabilità incrociata: ogni requisito `MVP` (`FR-XXX`) di `functional-spec.md` deve essere assegnato in `implementation-plan.md` e tracciato in `architecture/state/features.json`; ogni `ADR-XXX` citato deve esistere nel registro ADR;
- validità di `architecture/state/features.json`, controllo **Anti-Test-Gaming** (blocco se `verified` senza evidenze) e assenza segnaposto in `architecture/state/progress.md`;
- sincronizzazione tra la tabella `.env` di `architecture/infrastructure.md` e `.env.example` nella root (quando presente).

### Comandi principali

```bash
# 1. Valida solo architecture/request.md (pre-Fase 1 / usato da check-request.md)
python harness/scripts/validate_harness.py --mode request --strict-warnings

# 2. Controllo completo (durante Fase 1: accetta BOZZA come warning)
python harness/scripts/validate_harness.py --mode all

# 3. Modalità stretta per Fase 2 e pipeline CI (blocca anche file ancora in BOZZA)
python harness/scripts/validate_harness.py --mode all --require-approved

# 4. Output JSON strutturato (ideale per agenti AI e automazioni)
python harness/scripts/validate_harness.py --mode all --json

# 5. Testa subito il validatore sul Golden Example incluso in questo repo
python template/harness/scripts/validate_harness.py --root examples/task-tracker-lite --mode all --require-approved --strict-warnings
```

---

## Anatomia Completa del Repository

### A. File nella root di questo repository

| Percorso | Ruolo | Va copiato nel nuovo repo? |
|---|---|---|
| [`template/`](./template/) | **Pacchetto pronto da copiare** nel progetto target: contiene [`harness/`](./template/harness/) (motore AI 100% stateless) e [`architecture/`](./template/architecture/) (workspace persistente del progetto) | **Sì (copia il contenuto di `template/` nella root del nuovo repo)** |
| [`examples/task-tracker-lite/`](./examples/task-tracker-lite/README.md) | Golden Example compilato (Profilo `LITE`) + fixture di test | No (solo riferimento) |
| [`README.md`](./README.md), [`LICENSE`](./LICENSE) | Documentazione di questo repository e licenza MIT | No |

> Tutti gli entrypoint multi-agente (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/harness.mdc`, `.windsurf/rules/harness.md`, `.clinerules/harness.md`, `.roo/rules/harness.md`) sono sia pre-installati nella root di [`template/`](./template/) sia mantenuti in [`template/harness/templates/`](./template/harness/templates/) e sincronizzabili in qualsiasi momento con `python harness/scripts/setup_agents.py`.

### B. Motore AI Stateless (`template/harness/`)

| Percorso | Scopo |
|---|---|
| [`harness/check-request.md`](./template/harness/check-request.md) | Playbook AI interattivo per compilare, rifinire e validare `architecture/request.md` |
| [`harness/security-audit.md`](./template/harness/security-audit.md) | Audit di sicurezza on-demand (`VELOCE` / `MEDIO` / `COMPLETO`), report e piano di remediation |
| [`harness/start.md`](./template/harness/start.md) | Playbook master SSOT (Fasi 0, 1, 2, 3, Context Map, Triage Autonomo, Autonomia, Guardrail) |
| [`harness/protocols/review-protocol.md`](./template/harness/protocols/review-protocol.md) | Protocollo QA / Review indipendente in sola lettura (`PASS` / `CHANGES REQUESTED`) |
| [`harness/protocols/change-request.md`](./template/harness/protocols/change-request.md) | Regole di triage (`SMALL`/`COMPLEX`) e template piani Fase 3 (`CR-XXX` / `BUG-XXX`) |
| [`harness/scripts/setup_agents.py`](./template/harness/scripts/setup_agents.py) | Installer/verificatore automatico degli entrypoint multi-agente (`--check`, `--force`) |
| [`harness/scripts/validate_harness.py`](./template/harness/scripts/validate_harness.py) | Validatore meccanico deterministico (Python 3 stdlib) |
| [`harness/templates/`](./template/harness/templates/) | Sorgente SSOT di tutti gli entrypoint multi-agente (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Copilot, Cursor, Windsurf, Cline, Roo) |

### C. Workspace di Progetto (`template/architecture/`)

| Ordine | File / Cartella | Responsabilità esclusiva (SSOT) |
|---|---|---|
| Input | [`request.md`](./template/architecture/request.md) | Input iniziale dell'utente (idea, Profilo Harness, MVP, ruoli, dati, sicurezza, changelog) |
| 1 | [`functional-spec.md`](./template/architecture/functional-spec.md) | Perimetro MVP/Out of Scope, glossario, ruoli, user stories (`FR-XXX`) con Given/When/Then, flussi, macchine a stati, regole (`BR-XXX`), NFR |
| 2 | [`database-schema.md`](./template/architecture/database-schema.md) | DBMS, diagramma ER, entità (PK intere, `created_at`/`updated_at` automatici DB), multi-tenancy, indici, file storage, migrazioni `up`/`down`, seed |
| 3 | [`api-spec.md`](./template/architecture/api-spec.md) | Contratti REST/GraphQL/gRPC/WebSocket/CLI/IPC, payload, paginazione, codici errore, health check, webhook, API esterne |
| 4 | [`security.md`](./template/architecture/security.md) | Preset A–D, threat model, classificazione dati, auth, matrice permessi RBAC/ABAC, OWASP Top 10, sicurezza upload/AI, segreti, audit, compliance |
| 5 | [`architecture-backend.md`](./template/architecture/architecture-backend.md) | Stack server/core, librerie chiave, moduli e confini, layer, errori, transazioni, resilienza, cache, job, AI/LLM & evals (opz.), test backend |
| 6 | [`design-spec.md`](./template/architecture/design-spec.md) | Identità visiva, design tokens, light/dark mode, griglia responsive, catalogo componenti e stati, pattern UX, motion, microcopy, a11y visiva |
| 7 | [`architecture-frontend.md`](./template/architecture/architecture-frontend.md) | Stack client (Web/Mobile/Desktop), librerie, mappa schermate e stati UI, routing, state management, design system, form, a11y tecnica, i18n, test client |
| 8 | [`infrastructure.md`](./template/architecture/infrastructure.md) | Topologia, ambienti, Docker locale, tabella `.env` (SSOT di `.env.example`), container hardening, cloud/IaC, CI/CD, deploy/rollback, backup/DR, osservabilità, costi |
| 9 | [`coding-standards.md`](./template/architecture/coding-standards.md) | Convenzioni, naming, error handling, lint/typecheck, fitness functions, strategia test, Git, versione/changelog, guardrail AI, command contract, DoD |
| 10 | [`implementation-plan.md`](./template/architecture/implementation-plan.md) | Registro ADR, assunzioni/rischi/deroghe, scaffolding, roadmap a milestone verificabili (con runtime & review gate), checklist di consegna finale |
| — | [`mockup/mockup.md`](./template/architecture/mockup/mockup.md) | Indice opzionale di wireframe/mockup dell'utente o proposti dall'AI (`architecture/mockup/`) |
| — | [`changes/HISTORY.md`](./template/architecture/changes/HISTORY.md) | Storico cronologico persistente di tutte le modifiche (`SMALL` dirette e `COMPLEX` con link ai piani `CR-XXX-*.md` / `BUG-XXX-*.md` archiviati in `architecture/changes/`) |
| — | [`state/progress.md`](./template/architecture/state/progress.md) | Stato vivo multi-sessione, evidenze ultima verifica e handoff (*Next Action*) |
| — | [`state/features.json`](./template/architecture/state/features.json) | Registro macchina-leggibile dei requisiti `FR-XXX`/`BR-XXX` e delle evidenze di test |
| — | [`state/lessons-learned.md`](./template/architecture/state/lessons-learned.md) | Memoria evolutiva di errori risolti, quirk di librerie e correzioni ricevute |

### D. Libreria di Prompt Pronti (`template/harness/prompts/`)

Indice completo in [`harness/prompts/README.md`](./template/harness/prompts/README.md):
- [`00-brownfield-discovery.md`](./template/harness/prompts/00-brownfield-discovery.md) — Discovery *As-Is* su progetto già esistente
- [`01-check-request.md`](./template/harness/prompts/01-check-request.md) — Compilazione e validazione guidata di `architecture/request.md`
- [`02-start-project.md`](./template/harness/prompts/02-start-project.md) — Lancio `harness/start.md` (specifiche → approvazione → sviluppo)
- [`03-resume-development.md`](./template/harness/prompts/03-resume-development.md) — Ripresa sviluppo in una nuova sessione/milestone
- [`04-milestone-review.md`](./template/harness/prompts/04-milestone-review.md) — Review indipendente (*Adversarial QA Gate*)
- [`05-change-request.md`](./template/harness/prompts/05-change-request.md) — Nuova Change Request (`CR-XXX`) post-MVP
- [`06-bugfix.md`](./template/harness/prompts/06-bugfix.md) — Bugfix strutturato (*regression test first*)
- [`07-spec-drift-audit.md`](./template/harness/prompts/07-spec-drift-audit.md) — Audit di riallineamento codice ↔ specifiche
- [`08-security-audit.md`](./template/harness/prompts/08-security-audit.md) — Audit di sicurezza on-demand (`VELOCE` / `MEDIO` / `COMPLETO`)

---

## Golden Example Incluso

In [`examples/task-tracker-lite/`](./examples/task-tracker-lite/README.md) trovi un progetto di riferimento completo e già compilato (**`TaskTrack CLI`**, Profilo `LITE`, Python + SQLite) che mostra concretamente:
- come appare un `architecture/request.md` rifinito;
- come vengono compilati i file essenziali in `architecture/` e marcati `NON APPLICABILE` gli altri;
- come sono popolati `architecture/state/progress.md`, `features.json` (con `verificationEvidence` reali) e `lessons-learned.md`;
- come `.env.example` resta sincronizzato con `infrastructure.md`.

Puoi verificarlo subito eseguendo:

```bash
python template/harness/scripts/validate_harness.py --root examples/task-tracker-lite --mode all --require-approved --strict-warnings
```

---

## Domande Frequenti (FAQ)

- **Con quali agenti e modelli AI funziona?**
  Con qualsiasi agente capace di leggere/scrivere file ed eseguire comandi (**Google Antigravity, Anthropic Claude Code, OpenAI Codex / ChatGPT, GitHub Copilot, OpenCode, Gemini CLI, Cursor, Windsurf, Cline, Roo Code**, ecc.) e con qualsiasi famiglia di modelli (**Gemini, ChatGPT/GPT, Claude, DeepSeek, Qwen, Llama**, ecc.). Tutti gli 8 entrypoint di aggancio automatico (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/harness.mdc`, `.windsurf/rules/harness.md`, `.clinerules/harness.md`, `.roo/rules/harness.md`) sono già pronti in `template/` e installabili/verificabili via `python harness/scripts/setup_agents.py`, così non devi mai ricordare *"leggi AGENTS.md"* ad ogni sessione.
- **Devo compilare 10 documenti lunghissimi anche per un tool piccolo?**
  No: seleziona il **Profilo `LITE`** in `architecture/request.md`. L'AI compilerà solo 3 documenti snelli (più DB/API/Infra solo se realmente presenti) e marcherà il resto `NON APPLICABILE — Profilo Lite`.
- **Posso usarlo su un repository che ha già codice?**
  Sì: copia il contenuto di `template/` (o almeno `template/harness/` e `template/architecture/`) nel repo esistente e avvia il prompt [`00-brownfield-discovery.md`](./template/harness/prompts/00-brownfield-discovery.md) per mappare prima lo stato attuale (*As-Is*) senza toccare il codice in produzione.
- **Serve installare dipendenze per usare `validate_harness.py`?**
  No: richiede solo Python 3.8+ (solo libreria standard, nessun `pip install`). Se lavori in un ambiente privo di Python, le stesse regole restano comunque eseguibili tramite le checklist di `harness/start.md`.
- **Cosa succede se il progetto evolve dopo la v1?**
  Non serve ricominciare da capo: usa `05-change-request.md` per le nuove feature, `06-bugfix.md` per i bug con test di regressione obbligatorio e `07-spec-drift-audit.md` per riallineare periodicamente codice e specifiche.

---

## Licenza

Questo progetto è distribuito con licenza **MIT** — vedi [`LICENSE`](./LICENSE) per i dettagli. Puoi riutilizzare, modificare e distribuire liberamente questo harness e i suoi template, mantenendo l'avviso di copyright.
