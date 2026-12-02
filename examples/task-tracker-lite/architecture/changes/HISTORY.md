# HISTORY — Storico delle Modifiche (TaskTrack CLI)

> Registro cronologico delle evoluzioni e dei fix di `TaskTrack CLI`.

| ID | Data | Track | Versione | Titolo / Sintesi | Piano persistito | File `architecture/` aggiornati | Stato / Commit |
|---|---|---|---|---|---|---|---|
| `CR-001` | `2026-12-03` | `COMPLEX` | `0.3.0` | Supporto data di scadenza (`due_date`) sui task e filtro `--overdue` | [`CR-001-due-date-filter.md`](./CR-001-due-date-filter.md) | `functional-spec.md`, `database-schema.md`, `api-spec.md` | `PROPOSTA` |
| `CHG-001` | `2026-12-03` | `SMALL` | `0.2.1` | Migliorato messaggio di errore su `stderr` quando il titolo supera 140 caratteri | Diretta (`SMALL`) | Nessuno (comportamento già in `BR-001`) | `COMPLETATA — b2c3d4e` |
| `INIT` | `2026-12-02` | `BASELINE` | `0.1.0` | Setup iniziale, migrazioni SQLite `up`/`down` e comandi core M0–M1 | [`../implementation-plan.md`](../implementation-plan.md) | Tutti i file applicabili | `IN_PROGRESS — a1b2c3d` |
