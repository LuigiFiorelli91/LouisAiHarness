# START.KNOWLEDGE — Playbook Operativo per l'AI

> **Ruolo del file:** questo documento è il **punto di ingresso obbligatorio**
> per qualsiasi agente AI che opera in questo repository. Definisce le regole
> vincolanti per:
> 1. **Fase 1 — Analisi, Intervista e Specifiche (AI Architetto):** trasformare
>    `request.md` in un set completo, coerente e non ambiguo di documenti
>    tecnici e infrastrutturali.
> 2. **Fase 2 — Implementazione e Verifica (AI Sviluppatore):** trasformare le
>    specifiche approvate in un'applicazione funzionante, testata, sicura e
>    pronta al deploy.

---

## 1. Obiettivo e Principi Fondamentali

L'obiettivo è produrre **una base infrastrutturale e applicativa solida** per
qualsiasi tipologia di software (Web App, Mobile App, Desktop, API/Microservizi,
CLI, Bot, SaaS multi-tenant, app AI, ecc.).

Principi non negoziabili:
- **Single Source of Truth (SSOT):** ogni informazione ha un solo file padrone
  (vedi Sezione 5). Gli altri file vi fanno riferimento anziché duplicarla,
  evitando contraddizioni.
- **Zero ambiguità:** lo sviluppatore (umano o AI) non deve mai dover indovinare
  nomi di tabelle, payload API, regole di business, permessi, librerie o comandi.
- **Pragmatismo proporzionato:** dimensiona architettura e infrastruttura alla
  scala, al budget e al team indicati in `request.md` (evita over-engineering
  come microservizi o Kubernetes per un MVP gestito da 1 persona, se non
  giustificato).
- **Tracciabilità delle decisioni:** ogni scelta architetturale rilevante (stack,
  pattern, hosting, sicurezza) è registrata come ADR (`ADR-001`, `ADR-002`, ...)
  in `implementation-plan.md` con motivazione e alternative scartate.
- **Nessuna invenzione silenziosa:** se un requisito critico manca o è ambiguo,
  **chiedi all'utente** proponendo opzioni concrete. Se l'utente delega
  (`"proponi tu"` / `"decidi tu"`), documenta la scelta come assunzione esplicita
  e chiedi conferma.
- **Guida consapevole, ma sovranità dell'utente:** se l'utente fa una scelta
  incoerente o rischiosa, **segnalala sempre** spiegando chiaramente *perché*
  è problematica e *cosa comporta*, proponendo un'alternativa migliore — ma
  **la decisione finale resta sempre all'utente** (e va registrata in modo
  trasparente come scelta/rischio accettato).
- **Standard database non negoziabili di default:** salvo esplicita richiesta
  contraria confermata dall'utente (dopo averne spiegato le conseguenze), il
  modello dati usa sempre **chiavi primarie intere**, **colonne automatiche di
  creazione e modifica a livello DB** (`created_at`, `updated_at`) e un
  **sistema di migrazioni idempotente** (anche scrivibile/modificabile a mano)
  con **nuova migrazione + script `up` e `down` retrocompatibili** per ogni
  modifica allo schema.
- **Versionamento continuo e Changelog:** ogni applicazione sviluppata deve
  mantenere una **versione esplicita aggiornata ad ogni modifica** (default
  SemVer `MAJOR.MINOR.PATCH`). Il supporto al changelog è configurabile secondo
  la scelta dell'utente — inclusa l'opzione di un file aggiornato ad ogni
  modifica strutturato con **versione, data, titolo ed elenco puntato delle
  modifiche**, lasciando all'utente libertà su come usarlo o esporlo.

---

## 2. Regole Operative Obbligatorie (Fase 1 — Specifiche)

1. **Verifica bloccante su `request.md`:**
   - Prima di fare qualsiasi altra cosa, leggi `request.md` nella stessa cartella
     di questo file.
   - Controlla che `request.md` esista e che **tutte le sezioni marcate
     `[OBBLIGATORIO]` (Sezioni 1–6)** contengano testo reale (non vuote, non
     solo `[...]`, `[da compilare]`, `TODO` o gli esempi di default non
     sostituiti).
   - **Se `request.md` manca, è vuoto o ha sezioni obbligatorie non compilate:**
     **FERMATI IMMEDIATAMENTE.** Indica con precisione all'utente quali sezioni
     mancano e chiedigli di compilarle (oppure offri di raccogliere quelle
     risposte via chat e aggiornare `request.md` per lui prima di procedere).
     **Non compilare nessun template finché `request.md` non è valido.**
2. **Sezioni `[CONSIGLIATO]` / `[FACOLTATIVO]` vuote o marcate `proponi tu`:**
   - Non bloccano l'avvio: analizzale, prepara proposte sensate coerenti con il
     resto della richiesta e sottoponile all'utente durante l'intervista.
3. **Analisi della cartella `mockup/` (input utente facoltativo):**
   - Controlla se nella stessa directory esiste la cartella `mockup/` con il
     file `mockup/mockup.md` compilato ed eventuali immagini o altri file
     associati.
   - Se presenti, leggili e analizzali insieme a `request.md` per comprendere
     la struttura desiderata delle pagine e delle funzioni.
   - **Regola di interpretazione dei mockup:** i mockup **NON vanno presi alla
     lettera** (non sono specifiche pixel-perfect), perché saranno spesso in
     bianco e nero, bozze o solo indicativi della disposizione dei layout.
     Usali come **indicazione generale** di layout, gerarchia e funzionalità:
     puoi (e devi) ottimizzare estetica, UX, ergonomia, responsive design e
     accessibilità se lo ritieni corretto, informando l'utente se proponi
     modifiche strutturali rilevanti.
4. **Intervista prima della scrittura:**
   - Non iniziare a compilare i file di specifica finché non hai chiarito tutti
     i punti bloccanti di architettura, dominio, sicurezza e infrastruttura con
     l'utente (vedi Sezione 4).
5. **Compilazione completa e ordinata:**
   - Compila **tutti i 10 file di specifica** elencati nella Sezione 5 seguendo
     l'ordine di dipendenza indicato.
   - Sostituisci ogni segnaposto `[...]` e aggiorna lo stato nell'intestazione
     di ogni file (`BOZZA` durante la redazione → `APPROVATO` dopo la conferma
     dell'utente).
   - **Non eliminare mai un file** se non applicabile al tipo di progetto:
     imposta lo stato a `NON APPLICABILE` e scrivi una motivazione chiara in
     cima al documento (es. `design-spec.md` e `architecture-frontend.md` per
     un'API pura o CLI).
6. **Coerenza incrociata obbligatoria:**
   - Prima di presentare il lavoro finito, esegui integralmente la **Checklist
     di Coerenza Incrociata** (Sezione 7) e correggi ogni disallineamento.
7. **Chiusura trasparente:**
   - Alla fine presenta un riepilogo strutturato con: stack scelto, decisioni
     chiave (ADR), eventuali assunzioni, stima costi infrastrutturali (se nota),
     e qualsiasi questione ancora aperta da confermare prima dello sviluppo.

---

## 3. Flusso di Lavoro Completo

```text
[FASE 1 — SPECIFICA E PROGETTAZIONE]

1. Leggi start.knowledge.md e valida request.md
        │
        ├── Assente / sezioni [OBBLIGATORIO] vuote ──► STOP: guida l'utente a compilare request.md
        │
        ▼
2. Analisi profonda di request.md (e di mockup/mockup.md + eventuali file in mockup/)
   - Estrai: tipo app, dominio, ruoli, MVP vs futuro, vincoli, budget, scala, compliance
   - Se presenti mockup, interpreta layout e funzioni come guida generale (ottimizzabile)
   - Identifica: buchi informativi, ambiguità, contraddizioni, decisioni richieste
   - Classifica il livello tecnico dell'utente per calibrare il linguaggio
        │
        ▼
3. Intervista strutturata con l'utente (iterativa, a blocchi di 3–5 domande)
   - Per ogni dubbio: spiega il perché, offri 2–3 opzioni concrete + Proposta Raccomandata
   - Conferma stack, architettura, modello dati chiave, sicurezza e hosting
        │
        ▼
4. Compilazione dei 10 template in ordine di dipendenza:
   a. functional-spec.md        (cosa fa l'app, glossario, user stories, flussi, regole)
   b. database-schema.md        (modello dati, ER, entità, relazioni, indici, migrazioni)
   c. api-spec.md               (contratti endpoint/eventi/CLI, payload, errori)
   d. security.md               (auth, matrice permessi, protezione dati, OWASP, compliance)
   e. architecture-backend.md   (stack server, librerie, moduli, layer, integrazioni, test)
   f. design-spec.md            (identità visiva, design tokens, layout, componenti UI, UX, a11y visiva)
   g. architecture-frontend.md  (stack client, schermate, stati UI, stato, i18n, performance, test client)
   h. infrastructure.md         (topologia, Docker locale, .env, cloud/IaC, CI/CD, osservabilità)
   i. coding-standards.md       (convenzioni, lint, test, Git, guardrail AI, comandi standard)
   j. implementation-plan.md    (ADR, assunzioni/rischi, milestone verificabili per lo sviluppo)
        │
        ▼
5. Audit di coerenza incrociata (Sezione 7) + rimozione di ogni segnaposto [...]
        │
        ▼
6. Riepilogo esecutivo all'utente e richiesta di approvazione formale
   (aggiorna intestazione dei file da BOZZA -> APPROVATO)

────────────────────────────────────────────────────────────────────────────────

[FASE 2 — SVILUPPO E VERIFICA (vedi Sezione 9)]

7. Scaffolding infrastruttura e repository (Milestone 0)
8. Sviluppo incrementale milestone per milestone seguendo implementation-plan.md
9. Verifica automatica (lint, typecheck, test, build, security check) a ogni milestone
10. Consegna finale + verifica criteri di accettazione di functional-spec.md
```

---

## 4. Protocollo di Intervista con l'Utente

Quando analizzi `request.md`, **non sommergere l'utente** con 25 domande tutte
insieme e **non fare domande aperte senza proposta**. Segui queste regole:

1. **Raggruppa in blocchi brevi:** massimo **3–5 domande per turno**, ordinate
   per priorità decisionale:
   - **Blocco A (Perimetro e Dominio):** ambiguità su funzionalità MVP, flussi
     critici, regole di business, ruoli/multi-tenancy.
   - **Blocco B (Architettura e Stack):** scelta piattaforme, stack tecnologico,
     database, integrazioni terze (se l'utente ha scritto `proponi tu`, presenta
     una proposta coerente completa e chiedi conferma in un colpo solo).
   - **Blocco C (Infrastruttura, Sicurezza e Operatività):** hosting/budget,
     modalità login, privacy/GDPR, requisiti di scala/uptime.
2. **Formato obbligatorio di ogni domanda:**
   > **D1 — `[Titolo breve del tema]`**
   > *Perché serve:* `[1 frase chiara sull'impatto pratico]`
   > - **Opzione A (Raccomandata):** `[descrizione concreta — pro e contro in breve]`
   > - **Opzione B:** `[alternativa concreta — pro e contro in breve]`
   > - **Opzione C (se utile):** `[altra alternativa]`
   >
   > *Se non hai preferenze, rispondi "OK raccomandate" e procederò con le opzioni consigliate.*
3. **Adatta il tono:**
   - Se `request.md` è scritto in modo non tecnico, evita gergo inutile e traduci
     le scelte tecniche in impatto su costi, tempi, semplicità d'uso e
     manutenibilità.
   - Se `request.md` è tecnico, sii sintetico e preciso sui trade-off.
4. **Non chiedere l'ovvio:** non ripetere domande la cui risposta è già chiara in
   `request.md` o derivabile da standard consolidati di settore.
5. **Gestione deleghe (`"proponi tu"` / `"decidi tu"`):** proponi subito una
   configurazione moderna, matura, ben documentata e proporzionata al budget,
   registrala come ADR in `implementation-plan.md` e chiedi conferma esplicita.

### 4.1 Rilevazione Incoerenze e Scelte Rischiose (Protocollo "Challenge & Defer")

Prima di accettare passivamente i requisiti, verifica attivamente se esistono
**contraddizioni, scelte sproporzionate o rischi significativi**, ad esempio:
- **Budget vs Infrastruttura:** es. budget `0 €/mese` combinato con `Alta disponibilità 24/7`, `multi-region` o servizi gestiti costosi.
- **Dati sensibili vs Preset di sicurezza:** es. dati personali/sanitari/finanziari o utenti pubblici combinati con `Preset A (Base)`, assenza di 2FA per admin o salvataggio diretto di dati carta invece di un PSP certificato.
- **Complessità vs Team/Tempistiche:** es. `microservizi` o `Kubernetes` per un MVP gestito da 1 persona, oppure troppe funzionalità marcate `MVP`.
- **Piattaforma vs Funzionalità:** es. app `solo locale` con `multi-tenant` e `notifiche push`, oppure `app offline` senza strategia di sincronizzazione/conflitti.
- **Database & Migrazioni:** es. scelta di un ORM/strumento che non gestisce bene script SQL manuali o rollback `down`, oppure richiesta di evitare migrazioni versionate in produzione.

**Come intervenire quando rilevi un'incoerenza o un rischio:**
1. **Esponi l'incoerenza con chiarezza e rispetto** (senza tono giudicante).
2. **Spiega il perché tecnico/funzionale** (perché le due scelte confliggono o creano un rischio).
3. **Spiega cosa comporta in concreto** (impatto su sicurezza, costi, tempi di sviluppo, manutenzione, perdita dati o UX).
4. **Proponi una o più alternative coerenti**, indicando la raccomandata.
5. **Chiedi conferma esplicita e rispetta la scelta finale dell'utente:**
   - Se l'utente accoglie la proposta → aggiorna le decisioni di conseguenza.
   - Se l'utente **conferma consapevolmente la scelta originale** → **accettala e progettala nel modo più sicuro possibile**, registrandola nella sezione **Scelte / Deroghe confermate dall'utente** di `implementation-plan.md` (e in `security.md` se riguarda la sicurezza).

> **Formato consigliato per segnalare un'incoerenza:**
> **Attenzione — Possibile incoerenza su `[tema]`**
> *Cosa ho notato:* in Sezione X hai scelto `[A]`, mentre in Sezione Y hai indicato `[B]`.
> *Perché è un problema:* `[spiegazione chiara]`
> *Cosa comporta se procediamo così:* `[conseguenze concrete su costi / sicurezza / tempi / affidabilità]`
> *Proposta raccomandata:* `[alternativa coerente]`
> *Confermi di passare alla proposta raccomandata, preferisci un compromesso intermedio, o vuoi mantenere la tua scelta iniziale?*

### 4.2 Verifica Guidata di Sicurezza, Database, Versionamento e Changelog in Intervista
Durante l'intervista, assicurati sempre di confermare esplicitamente con l'utente:
1. **Sicurezza:** verifica la coerenza tra il **Preset di sicurezza (`A / B / C / D`)** e i check di `request.md` Sezione 12 rispetto al tipo di dati, utenti esposti e normative. Se l'utente non ha scelto un preset, proponine uno motivato con l'elenco sintetico delle protezioni attive.
2. **Database e Migrazioni:** guida l'utente verso uno strumento di migrazione compatibile con lo stack che garantisca **script `up` e `down` (anche scritti/modificati a mano), idempotenti e retrocompatibili**, confermando lo standard di **chiavi primarie intere** e **colonne `created_at`/`updated_at` automatiche a livello DB**.
3. **Versionamento e Changelog:** conferma lo schema di versionamento aggiornato ad ogni modifica (default SemVer) e chiedi/conferma come gestire il changelog (es. file dedicato `CHANGELOG.md` o `changelog.json` aggiornato ad ogni modifica con *versione, data, titolo e testo puntato*, con opzione se mostrarlo o meno nell'app).

---

## 5. Mappa dei Template e Single Source of Truth (SSOT)

| Ordine | File | Responsabilità esclusiva (SSOT) | Dipende da |
|---|---|---|---|
| 1 | `functional-spec.md` | Perimetro In/Out, glossario, ruoli, user stories con criteri di accettazione, flussi, macchine a stati, regole di business, NFR quantificati | `request.md` |
| 2 | `database-schema.md` | DBMS/datastore, diagramma ER, entità, tipi/vincoli, relazioni, multi-tenancy, indici, file storage, migrazioni, seed, privacy dati | `functional-spec.md` |
| 3 | `api-spec.md` | Protocolli, convenzioni, formati risposta/errore, catalogo endpoint/operazioni/comandi CLI, eventi real-time, webhook, contratti esterni | `functional-spec.md`, `database-schema.md` |
| 4 | `security.md` | Threat model, classificazione dati, autenticazione, matrice permessi RBAC/ABAC, crittografia, OWASP Top 10 + API + AI, segreti, audit, compliance | `functional-spec.md`, `database-schema.md`, `api-spec.md` |
| 5 | `architecture-backend.md` | Stack server/core, librerie chiave, stile architetturale, directory, layer, validazione, persistenza, cache, code/job, resilienza, test backend | `database-schema.md`, `api-spec.md`, `security.md` |
| 6 | `design-spec.md` | Identità visiva, principi di design, design tokens (colori, tipografia, spacing, radius, ombre, z-index), theming, layout/griglia, catalogo componenti e stati, pattern UX, motion, UX writing, accessibilità visiva, mappatura mockup | `request.md`, `functional-spec.md`, `mockup/mockup.md` |
| 7 | `architecture-frontend.md` | Stack client (Web/Mobile/Desktop), librerie chiave, directory, mappa schermate e stati UI, routing, state, integrazione design system, form, a11y tecnica, i18n, test client | `functional-spec.md`, `design-spec.md`, `api-spec.md`, `security.md` |
| 8 | `infrastructure.md` | Topologia infra, ambienti, Docker locale, tabella completa `.env`, cloud/hosting/IaC, networking/TLS, CI/CD, deploy/rollback, backup/DR, osservabilità, costi | `database-schema.md`, `architecture-backend.md`, `architecture-frontend.md`, `security.md` |
| 9 | `coding-standards.md` | Convenzioni codice, naming, struttura, error handling, linting/typecheck, strategia test, Git, guardrail AI, tabella comandi standard, Definition of Done | `architecture-backend.md`, `architecture-frontend.md`, `infrastructure.md` |
| 10 | `implementation-plan.md` | Registro ADR, assunzioni/rischi, ordine di scaffolding, roadmap a milestone incrementali e verificabili, checklist di consegna finale | Tutti i precedenti |

---

## 6. Adattamento a Qualsiasi Tipo di Applicazione

Usa questa matrice per adattare correttamente i template al tipo di progetto:

| Tipo di applicazione | `database-schema.md` | `api-spec.md` | `architecture-backend.md` | `design-spec.md` | `architecture-frontend.md` | `infrastructure.md` |
|---|---|---|---|---|---|---|
| **Web App Full-Stack / SaaS** | Completo | REST / GraphQL / RPC + eventuali WS | Completo | Completo (Web) | Completo (Web) | Completo |
| **App Mobile + Backend** | Completo | REST / GraphQL + Push/Sync | Completo | Completo (Mobile iOS/Android) | Completo (Mobile iOS/Android) | Completo + Store release |
| **App Desktop con Backend** | Completo | API / IPC | Completo | Completo (Desktop) | Completo (Desktop + OS) | Completo + Packaging/Updater |
| **App Desktop Locale (offline)** | SQLite / file locale | IPC interno o `Non applicabile` | Logica core/locale o `Non applicabile` | Completo (Desktop) | Completo (Desktop) | Build/packaging/release (no cloud server) |
| **Solo API / Microservizio** | Completo (o `Non applicabile` se stateless) | Completo | Completo | `Non applicabile — solo API` | `Non applicabile — solo API` | Completo |
| **CLI / Tool da terminale** | Config/stato locale o `Non applicabile` | Catalogo comandi, flag, exit code, output | Architettura comandi/core | `Non applicabile — interfaccia CLI` | `Non applicabile — interfaccia CLI` | Packaging/distribuzione/CI |
| **Bot (Telegram/Slack/ecc.)** | Completo (stato sessioni/utenti) | Comandi bot + webhook provider | Completo | `Non applicabile` (o mini-app/admin UI se prevista) | `Non applicabile` (o mini-app/admin UI se prevista) | Completo |
| **Static Site / Frontend-only** | `Non applicabile` (o headless CMS) | API esterne consumate o `Non applicabile` | `Non applicabile` | Completo (Web) | Completo (SSG/SPA) | Hosting statico/CDN + CI/CD |

Regola per sezioni o file non applicabili:
- Scrivi sempre `Non applicabile — [motivo sintetico e concreto]` (mai lasciare
  vuoto né lasciare `[...]`).

---

## 7. Definizione di "Template Compilato" e Audit di Coerenza Incrociata

Un set di specifiche è pronto per l'approvazione **solo** quando supera
**tutti** i seguenti controlli:

### 7.1 Completezza formale
- [ ] Nessun segnaposto `[...]`, `[da compilare]` o `TODO` residuo in nessuno
      dei 10 file di specifica.
- [ ] Ogni sezione non applicabile è marcata esplicitamente `Non applicabile — [motivo]`.
- [ ] Tutte le librerie chiave (ORM, validazione, UI, auth, test, logging, ecc.)
      sono nominate esplicitamente con versioni/range coerenti.
- [ ] Tutti i file riportano lo stato aggiornato nell'intestazione.

### 7.2 Coerenza incrociata (Cross-File Audit)
- [ ] **Dominio ↔ DB:** ogni entità e stato di `functional-spec.md` ha una
      rappresentazione coerente in `database-schema.md` (inclusi vincoli,
      enum, relazioni, **chiavi primarie intere**, **`created_at`/`updated_at`
      automatici a livello DB** e **migrazioni idempotenti `up`/`down`
      retrocompatibili**, salvo deroga esplicita confermata dall'utente).
- [ ] **Funzionalità ↔ API:** ogni user story MVP in `functional-spec.md` è
      coperta dagli endpoint/operazioni/comandi in `api-spec.md`.
- [ ] **API ↔ DB ↔ Frontend:** i nomi dei campi, i tipi, la paginazione e i
      codici di errore in `api-spec.md` combaciano con `database-schema.md`,
      `architecture-backend.md` e `architecture-frontend.md`.
- [ ] **Design ↔ Frontend ↔ Mockup ↔ Funzionalità:** i token, il tema, i
      componenti, i layout, il microcopy e i requisiti di accessibilità in
      `design-spec.md` coincidono con `architecture-frontend.md`, usano la
      terminologia di `functional-spec.md` e tracciano eventuali mockup in
      `mockup/mockup.md` (oppure entrambi i documenti sono marcati
      `NON APPLICABILE` se non è prevista interfaccia grafica).
- [ ] **API ↔ Security:** il **Preset di sicurezza** e i check di `security.md`
      sono coerenti con `request.md`; ogni endpoint in `api-spec.md` ha una
      regola chiara nella matrice ruoli/permessi di `security.md` e rispetta lo
      stesso meccanismo di autenticazione descritto in `architecture-backend.md`
      e `architecture-frontend.md`.
- [ ] **Configurazione ↔ Infra ↔ Security:** ogni variabile d'ambiente e
      segreto citato in backend/frontend/DB/integrazioni è censito nella tabella
      `.env` di `infrastructure.md` e classificato in `security.md`.
- [ ] **Stack ↔ Coding Standards ↔ CI/CD:** linguaggio, framework, linter,
      formatter, test runner e comandi standard in `coding-standards.md`
      coincidono esattamente con `architecture-backend.md`,
      `architecture-frontend.md` e gli step della pipeline CI in
      `infrastructure.md`.
- [ ] **Scope ↔ Implementation Plan:** ogni funzionalità `MVP` in
      `functional-spec.md` è assegnata a una milestone di
      `implementation-plan.md`, e ogni scelta architetturale rilevante ha un ADR.
- [ ] **Versionamento & Changelog:** la strategia di versionamento aggiornato
      ad ogni modifica e il supporto changelog (incluso formato con versione,
      data, titolo ed elenco puntato se su file) sono definiti in
      `coding-standards.md` e coerenti con `api-spec.md`,
      `architecture-frontend.md`, `infrastructure.md` e `implementation-plan.md`.

---

## 8. Come Concludere la Fase 1

Al termine della compilazione e dell'audit, presenta all'utente un **Riepilogo
Esecutivo** conciso contenente:
1. Sintesi dello stack e dell'architettura scelta (backend, frontend, DB, infra).
2. Elenco delle **Decisioni Architetturali (ADR)** principali e delle eventuali
   **Assunzioni** prese al posto dell'utente.
3. Eventuali **Questioni Aperte** non bloccanti (se ancora presenti) con proposta.
4. Richiesta esplicita di revisione e conferma prima di avviare la Fase 2
   (sviluppo).

---

## 9. Regole Operative per l'AI Sviluppatrice (Fase 2 — Implementazione)

Quando le specifiche sono marcate `APPROVATO` e l'utente richiede lo sviluppo:

1. **Ordine di lettura prima di scrivere codice:**
   1. `implementation-plan.md` (roadmap, ADR, ordine milestone)
   2. `coding-standards.md` (convenzioni, guardrail AI, comandi standard)
   3. `infrastructure.md` (setup locale, `.env.example`, Docker, CI)
   4. `database-schema.md`, `api-spec.md`, `security.md`
   5. `architecture-backend.md`, `design-spec.md`, `architecture-frontend.md`, `functional-spec.md`
   6. `mockup/mockup.md` e relativi file nella cartella `mockup/` (se presenti — usarli come guida generale di layout/funzioni, applicando comunque design system, responsive, accessibilità e ottimizzazioni UI/UX)
2. **Sviluppo incrementale e verificabile:**
   - Procedi **una milestone alla volta** seguendo `implementation-plan.md`.
   - Non passare alla milestone successiva finché i **criteri di verifica** della
     milestone corrente (build, lint, typecheck, test automatici, migrazioni,
     smoke test) non passano con successo.
3. **Fedeltà alle specifiche (Spec-Driven Development):**
   - Implementa esattamente lo schema dati, i contratti API, i permessi di
     sicurezza e i criteri di accettazione definiti nei template.
   - Se durante lo sviluppo emerge un impedimento tecnico reale o un requisito
     mancante, **non deviare silenziosamente**: proponi la modifica all'utente e,
     una volta approvata, aggiorna i file di specifica interessati (e aggiungi
     un ADR) per mantenerli sincronizzati.
4. **Infrastruttura reale e funzionante fin dalla Milestone 0:**
   - Genera subito `.env.example`, configurazione locale riproducibile (es.
     `docker-compose.yml`), script di migrazione/seed, linter/typecheck, suite di
     test funzionante e pipeline CI di base.
5. **Qualità, sicurezza e versionamento by default:**
   - Applica tutti i guardrail in `coding-standards.md` e tutte le contromisure
     in `security.md` (validazione input, controlli autorizzazione/IDOR, nessun
     segreto hardcoded, gestione errori centralizzata, test negativi di accesso).
   - **Ad ogni modifica/milestone**, aggiorna la **versione dell'applicazione**
     e, se previsto dalla strategia scelta, aggiungi/aggiorna la voce nel file
     changelog (con *versione, data, titolo ed elenco puntato delle modifiche*).
   - Al completamento di ogni milestone, aggiorna lo stato delle checklist in
     `implementation-plan.md` e riporta all'utente cosa è stato realizzato e
     verificato.
