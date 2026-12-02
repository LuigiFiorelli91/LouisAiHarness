# IMPLEMENTATION PLAN — TaskTrack CLI (Profilo LITE)

- **Stato:** `APPROVATO`
- **Ultimo aggiornamento:** `2026-12-03`
- **Dipendenze:** tutti i file di specifica precedenti

---

## 1. Registro delle Decisioni Architetturali (ADR)

| ID | Decisione | Alternative considerate | Motivazione / Trade-off | Impatto | Stato |
|---|---|---|---|---|---|
| `ADR-001` | Python 3.11+ stdlib (`argparse`, `sqlite3`) senza framework esterni | Click + SQLAlchemy, Rust/Clap | Avvio istantaneo, zero dipendenze runtime, massima portabilità cross-OS | `database-schema.md`, `api-spec.md`, `coding-standards.md` | Approvato |

---

## 2. Assunzioni, Rischi e Deroghe

- **Assunzioni (`ASM-001`):** il DB risiede su disco locale dell'utente (nessun accesso concorrente multi-macchina).
- **Rischi (`RSK-001`):** file SQLite bloccato da processi concorrenti → mitigazione con `PRAGMA journal_mode=WAL` e `busy_timeout=3000`.
- **Deroghe:** Nessuna deroga.

---

## 3. Roadmap Condensata (Profilo LITE)

### Milestone 0 — Fondamenta, Migrazioni SQLite e CI
- **Obiettivo:** struttura package `src/tasktrack/`, `.env.example`, runner migrazioni SQL `up`/`down`, `ruff`/`mypy`/`pytest`, versione `0.1.0`, `CHANGELOG.md`.
- **Requisiti coperti:** Setup (`infrastructure.md`, `database-schema.md`, `coding-standards.md`).
- **Task:**
  - [x] Inizializzare `pyproject.toml` (v`0.1.0`), `.env.example`, `CHANGELOG.md` e CI workflow.
  - [x] Implementare runner migrazioni idempotente + `000001_init_tasks.up.sql` / `.down.sql` con trigger `updated_at`.
  - [x] Verificare ciclo `up -> down -> up` nei test automatici.
- **Gate M0:** `ruff check . && mypy --strict src tests && pytest -q` verdi + `tasktrack --version` restituisce `0.1.0`.

### Milestone 1 — Comandi Core CLI (MVP Completo)
- **Obiettivo:** implementare e testare tutti i comandi MVP (`add`, `list`, `done`) e la verifica runtime finale.
- **Requisiti coperti:** `FR-001`, `FR-002`, `FR-003`, `BR-001`, `BR-002`.
- **Task:**
  - [x] Implementare `tasktrack add` (`FR-001`, `BR-001`) + test unit/integration.
  - [x] Implementare `tasktrack list` con filtri e `--json` (`FR-002`) + test unit/integration.
  - [ ] Implementare `tasktrack done` / `--reopen` (`FR-003`, `BR-002`) + verifica aggiornamento trigger `updated_at`.
  - [ ] Eseguire verifica runtime end-to-end da terminale e Review finale (`harness/protocols/review-protocol.md`).
- **Gate M1:** tutti i comandi standard verdi, `FR-001`/`FR-002`/`FR-003` marcati `verified` in `architecture/state/features.json` con evidenze reali, `validate_harness.py` verde.
