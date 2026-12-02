# INFRASTRUCTURE — TaskTrack CLI (Profilo LITE)

- **Stato:** `APPROVATO`
- **Ultimo aggiornamento:** `2026-12-03`
- **Dipendenze:** `database-schema.md`

---

## 1. Ambiente Locale e CI
- **Runtime:** Python 3.11+ (nessun server cloud né Docker richiesto per uso locale).
- **Cloud / Hosting / Reverse Proxy / DR:** Non applicabile — applicazione CLI puramente locale.
- **CI:** GitHub Actions (`.github/workflows/ci.yml`) su Ubuntu + Windows con validazione harness, Ruff, Mypy e Pytest.

## 4. Catalogo Completo Variabili d'Ambiente (`.env.example` SSOT)

| Variabile | Componente | Obbligatoria | Segreto? | Default / Esempio locale | Descrizione |
|---|---|---|---|---|---|
| `TASKTRACK_DB_PATH` | `CLI` | No | No | `./data/tasktrack.sqlite` | Percorso file database SQLite locale |
| `TASKTRACK_LOG_LEVEL` | `CLI` | No | No | `INFO` | Livello log diagnostici su `stderr` |
