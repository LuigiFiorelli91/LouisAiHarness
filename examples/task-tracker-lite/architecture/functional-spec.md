# FUNCTIONAL SPEC — TaskTrack CLI (Profilo LITE)

- **Stato:** `APPROVATO`
- **Ultimo aggiornamento:** `2026-12-03`
- **Dipendenze:** `request.md`

---

## 1. Sintesi del prodotto e perimetro

- **Nome progetto:** `TaskTrack CLI`
- **Visione e obiettivo primario:** Gestione istantanea, offline e scriptabile di task personali da riga di comando.
- **Metriche di successo (KPI):** Esecuzione comandi < 100 ms su 10.000 task; 100% copertura unit/integration sulle regole di business.
- **Perimetro MVP:** Creazione task (`FR-001`), elenco/filtri + JSON (`FR-002`), completamento/riapertura task (`FR-003`).
- **Out of Scope:** Sincronizzazione cloud, autenticazione, GUI/Web UI.

---

## 2. Glossario di dominio

| Termine di business | Definizione precisa | Identificatore tecnico |
|---|---|---|
| Attività / Task | Singola azione tracciabile con titolo, priorità e stato | `tasks` / `Task` |
| Priorità | Urgenza dell'attività (`low`, `medium`, `high`) | `priority` |
| Stato | Stato del ciclo di vita (`todo`, `done`) | `status` |

---

## 3. Ruoli

| ID Ruolo | Nome ruolo | Descrizione | Autenticazione | Scope dati |
|---|---|---|---|---|
| `ROLE_LOCAL_USER` | Utente locale | Proprietario della workstation | No | Database locale |

---

## 4. Catalogo Requisiti Funzionali

### `FR-001` — Creazione di un nuovo task
- **Priorità:** MVP
- **Attore/i:** `ROLE_LOCAL_USER`
- **User Story:** Come utente locale, voglio aggiungere un task da terminale con titolo e priorità per tracciare rapidamente cosa devo fare.
- **Criteri di accettazione:**
  - **Dato** un database inizializzato **Quando** eseguo `tasktrack add "Scrivere test" --priority high` **Allora** il task viene salvato con `status = todo`, ID intero progressivo e codice uscita `0`.
  - **Dato** un titolo vuoto o superiore a 140 caratteri **Quando** eseguo `tasktrack add ""` **Allora** il comando fallisce con messaggio leggibile su `stderr` ed exit code `2` (`BR-001`).

### `FR-002` — Elenco e filtraggio task (testo e JSON)
- **Priorità:** MVP
- **Attore/i:** `ROLE_LOCAL_USER`
- **User Story:** Come utente locale, voglio elencare i miei task filtrandoli per stato e priorità (anche in JSON) per consultare le priorità o integrare script.
- **Criteri di accettazione:**
  - **Dato** task esistenti con stati diversi **Quando** eseguo `tasktrack list --status todo` **Allora** vengono mostrati solo i task in stato `todo` ordinati per priorità e data creazione.
  - **Dato** il flag `--json` **Quando** eseguo `tasktrack list --json` **Allora** `stdout` contiene esclusivamente un array JSON valido.

### `FR-003` — Completamento e riapertura task
- **Priorità:** MVP
- **Attore/i:** `ROLE_LOCAL_USER`
- **User Story:** Come utente locale, voglio marcare un task come completato o riaprirlo per mantenere aggiornato lo stato del lavoro.
- **Criteri di accettazione:**
  - **Dato** un task esistente con `id = 1` in stato `todo` **Quando** eseguo `tasktrack done 1` **Allora** lo stato passa a `done`, `updated_at` viene aggiornato dal DB ed exit code è `0`.
  - **Dato** un ID inesistente **Quando** eseguo `tasktrack done 999` **Allora** il comando stampa un errore chiaro su `stderr` ed esce con codice `3` (`BR-002`).

---

## 5. Regole di Business

| ID | Regola | Entità | Violazione |
|---|---|---|---|
| `BR-001` | Il titolo di un task dopo trim deve avere lunghezza tra 1 e 140 caratteri; la priorità deve essere `low`, `medium` o `high` | `tasks` | Exit code `2` + errore su `stderr` |
| `BR-002` | Ogni operazione su ID inesistente restituisce errore esplicito senza alterare altri record | `tasks` | Exit code `3` (`TASK_NOT_FOUND`) |
