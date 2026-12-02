# CHANGE REQUEST & BUGFIX — Template Operativi (Fase 3 — Evoluzione)

> **Scopo:** gestire l'evoluzione del software **dopo la v1** (nuove feature,
> modifiche ai requisiti, refactoring rilevanti e bugfix) in modo rapido ma
> disciplinato, mantenendo sincronizzate specifiche, codice, test, versione e
> changelog — senza dover rifare l'intera Fase 1.
>
> **Uso pratico:** copia la sezione pertinente in un nuovo file dedicato dentro
> `harness/changes/` (es. `harness/changes/CR-001-export-pdf.md` o
> `harness/changes/BUG-001-timezone-slot.md`).

---

## 1. Template Change Request (`CR-XXX`) — Nuova Feature o Modifica Requisiti

### Intestazione
- **ID:** `CR-XXX`
- **Titolo:** `[Titolo breve della modifica]`
- **Stato:** `[PROPOSTA | APPROVATA | IN_CORSO | COMPLETATA]`
- **Data:** `[YYYY-MM-DD]`
- **Tipo bump versione previsto:** `[MINOR (nuova feature retrocompatibile) | MAJOR (breaking change) | PATCH]`

### 1.1 Richiesta e Valore
- **Cosa cambia / cosa si aggiunge:** `[Descrizione chiara in linguaggio semplice]`
- **Fuori perimetro (cosa NON cambia):** `[Evita scope creep]`
- **Criteri di accettazione (Given / When / Then):**
  - **Dato** `[...]` **Quando** `[...]` **Allora** `[...]`.
  - **Dato** `[caso limite/errore]` **Quando** `[...]` **Allora** `[...]`.

### 1.2 Analisi di Impatto sui Documenti SSOT (`harness/specs/`)
*(Seleziona solo i file realmente impattati e aggiorna SOLO quelli prima di scrivere codice.)*

- [ ] `harness/specs/functional-spec.md` — nuovi `FR-XXX` / `BR-XXX` / stati
- [ ] `harness/specs/database-schema.md` — nuove tabelle/colonne/indici + nuova migrazione `up`/`down` retrocompatibile
- [ ] `harness/specs/api-spec.md` — nuovi endpoint/eventi/comandi o campi payload
- [ ] `harness/specs/security.md` — nuovi ruoli/permessi, dati sensibili, superfici di attacco
- [ ] `harness/specs/architecture-backend.md` — nuovi moduli, job, librerie, integrazioni
- [ ] `harness/specs/design-spec.md` — nuovi token, componenti o pattern UX
- [ ] `harness/specs/architecture-frontend.md` — nuove rotte, schermate, stati UI
- [ ] `harness/specs/infrastructure.md` — nuove env var (`.env.example`), servizi, CI/CD
- [ ] `harness/specs/coding-standards.md` — nuovi comandi o convenzioni
- [ ] `harness/specs/implementation-plan.md` — nuovo ADR (se scelta architetturale)

### 1.3 Mini-Piano di Implementazione e Verifica
- [ ] Aggiornare i file SSOT spuntati sopra + aggiungere i nuovi `FR-XXX` in `harness/state/features.json`.
- [ ] Implementare le modifiche (rispettando `harness/specs/coding-standards.md` e migrazioni `up`/`down` se tocca il DB).
- [ ] Scrivere/aggiornare unit, integration, security (401/403/IDOR) ed E2E test.
- [ ] Verificare runtime + tutti i comandi standard (`lint`, `typecheck`, `test`, `build`) + `python harness/scripts/validate_harness.py --mode all --require-approved`.
- [ ] Incrementare la **versione** dell'app, aggiornare il **changelog** (se attivo) e `harness/state/progress.md`.

---

## 2. Template Bugfix Strutturato (`BUG-XXX`)

### Intestazione
- **ID:** `BUG-XXX`
- **Titolo:** `[Sintomo breve del bug]`
- **Severità:** `[CRITICAL | HIGH | MEDIUM | LOW]`
- **Stato:** `[APERTO | RIPRODOTTO | RISOLTO | VERIFICATO]`
- **Data:** `[YYYY-MM-DD]`

### 2.1 Riproduzione (Obbligatoria Prima del Fix)
- **Comportamento atteso** *(riferimento spec `FR-XXX` / `BR-XXX`)*: `[...]`
- **Comportamento osservato:** `[...]`
- **Passi di riproduzione / input:** `[...]`
- **Test di regressione che fallisce (RED):** `[Percorso file test e comando eseguito che dimostra il bug prima del fix]`

### 2.2 Analisi Causa Radice (Root Cause)
- **Causa tecnica:** `[Perché accade davvero — non limitarsi al sintomo]`
- **File coinvolti:** `[...]`
- **Le specifiche avevano un'ambiguità o un buco?** `[No | Sì — indicare quale file in harness/specs/ va chiarito]`

### 2.3 Fix e Verifica (GREEN)
- [ ] Fix minimale e mirato implementato (senza refactoring non correlati).
- [ ] Il test di regressione ora passa (`GREEN`) insieme all'intera suite esistente.
- [ ] Controlli qualità verdi (`lint`, `typecheck`, `test`, `build`) + `validate_harness.py`.
- [ ] Incremento versione `PATCH` + voce changelog (se attivo) + aggiornamento `harness/state/progress.md`.
- [ ] Se il bug è derivato da una trappola tecnica o assunzione errata, aggiunta una voce in `harness/state/lessons-learned.md`.
