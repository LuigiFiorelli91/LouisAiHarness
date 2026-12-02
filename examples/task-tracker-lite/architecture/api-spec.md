# API SPEC — Interfaccia CLI TaskTrack

- **Stato:** `APPROVATO`
- **Ultimo aggiornamento:** `2026-12-03`
- **Dipendenze:** `functional-spec.md`, `database-schema.md`

---

## 1. Panoramica
- **Protocollo:** Interfaccia CLI (`tasktrack`).
- **HTTP / Real-Time / Webhook:** Non applicabile — strumento CLI puramente locale.

## 2. Catalogo Comandi CLI

| Comando | Argomenti e Flag | Output | Exit Codes | Requisito |
|---|---|---|---|---|
| `tasktrack add <title>` | `--priority low\|medium\|high` (default `medium`), `--json` | Task creato (testo o JSON) | `0` ok, `2` input invalido | `FR-001` |
| `tasktrack list` | `--status todo\|done`, `--priority low\|medium\|high`, `--json` | Tabella testo o array JSON su `stdout` | `0` ok, `2` flag invalido | `FR-002` |
| `tasktrack done <id>` | `--reopen`, `--json` | Conferma stato aggiornato | `0` ok, `2` ID non numerico, `3` non trovato | `FR-003` |
| `tasktrack --version` | — | Versione SemVer corrente | `0` ok | Versioning |
