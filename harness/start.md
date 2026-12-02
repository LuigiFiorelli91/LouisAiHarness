# START — Playbook Operativo Master dell'AI Harness (SSOT)

> **Ruolo del file:** questo documento è il **launcher principale e la Single
> Source of Truth (SSOT)** dell'intero AI Harness auto-contenuto in `harness/`.
> È progettato per funzionare subito dopo aver **copiato e incollato la sola
> cartella `harness/`** in un repository vuoto (o esistente).
>
> **Flusso rapido per l'utente:**
> 1. Compila [`harness/request.md`](./request.md) (anche in bozza).
> 2. *(Consigliato)* Lancia [`harness/check-request.md`](./check-request.md) per rifinire e validare la richiesta con l'AI.
> 3. Lancia **`harness/start.md`** per generare le specifiche, installare gli entrypoint multi-agente nella root e **avviare lo sviluppo milestone per milestone**.

---

## 0. Avvio Intelligente (Auto-Bootstrap & Rilevamento Fase)

Appena l'utente invoca `harness/start.md`, esegui **sempre** questi 2 passi preliminari:

1. **Installazione automatica entrypoint multi-agente (se assenti nella root del repo):**
   - Controlla se nella root del repository esistono `AGENTS.md`, `CLAUDE.md` e `.github/copilot-instructions.md`.
   - Se mancano (es. l'utente ha appena incollato la sola cartella `harness/` in un repo vuoto), **copiali automaticamente** da `harness/templates/` (`AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md` → `.github/copilot-instructions.md`) così da questo momento qualsiasi agente AI si aggancia automaticamente all'harness.
2. **Rilevamento automatico della fase corrente:**
   - Leggi [`harness/state/progress.md`](./state/progress.md) e controlla lo stato dei file in `harness/specs/`.
   - **Se le specifiche in `harness/specs/` sono già `APPROVATO`/`NON APPLICABILE` e `progress.md` è in `FASE_2_IMPLEMENTAZIONE`:** salta direttamente alla **Sezione 9 (Fase 2 — Sviluppo / Ripresa Milestone)**.
   - **Se `progress.md` è in `FASE_3_MANUTENZIONE`:** segui la **Sezione 10 (Fase 3 — Evoluzione / CR / Bugfix)**.
   - **Se il repo contiene già codice applicativo senza specifiche compilate** (o `request.md` indica *"Evoluzione / riscrittura di un sistema esistente"*): esegui prima la **Sezione 3.0 (Fase 0 — Discovery Brownfield)**.
   - **Altrimenti (Nuovo progetto — Fase 1 → Fase 2):** procedi dalla **Sezione 2**.

---

## 1. Obiettivo e Principi Fondamentali

L'obiettivo è fornire un **harness universale, affidabile e verificabile** per
progettare, costruire e mantenere nel tempo qualsiasi tipologia di software
(Web App, Mobile App, Desktop, API/Microservizi, CLI, Bot, SaaS multi-tenant,
app AI, ecc.), mantenendo la root del repository **pulita per il codice
applicativo**.

Principi non negoziabili:
- **Single Source of Truth (SSOT):** ogni informazione ha un solo file padrone
  (vedi Sezione 5). Gli altri file vi fanno riferimento anziché duplicarla,
  evitando contraddizioni.
- **Zero ambiguità:** lo sviluppatore (umano o AI) non deve mai dover indovinare
  nomi di tabelle, payload API, regole di business, permessi, librerie o comandi.
- **Pragmatismo proporzionato:** dimensiona specifiche, architettura e
  infrastruttura alla scala, al profilo (`LITE` / `STANDARD` / `FULL`), al
  budget e al team indicati in `harness/request.md`.
- **Tracciabilità delle decisioni:** ogni scelta architetturale rilevante è
  registrata come ADR (`ADR-001`, `ADR-002`, ...) in
  `harness/specs/implementation-plan.md` con motivazione e alternative scartate.
- **Nessuna invenzione silenziosa:** se un requisito critico manca o è ambiguo,
  **chiedi all'utente** proponendo opzioni concrete. Se l'utente delega
  (`"proponi tu"` / `"decidi tu"`), documenta la scelta come assunzione esplicita
  e chiedi conferma.
- **Guida consapevole, ma sovranità dell'utente (*Challenge & Defer*):** se
  l'utente fa una scelta incoerente o rischiosa, **segnalala sempre** spiegando
  *perché* e *cosa comporta* e proponendo un'alternativa — ma **la decisione
  finale resta sempre all'utente** (registrata come scelta/deroga confermata).
- **Verifica meccanica sopra l'auto-certificazione:** esegui sempre
  `python harness/scripts/validate_harness.py` e i comandi reali di build/test/
  runtime come unica prova di completamento.
- **Standard database non negoziabili di default:** salvo deroga esplicita
  confermata dall'utente, il modello dati usa sempre **chiavi primarie intere**,
  **colonne automatiche di creazione e modifica a livello DB** (`created_at`,
  `updated_at`) e un **sistema di migrazioni idempotente** (anche scrivibile/
  modificabile a mano) con **nuova migrazione + script `up` e `down`
  retrocompatibili** per ogni modifica allo schema.
- **Versionamento continuo e Changelog:** ogni applicazione mantiene una
  **versione esplicita aggiornata ad ogni modifica** (default SemVer
  `MAJOR.MINOR.PATCH`). Il supporto al changelog è configurabile secondo la
  scelta dell'utente (incluso file strutturato con *versione, data, titolo ed
  elenco puntato delle modifiche*).

### 1.1 Profili di Complessità del Harness (`LITE` / `STANDARD` / `FULL`)

| Aspetto | `LITE` (PoC, CLI, script, micro-tool) | `STANDARD` (MVP, Web/Mobile App, API, SaaS) | `FULL` (Enterprise, dati sensibili, mission-critical) |
|---|---|---|---|
| **Spec compilate in `harness/specs/`** | `functional-spec.md` (snello), `coding-standards.md`, `implementation-plan.md` (+ DB/API/Infra solo se servono; resto `NON APPLICABILE — Profilo Lite`) | Tutti i file applicabili al tipo di app (Sezione 6) | Tutti i file applicabili con dettaglio completo e NFR/DR rigorosi |
| **Stato Harness (`harness/state/`)** | `progress.md` + `features.json` + `lessons-learned.md` | Completo | Completo + tracciamento formale evidenze |
| **Preset Sicurezza tipico** | Preset A (o B se esposto/dati personali) | Preset B | Preset C |
| **Milestone tipiche** | 1–3 milestone condensate | 4–6 milestone (`M0`–`M5`) | Milestone granulari con gate dedicati |
| **Review indipendente (`harness/protocols/review-protocol.md`)** | Consigliata a fine progetto | Raccomandata su milestone critiche, obbligatoria pre-rilascio | **Obbligatoria alla fine di ogni milestone** |

> **Regola:** anche nel profilo `LITE` non si eliminano i file in
> `harness/specs/`: i file esclusi restano con intestazione
> `Stato: NON APPLICABILE` e motivazione esplicita.

---

## 2. Regole Operative Obbligatorie (Fase 1 — Specifiche)

1. **Verifica bloccante su `harness/request.md`:**
   - Leggi `harness/request.md` ed esegui subito:
     ```bash
     python harness/scripts/validate_harness.py --mode request
     ```
   - **Se `harness/request.md` manca, è vuoto o ha sezioni `[OBBLIGATORIO]`
     non compilate:** **FERMATI IMMEDIATAMENTE.** Indica cosa manca e invita
     l'utente a usare [`harness/check-request.md`](./check-request.md) (oppure
     offri di avviare subito quel flusso guidato nella chat corrente prima di
     proseguire).
2. **Handoff fluido da `check-request.md`:**
   - Se `harness/request.md` riporta già `Check-Request completato` (o è già
     completo, coerente e privo di dubbi bloccanti), **NON ripetere domande
     già risolte**: passa direttamente alla compilazione di `harness/specs/`
     (al massimo 1 micro-blocco solo se emergono scelte tecniche non coperte).
3. **Analisi di `harness/mockup/` (input utente facoltativo):**
   - Controlla `harness/mockup/mockup.md` ed eventuali file/immagini presenti.
   - **Regola di interpretazione:** i mockup **NON vanno presi alla lettera**
     (spesso bozze o B/N): usali come indicazione generale di layout e funzioni,
     ottimizzando estetica, UX, responsive design e accessibilità e segnalando
     eventuali modifiche strutturali rilevanti.
4. **Compilazione completa, ordinata e inizializzazione stato Harness:**
   - Compila **tutti i 10 file di specifica** in `harness/specs/` nell'ordine
     della Sezione 5 (rispettando il Profilo `LITE`/`STANDARD`/`FULL`).
   - Sostituisci ogni segnaposto `[...]` e imposta lo stato nell'intestazione
     (`BOZZA` durante la redazione → `APPROVATO` alla conferma utente, oppure
     `NON APPLICABILE` con motivazione chiara).
   - Inizializza **`harness/state/features.json`** con tutti i requisiti
     `FR-XXX` (MVP e P1) e le regole `BR-XXX`, e aggiorna
     **`harness/state/progress.md`**.
5. **Coerenza incrociata e validazione meccanica obbligatorie:**
   - Esegui la Checklist (Sezione 7) **e** il validatore deterministico:
     ```bash
     python harness/scripts/validate_harness.py --mode all
     ```
   - Correggi ogni errore prima di presentare il riepilogo all'utente.
6. **Passaggio fluido allo sviluppo (Fase 1 → Fase 2):**
   - Presenta il **Riepilogo Esecutivo** (Sezione 8) e chiedi conferma esplicita
     per marcare `APPROVATO` e avviare subito la **Milestone 0** nella root del
     repository.
   - *(Eccezione esplicita:)* se l'utente ha chiesto esplicitamente al lancio di
     procedere in autonomia fino alla prima build funzionante (es. su Profilo
     `LITE`), documenta chiaramente gli ADR e le assunzioni, marca `APPROVATO`
     e avvia subito la Fase 2 riportando poi il riepilogo completo.

---

## 3. Flusso di Lavoro Completo (Ciclo di Vita 0 → 3)

```text
[PREPARAZIONE — CONSIGLIATA]
0a. Copia la sola cartella `harness/` nel repo vuoto
0b. Compila `harness/request.md` (o lancia `harness/check-request.md` per farti guidare e validare)

────────────────────────────────────────────────────────────────────────────────

[FASE 0 — SOLO SE PROGETTO ESISTENTE (BROWNFIELD), vedi Sezione 3.0]
0c. Discovery read-only del codice reale -> Compila `harness/specs/` (As-Is)
    -> Inizializza `harness/state/` -> Conferma utente prima di pianificare modifiche

────────────────────────────────────────────────────────────────────────────────

[FASE 1 — SPECIFICA E PROGETTAZIONE (via `harness/start.md`)]
1. Auto-bootstrap entrypoint root (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`)
2. Valida `harness/request.md` (`validate_harness.py --mode request`)
   ├── Non valido -> STOP: avvia `harness/check-request.md`
   └── Valido -> Intervista residua (solo se ci sono dubbi bloccanti) + Challenge & Defer
3. Compila i 10 file in `harness/specs/` + inizializza `harness/state/features.json` e `progress.md`
4. Cross-File Audit (Sezione 7) + `validate_harness.py --mode all` (0 errori)
5. Riepilogo esecutivo -> Conferma utente (`BOZZA` -> `APPROVATO`) -> Avvio immediato Fase 2

────────────────────────────────────────────────────────────────────────────────

[FASE 2 — SVILUPPO INCREMENTALE, VERIFICA E REVIEW (vedi Sezione 9)]
6. Session Boot (`harness/state/progress.md`, `features.json`, `lessons-learned.md` + Context Map)
7. Implementa 1 milestone alla volta nella root del repo seguendo `harness/specs/implementation-plan.md`
8. Gate Milestone: comandi standard + verifica runtime reale + `validate_harness.py --mode all --require-approved`
   + Adversarial QA Review indipendente (`harness/protocols/review-protocol.md`) secondo il Profilo
9. Session Close / Handoff (bump versione, changelog, `progress.md`, `features.json`, `lessons-learned.md`)
10. Consegna finale + verifica End-to-End di tutti i criteri MVP

────────────────────────────────────────────────────────────────────────────────

[FASE 3 — EVOLUZIONE CONTINUA, BUGFIX E SPEC-DRIFT (vedi Sezione 10)]
11. Change Request (`CR-XXX`) con Impact Analysis SSOT -> update spec mirato -> sviluppo -> verifica
12. Bugfix strutturato (`BUG-XXX`): regression test RED -> root cause -> fix -> GREEN -> `lessons-learned.md`
13. Spec-Drift Audit periodico per mantenere allineati codice e `harness/specs/`
```

### 3.0 Protocollo Fase 0 — Discovery Brownfield (Codebase Esistente)

Quando `harness/request.md` indica *"Evoluzione / riscrittura di un sistema
esistente"* oppure la cartella `harness/` viene incollata in un repository che
contiene già codice applicativo:

1. **Modalità solo lettura (nessuna modifica al codice):** esplora directory,
   dipendenze/lockfile, schema DB/migrazioni reali, router/endpoint/comandi,
   auth, `.env.example`, `Dockerfile` e pipeline CI/CD esistenti.
2. **Fotografia fedele dello stato attuale (*As-Is*):** compila i file
   pertinenti in `harness/specs/` descrivendo **ciò che il codice fa oggi**,
   separando nettamente *As-Is* dalle proposte *To-Be* (debiti tecnici/rischi
   in `implementation-plan.md` e `security.md`).
3. **Rispetto delle convenzioni esistenti:** non imporre riscritture breaking
   di convenzioni in produzione senza accordo esplicito — registra eventuali
   scostamenti come scelte ereditate (`OVR-XXX` / `ADR-XXX`).
4. **Inizializzazione stato Harness:** popola `harness/state/features.json`,
   annota le quirk esistenti in `harness/state/lessons-learned.md`, aggiorna
   `harness/state/progress.md`, esegui `validate_harness.py --mode specs` e
   chiedi conferma prima di avviare modifiche *To-Be*.

---

## 4. Protocollo di Intervista Residua e "Challenge & Defer"

Se `harness/request.md` lascia ancora dubbi bloccanti (es. l'utente ha saltato
`check-request.md`), **non sommergere l'utente** con 25 domande:

1. **Blocchi brevi:** massimo **3–5 domande per turno**, ordinate per priorità
   (A: Perimetro/Profilo/Dominio → B: Architettura/Stack → C: Infra/Sicurezza/
   Versioning).
2. **Formato obbligatorio:** per ogni domanda indica *Perché serve*, **Opzione A
   (Raccomandata)**, Opzione B (+ C se utile) e shortcut `"OK raccomandate"`.
3. **Calibrazione tono:** niente gergo inutile se l'utente non è tecnico;
   sintetico sui trade-off se l'utente è tecnico.
4. **Gestione deleghe (`proponi tu`):** proponi subito una soluzione moderna,
   matura e proporzionata al budget, registrala come ADR e chiedi conferma.

### 4.1 Rilevazione Incoerenze e Scelte Rischiose (*Challenge & Defer*)
Verifica sempre potenziali conflitti:
- **Budget vs Infrastruttura** (es. `0 €/mese` + `Alta disponibilità 24/7`).
- **Dati sensibili vs Preset Sicurezza** (es. dati personali/pagamenti + `Preset A`).
- **Complessità vs Team/Profilo** (es. microservizi/K8s per 1 persona; `LITE` su SaaS critico).
- **Piattaforma vs Funzionalità** (es. app locale offline + multi-tenant/push).
- **DB & Migrazioni** (es. assenza di `up`/`down` manuali idempotenti).

Quando rilevi un'incoerenza: esponila con rispetto, spiega *perché* e *cosa
comporta*, proponi un'alternativa raccomandata e rispetta la decisione finale
dell'utente (registrando eventuali deroghe confermate in
`harness/specs/implementation-plan.md` Sezione 2.3 e `harness/specs/security.md`
Sezione 1.4).

### 4.2 Conferme Minime Prima della Compilazione
Assicurati che siano confermati (in `request.md` o in intervista):
1. **Profilo Harness** (`LITE` / `STANDARD` / `FULL`).
2. **Preset di Sicurezza (`A / B / C / D`)** e check di sicurezza pertinenti.
3. **Database & Migrazioni** (PK intere, `created_at`/`updated_at` automatici DB, migrazioni `up`/`down` idempotenti e retrocompatibili, se presente DB).
4. **Versionamento e Changelog** (default SemVer + strategia changelog scelta).

---

## 5. Mappa dei File e Single Source of Truth (SSOT)

### 5.1 Documenti di Specifica (`harness/specs/`) — Ordine di Compilazione

| Ordine | File | Responsabilità esclusiva (SSOT) | Dipende da |
|---|---|---|---|
| 1 | `harness/specs/functional-spec.md` | Perimetro In/Out, glossario, ruoli, user stories (`FR-XXX`) con Given/When/Then, flussi, stati, regole di business (`BR-XXX`), NFR | `harness/request.md` |
| 2 | `harness/specs/database-schema.md` | DBMS/datastore, ER, entità con PK intere e `created_at`/`updated_at` automatici DB, relazioni, multi-tenancy, indici, file storage, migrazioni `up`/`down`, seed, privacy | `functional-spec.md` |
| 3 | `harness/specs/api-spec.md` | Protocolli, convenzioni, payload/errori, catalogo endpoint/operazioni/CLI/IPC, eventi real-time, webhook, contratti esterni | `functional-spec.md`, `database-schema.md` |
| 4 | `harness/specs/security.md` | Preset A–D, threat model, classificazione dati, auth, matrice RBAC/ABAC, crittografia, OWASP Top 10 + API + AI, segreti, audit, compliance | `functional-spec.md`, `database-schema.md`, `api-spec.md` |
| 5 | `harness/specs/architecture-backend.md` | Stack server/core, librerie chiave, moduli, layer, validazione, persistenza, cache, code/job, resilienza, AI/LLM evals (opz.), test backend | `database-schema.md`, `api-spec.md`, `security.md` |
| 6 | `harness/specs/design-spec.md` | Identità visiva, design tokens, temi, layout responsive, catalogo componenti e stati, pattern UX, motion, microcopy, a11y visiva, mappatura mockup | `request.md`, `functional-spec.md`, `mockup/mockup.md` |
| 7 | `harness/specs/architecture-frontend.md` | Stack client, librerie chiave, directory, mappa schermate e stati UI, routing, stato, design system, form, a11y tecnica, i18n, test client | `functional-spec.md`, `design-spec.md`, `api-spec.md`, `security.md` |
| 8 | `harness/specs/infrastructure.md` | Topologia infra, ambienti, Docker locale, tabella completa `.env`, hosting/IaC, networking/TLS, CI/CD, deploy/rollback, backup/DR, osservabilità, costi | `database-schema.md`, `architecture-backend.md`, `architecture-frontend.md`, `security.md` |
| 9 | `harness/specs/coding-standards.md` | Convenzioni, naming, error handling, lint/typecheck, fitness functions, test, Git, versione/changelog, guardrail AI (anti-test-gaming & circuit breaker), comandi standard, DoD | `architecture-backend.md`, `architecture-frontend.md`, `infrastructure.md` |
| 10 | `harness/specs/implementation-plan.md` | Registro ADR, assunzioni/rischi/deroghe, scaffolding, roadmap a milestone incrementali e verificabili (con runtime & review gate), checklist finale | Tutti i precedenti |

### 5.2 File Operativi del Motore Harness (`harness/`)

| Percorso | Scopo |
|---|---|
| `harness/request.md` | Input utente iniziale |
| `harness/check-request.md` | Assistente AI guidato per compilare e validare `request.md` |
| `harness/start.md` | Questo playbook master (launcher completo) |
| `harness/mockup/mockup.md` | Indice wireframe/bozze visive opzionali |
| `harness/state/progress.md` | Stato vivo multi-sessione e handoff |
| `harness/state/features.json` | Tracker verificabile dei requisiti `FR-XXX` / `BR-XXX` |
| `harness/state/lessons-learned.md` | Memoria evolutiva di errori risolti e trappole note |
| `harness/protocols/review-protocol.md` | Protocollo QA / Review indipendente (*Adversarial Evaluator*) |
| `harness/protocols/change-request.md` | Template Fase 3 (`CR-XXX` e `BUG-XXX`, salvati in `harness/changes/`) |
| `harness/scripts/validate_harness.py` | Validatore automatico deterministico (Python 3 stdlib) |
| `harness/templates/` | Entrypoint root pronti (`AGENTS.md`, `CLAUDE.md`, `copilot-instructions.md`) |
| `harness/prompts/` | Libreria di prompt copia-incolla per ogni fase/ruolo |

---

## 6. Adattamento a Qualsiasi Tipo di Applicazione

| Tipo di applicazione | `database-schema.md` | `api-spec.md` | `architecture-backend.md` | `design-spec.md` | `architecture-frontend.md` | `infrastructure.md` |
|---|---|---|---|---|---|---|
| **Web App Full-Stack / SaaS** | Completo | REST / GraphQL / RPC + WS | Completo | Completo (Web) | Completo (Web) | Completo |
| **App Mobile + Backend** | Completo | REST / GraphQL + Push/Sync | Completo | Completo (Mobile) | Completo (Mobile) | Completo + Store release |
| **App Desktop con Backend** | Completo | API / IPC | Completo | Completo (Desktop) | Completo (Desktop + OS) | Completo + Packaging/Updater |
| **App Desktop Locale (offline)** | SQLite / file locale | IPC interno o `Non applicabile` | Core locale o `Non applicabile` | Completo (Desktop) | Completo (Desktop) | Build/packaging/release |
| **Solo API / Microservizio** | Completo (o `Non applicabile`) | Completo | Completo | `Non applicabile — solo API` | `Non applicabile — solo API` | Completo |
| **CLI / Tool da terminale** | Config/stato locale o `Non applicabile` | Catalogo comandi, flag, exit code | Architettura comandi/core | `Non applicabile — interfaccia CLI` | `Non applicabile — interfaccia CLI` | Packaging/distribuzione/CI |
| **Bot (Telegram/Slack/ecc.)** | Completo (stato sessioni/utenti) | Comandi bot + webhook | Completo | `Non applicabile` (o mini-app) | `Non applicabile` (o mini-app) | Completo |
| **Static Site / Frontend-only** | `Non applicabile` (o headless CMS) | API esterne o `Non applicabile` | `Non applicabile` | Completo (Web) | Completo (SSG/SPA) | Hosting statico/CDN + CI/CD |

Regola: scrivi sempre `Non applicabile — [motivo sintetico e concreto]` (mai lasciare vuoto né `[...]`).

---

## 7. Definizione di "Template Compilato" e Audit di Coerenza Incrociata

### 7.1 Validazione Meccanica Obbligatoria
- [ ] `python harness/scripts/validate_harness.py --mode all` termina con **exit code `0`** (zero errori bloccanti).

### 7.2 Completezza Formale
- [ ] Nessun segnaposto `[...]`, `[da compilare]` o `TODO` residuo nei 10 file di `harness/specs/`.
- [ ] Ogni file/sezione non applicabile è marcato `Non applicabile — [motivo]`.
- [ ] Tutte le librerie chiave sono nominate con versioni/range coerenti.
- [ ] Intestazioni `Stato:` aggiornate (`BOZZA` → `APPROVATO` o `NON APPLICABILE`).
- [ ] `harness/state/features.json` popolato con tutti i requisiti `FR-XXX` MVP/P1 e `harness/state/progress.md` aggiornato.

### 7.3 Coerenza Incrociata (Cross-File Audit)
- [ ] **Dominio ↔ DB:** entità, stati, vincoli, PK intere, `created_at`/`updated_at` automatici DB e migrazioni `up`/`down` idempotenti retrocompatibili coerenti.
- [ ] **Funzionalità ↔ API:** ogni user story MVP coperta da endpoint/operazioni/comandi in `api-spec.md` (se applicabile).
- [ ] **API ↔ DB ↔ Frontend:** nomi campi, tipi, paginazione ed errori coerenti ovunque.
- [ ] **Design ↔ Frontend ↔ Mockup ↔ Funzionalità:** token, tema, componenti, layout, microcopy, a11y e mockup coerenti (o entrambi `NON APPLICABILE`).
- [ ] **API ↔ Security:** Preset sicurezza, matrice RBAC/ABAC e meccanismo auth coerenti.
- [ ] **Configurazione ↔ Infra ↔ Security:** ogni env var/segreto censito in `infrastructure.md` Sezione 4 e classificato in `security.md`.
- [ ] **Stack ↔ Coding Standards ↔ CI/CD:** linter, typechecker, test runner e comandi standard identici ovunque.
- [ ] **Scope ↔ Implementation Plan ↔ Features Tracker:** ogni `FR-XXX` MVP assegnato a una milestone e tracciato in `harness/state/features.json`; ogni scelta chiave ha un ADR.
- [ ] **Versionamento & Changelog:** strategia versione e changelog coerente tra tutti i file.

---

## 8. Come Concludere la Fase 1

Presenta all'utente un **Riepilogo Esecutivo** conciso con:
1. Profilo Harness (`LITE` / `STANDARD` / `FULL`) e sintesi stack/architettura.
2. **ADR** principali, eventuali **Assunzioni (`ASM`)** e **Deroghe (`OVR`)**.
3. Output reale di `python harness/scripts/validate_harness.py --mode all`.
4. Eventuali **Questioni Aperte** non bloccanti.
5. Richiesta di conferma per passare `Stato: APPROVATO` e avviare subito la **Milestone 0** (Fase 2).

---

## 9. Regole Operative per l'AI Sviluppatrice (Fase 2 — Implementazione)

### 9.1 Session Boot & Session Close Protocol (Multi-Sessione)

**Ad ogni avvio di sessione (prima di modificare qualsiasi file):**
1. Leggi `harness/state/progress.md`, `harness/state/features.json` e `harness/state/lessons-learned.md`.
2. Controlla `git status` e `git log -n 10`.
3. Carica solo i file pertinenti tramite la **Context Map** (Sezione 9.2).
4. Se esiste già codice applicativo, esegui uno **smoke check** dei test/build esistenti prima di scrivere nuovo codice.

**Alla chiusura di ogni sessione / milestone (Handoff obbligatorio):**
1. Lascia il repository in stato **compilabile e verde**.
2. Aggiorna versione app, changelog (se abilitato) e checkbox in `harness/specs/implementation-plan.md`.
3. Aggiorna `harness/state/features.json` (passando a `verified` **solo** su evidenze reali) e `harness/state/progress.md` con il *Next Action* esatto.
4. Se hai risolto un problema non ovvio o ricevuto una correzione importante, aggiungi una voce sintetica in `harness/state/lessons-learned.md`.

### 9.2 Context Map (Progressive Disclosure — Zero Context Rot)

| Quando lavori su... | File SEMPRE da caricare | File ON-DEMAND da caricare |
|---|---|---|
| **Qualsiasi task (Base)** | `harness/state/progress.md`, `harness/state/lessons-learned.md`, `harness/specs/coding-standards.md`, sezione milestone corrente di `harness/specs/implementation-plan.md` | `harness/state/features.json` (voci della milestone corrente) |
| **Scaffolding / Infra / CI (M0, M5)** | Base | `harness/specs/infrastructure.md`, `harness/specs/security.md` (Sezioni 1, 8, 10) |
| **Database / Migrazioni / Seed** | Base | `harness/specs/database-schema.md`, `harness/specs/functional-spec.md` (Glossario + entità) |
| **Backend / API / Auth / Business Logic** | Base | `harness/specs/api-spec.md`, `harness/specs/architecture-backend.md`, `harness/specs/security.md`, `harness/specs/functional-spec.md` (`FR-XXX`/`BR-XXX` interessati) |
| **Frontend / UI / Design System** | Base | `harness/specs/design-spec.md`, `harness/specs/architecture-frontend.md`, `harness/specs/api-spec.md` (solo endpoint usati), `harness/mockup/mockup.md` (se presente) |
| **Integrazioni / Job / AI-LLM** | Base | `harness/specs/architecture-backend.md` (Sezioni 9, 11, 14), `harness/specs/api-spec.md` (Sezioni 5, 7), `harness/specs/security.md` (Sezione 7.3), `harness/specs/infrastructure.md` (`.env`) |

### 9.3 Sviluppo Incrementale, Verifica Runtime Reale e Review Gate

1. **Una milestone alla volta:** non avanzare finché tutti i gate della milestone corrente sono verdi.
2. **Infrastruttura reale fin da M0:** genera subito `.env.example`, ambiente locale riproducibile, linter/typecheck, test runner, CI base, versione iniziale (`0.1.0`) e changelog (se selezionato).
3. **Fedeltà alle specifiche:** se emerge un impedimento tecnico reale o un buco di specifica, **non deviare silenziosamente** — proponi la modifica all'utente e aggiorna `harness/specs/` dopo conferma.
4. **Verifica Runtime Reale (non solo build/unit test):**
   - Backend/API: avvia realmente il servizio e verifica `/health/live`, `/health/ready`, flussi API principali e ciclo migrazioni `up -> down -> up`.
   - Frontend/UI: avvia realmente l'app (es. Playwright/browser) su Mobile (`375px`) e Desktop (`1280px+`) verificando zero errori console e zero `4xx/5xx` inattesi.
   - CLI: esegui realmente i comandi compilati verificando `stdout`, `stderr` ed exit code.
5. **Adversarial QA Gate:** secondo il Profilo (`FULL`: ogni milestone; `STANDARD`: milestone critiche + pre-rilascio), esegui la verifica indipendente seguendo [`harness/protocols/review-protocol.md`](./protocols/review-protocol.md) e [`harness/prompts/04-milestone-review.md`](./prompts/04-milestone-review.md).

### 9.4 Confini di Autonomia (Autonomy Boundaries / Human-in-the-Loop)

| Azioni consentite in **AUTONOMIA** | Azioni che richiedono **CONFERMA PREVENTIVA** dell'utente |
|---|---|
| Scrivere/modificare codice e test previsti dalla milestone corrente | Aggiungere librerie esterne non approvate nelle specifiche |
| Eseguire lint, format, typecheck, test, build, migrazioni locali e `validate_harness.py` | Cambiare architettura, contratti API pubblici, schema DB fuori specifica o derogare alle regole DB/sicurezza |
| Correggere bug/lint/typecheck interni alla milestone | Modificare migrazioni già rilasciate o eseguire comandi distruttivi (`DROP`, `reset --hard`, `push --force`, cancellazioni massive) |
| Aggiornare versione, changelog, `harness/state/*`, checkbox in `implementation-plan.md` e copiare entrypoint root da `harness/templates/` | Toccare deploy produzione, segreti reali, DNS/domini, billing o avviare deploy verso `production` |
| Piccoli miglioramenti locali nello stesso modulo | Refactoring estesi fuori perimetro della milestone corrente |

### 9.5 Circuit Breaker (Anti-Loop) e Divieto Assoluto di Test Gaming

1. **Divieto Assoluto di Test Gaming:** vietato saltare test (`.skip`, `xit`, `@pytest.mark.skip`), commentare assertion, abbassare soglie lint/coverage, inserire `any`/`@ts-ignore`/`# type: ignore`/`eslint-disable` ingiustificati o sostituire comportamenti reali con mock fittizi per forzare un verde.
2. **Circuit Breaker Anti-Loop (3 tentativi):** se lo **stesso errore** fallisce per **3 tentativi consecutivi** senza chiari progressi:
   1. **STOP immediato** (niente 4° tentativo casuale).
   2. Presenta una diagnosi strutturata (errore esatto, ipotesi testate, causa radice sospettata, 2 opzioni concrete con raccomandazione).
   3. Aggiorna `harness/state/progress.md` indicando il blocco e attendi decisione utente.

---

## 10. Regole Operative per la Manutenzione (Fase 3 — Evoluzione Post-MVP)

### 10.1 Change Request (`CR-XXX`) — Nuove Feature o Modifiche Requisiti
1. Usa [`harness/protocols/change-request.md`](./protocols/change-request.md) (Sezione 1) salvando il record in `harness/changes/CR-XXX-<slug>.md`.
2. Esegui l'**Impact Analysis** su `harness/specs/` e chiedi conferma prima di scrivere codice.
3. Aggiorna **solo** i file SSOT impattati + aggiungi i nuovi `FR-XXX`/`BR-XXX` in `harness/state/features.json`.
4. Implementa con test, migrazioni `up`/`down` retrocompatibili (se tocca il DB), verifica runtime, `validate_harness.py --mode all --require-approved`, bump versione (`MINOR`/`MAJOR`), changelog e `harness/state/progress.md`.

### 10.2 Bugfix Strutturato (`BUG-XXX`) — Regression Test First
1. Segui [`harness/protocols/change-request.md`](./protocols/change-request.md) (Sezione 2).
2. Scrivi prima un test di regressione automatico che riproduce il bug e fallisce (`RED`).
3. Applica il fix minimale sulla causa radice fino a portare a verde (`GREEN`) tutta la suite.
4. Bump versione `PATCH`, aggiorna changelog, `harness/state/progress.md` e (se trappola ricorrente) `harness/state/lessons-learned.md`.

### 10.3 Spec-Drift Audit (Riallineamento Periodico)
Usa [`harness/prompts/07-spec-drift-audit.md`](./prompts/07-spec-drift-audit.md) + `python harness/scripts/validate_harness.py --mode all --require-approved` per verificare periodicamente l'allineamento tra codice reale e `harness/specs/`.
