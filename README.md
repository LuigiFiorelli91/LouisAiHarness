# Template Universale per la Progettazione e Realizzazione di Applicazioni

Questo repository contiene un sistema strutturato di template progettato per trasformare un'idea descritta in linguaggio naturale in una **specifica tecnica completa, coerente e pronta per lo sviluppo** (infrastruttura + applicazione), adatta a qualsiasi tipo di software (Web App, Mobile App, Desktop, API/Microservizi, CLI, Bot, SaaS, app AI, ecc.).

---

## Come funziona (in 3 passi)

### Passo 1 — L'utente compila `request.md` (e facoltativamente `mockup/`)
Apri [`request.md`](./request.md) e descrivi ciò che vuoi realizzare.
- Non serve essere tecnici: ogni sezione contiene spiegazioni, opzioni selezionabili ed esempi pratici.
- Le sezioni sono marcate come **`[OBBLIGATORIO]`**, **`[CONSIGLIATO]`** o **`[FACOLTATIVO]`**.
- Su qualsiasi aspetto tecnico o su cui hai dubbi puoi scrivere semplicemente **`proponi tu`**: l'AI ti sottoporrà opzioni sensate con una raccomandazione chiara.
- **Mockup facoltativi:** se hai wireframe, schizzi o immagini di pagine/funzioni, inseriscili nella cartella `mockup/` e descrivili in [`mockup/mockup.md`](./mockup/mockup.md). L'AI li userà come indicazione generale di layout e potrà ottimizzarli.

### Passo 2 — L'AI ti intervista e compila tutte le specifiche
Avvia il tuo agente AI con un prompt simile a:

> *"Leggi `start.knowledge.md` e `request.md`, poi segui rigorosamente il flusso indicato."*

L'AI:
1. Verifica che `request.md` contenga le informazioni minime necessarie.
2. Ti fa domande mirate (raggruppate in pochi punti alla volta) su dubbi, ambiguità e scelte critiche, **proponendo sempre opzioni concrete e una raccomandazione**.
3. Compila in ordine logico tutti i template di specifica, adattandoli al tipo di applicazione richiesta.
4. Esegue un controllo di coerenza incrociata tra tutti i documenti e ti presenta un riepilogo finale per l'approvazione.

### Passo 3 — Sviluppo dell'applicazione
Una volta approvate le specifiche, puoi passare i documenti compilati allo stesso agente AI (o a un agente dedicato allo sviluppo) con un prompt simile a:

> *"Le specifiche sono approvate. Segui `start.knowledge.md` (sezione Sviluppo) e `implementation-plan.md` per implementare il progetto milestone per milestone, verificando ogni fase prima di passare alla successiva."*

---

## Mappa dei file

| File | Compilato da | Scopo |
|---|---|---|
| `README.md` | Già pronto | Questa guida introduttiva al workflow. |
| `request.md` | **Utente** | Input iniziale in linguaggio naturale: idea, utenti, funzionalità, vincoli, priorità. |
| `mockup/mockup.md` | **Utente** *(facoltativo)* | Indice e descrizione di eventuali immagini/wireframe inseriti nella cartella `mockup/` (usati dall'AI come guida generale di layout, ottimizzabili). |
| `start.knowledge.md` | Già pronto | Playbook operativo per l'AI: regole obbligatorie, intervista, ordine di compilazione, cross-check e regole di sviluppo. |
| `functional-spec.md` | **AI** | Specifica funzionale formale: glossario, ruoli, user stories con criteri di accettazione, flussi, regole di business, edge case. |
| `database-schema.md` | **AI** | Modello dati completo: motore DB, diagramma ER, entità, relazioni, indici, multi-tenancy, file storage, migrazioni, seed. |
| `api-spec.md` | **AI** | Contratti di interfaccia: REST/GraphQL/gRPC/WebSocket/CLI, convenzioni, catalogo endpoint/comandi, payload, errori, webhook. |
| `architecture-backend.md` | **AI** | Architettura lato server/core: stack, librerie chiave, moduli, layer, persistenza, cache, code/job, integrazioni, test. |
| `design-spec.md` | **AI** | Specifica di design, UI/UX e Design System: identità visiva, design token, temi, layout responsive, catalogo componenti e stati, pattern UX, motion, microcopy, a11y visiva. |
| `architecture-frontend.md` | **AI** | Architettura lato client (Web/Mobile/Desktop): stack, librerie chiave, mappa schermate, stati UI, routing, stato, integrazione design system, a11y tecnica, i18n. |
| `security.md` | **AI** | Sicurezza e compliance: threat model, autenticazione, matrice autorizzazioni, protezione dati, OWASP, segreti, audit, normative. |
| `infrastructure.md` | **AI** | Infrastruttura e DevOps: topologia, setup locale Docker, variabili `.env`, hosting/Cloud/IaC, CI/CD, deploy, backup/DR, osservabilità. |
| `coding-standards.md` | **AI** | Standard di codice: convenzioni, linting, typecheck, test, Git workflow, guardrail per l'AI, comandi standard, Definition of Done. |
| `implementation-plan.md` | **AI** | Piano operativo: registro decisioni architetturali (ADR), rischi/assunzioni, roadmap a milestone verificabili per lo sviluppo. |

> **Nota:** nessun file va eliminato se una componente non è prevista (ad esempio un'API pura senza interfaccia grafica). L'AI marcherà il documento relativo come `Non applicabile — [motivo]` mantenendo la struttura sempre coerente.

---

## Licenza

Questo progetto è distribuito con licenza **MIT** — vedi il file [`LICENSE`](./LICENSE) per i dettagli. Puoi riutilizzare, modificare e distribuire liberamente il codice e i template, mantenendo l'avviso di copyright e citando la fonte originale.
