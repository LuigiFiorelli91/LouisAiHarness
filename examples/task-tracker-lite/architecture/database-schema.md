# DATABASE SCHEMA — TaskTrack CLI

- **Stato:** `APPROVATO`
- **Ultimo aggiornamento:** `2026-12-03`
- **Dipendenze:** `functional-spec.md`

---

## 1. Motore Dati
- **DBMS primario:** SQLite 3 (libreria standard `sqlite3`, modalità WAL abilitata).
- **Riferimento ADR:** `ADR-001` in `implementation-plan.md`.
- **Altri datastore:** Non applicabile — tool CLI locale monoutente.

## 2. Convenzioni
- **Chiave primaria:** `id INTEGER PRIMARY KEY AUTOINCREMENT`.
- **Timestamp automatici a livello DB:** `created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))` e `updated_at` aggiornato automaticamente tramite trigger `AFTER UPDATE`.

## 3. Entità: `tasks`

| Campo | Tipo | Null | Default | Vincoli | PII | Note |
|---|---|---|---|---|---|---|
| `id` | `INTEGER` | no | `AUTOINCREMENT` | `PK` | No | Chiave primaria intera |
| `title` | `TEXT` | no | — | `CHECK(length(trim(title)) BETWEEN 1 AND 140)` | No | Titolo task |
| `status` | `TEXT` | no | `'todo'` | `CHECK(status IN ('todo', 'done'))` | No | Stato ciclo di vita |
| `priority` | `TEXT` | no | `'medium'` | `CHECK(priority IN ('low', 'medium', 'high'))` | No | Priorità |
| `created_at` | `TEXT` | no | UTC ISO-8601 | — | No | Creazione automatica DB |
| `updated_at` | `TEXT` | no | UTC ISO-8601 | — | No | Aggiornata via trigger `AFTER UPDATE` |

- **Indici:** `idx_tasks_status_priority (status, priority, created_at DESC)`.

## 4. Migrazioni
- **Directory:** `db/migrations/` con coppie SQL manuali `000001_init_tasks.up.sql` e `000001_init_tasks.down.sql`, idempotenti (`CREATE TABLE IF NOT EXISTS`, `CREATE TRIGGER IF NOT EXISTS`, `DROP ... IF EXISTS`) e tracciate in `schema_migrations`.
- **Verifica:** ciclo automatico `up -> down -> up` nei test di integrazione.
