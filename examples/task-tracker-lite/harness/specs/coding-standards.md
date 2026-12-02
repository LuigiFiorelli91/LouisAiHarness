# CODING STANDARDS — TaskTrack CLI (Profilo LITE)

- **Stato:** `APPROVATO`
- **Ultimo aggiornamento:** `2026-12-03`
- **Dipendenze:** `infrastructure.md`

---

## 1. Convenzioni e Tooling
- **Lingua codice:** Inglese; **Lingua output CLI:** Italiano.
- **Stile & Lint:** `ruff check .` e `ruff format --check .` (PEP 8, max line 100).
- **Typecheck:** `mypy --strict src tests`.
- **Testing:** `pytest -q` (pattern Arrange–Act–Assert, DB SQLite temporaneo isolato per ogni test).
- **Versionamento & Changelog:** SemVer in `pyproject.toml` (SSOT), esposto da `tasktrack --version`, con `CHANGELOG.md` aggiornato ad ogni modifica (versione, data, titolo, elenco puntato).

## 2. Guardrail AI
- Query SQLite esclusivamente parametrizzate (`?`), zero string interpolation SQL.
- Rispetto integrale dei vincoli DB (`id INTEGER PK`, `created_at`/`updated_at` automatici DB, migrazioni `up`/`down` idempotenti).
- Divieto assoluto di test gaming (`.skip`, `# type: ignore` non giustificati) e applicazione del Circuit Breaker dopo 3 tentativi falliti.

## 10. Contratto dei Comandi Standard

| Scopo | Comando canonico | Note |
|---|---|---|
| Lint | `ruff check .` | Bloccante in CI |
| Format check | `ruff format --check .` | Bloccante in CI |
| Typecheck | `mypy --strict src tests` | Bloccante in CI |
| Test | `pytest -q` | Unit + Integration + migrazioni `up -> down -> up` |
| Validazione Harness | `python harness/scripts/validate_harness.py --mode all` | Exit code 0 richiesto |
