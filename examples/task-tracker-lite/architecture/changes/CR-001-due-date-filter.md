# CR-001 — Supporto data di scadenza (`due_date`) e filtro `--overdue`

- **ID:** `CR-001`
- **Track:** `COMPLEX` *(richiede migrazione DB `up`/`down` + nuovo flag CLI + nuova logica di filtraggio)*
- **Stato:** `PROPOSTA`
- **Data:** `2026-12-03`
- **Tipo bump versione previsto:** `MINOR` (`0.2.1` → `0.3.0`)

---

## 1. Richiesta e Valore
- **Cosa si aggiunge:** possibilità di associare una data di scadenza opzionale (`YYYY-MM-DD`) in `tasktrack add --due <data>` e di filtrare i task scaduti con `tasktrack list --overdue`.
- **Fuori perimetro:** notifiche/promemoria automatici e task ricorrenti.
- **Criteri di accettazione (Given / When / Then):**
  - **Dato** un database migrato **Quando** eseguo `tasktrack add "Pagare F24" --due 2026-12-10` **Allora** il task viene salvato con `due_date = '2026-12-10'` ed exit code `0`.
  - **Dato** un task `todo` con `due_date` precedente alla data odierna **Quando** eseguo `tasktrack list --overdue` **Allora** viene restituito nell'elenco (escludendo i task `done`).
  - **Dato** una data non valida (`--due 99-99-9999`) **Quando** eseguo `tasktrack add` **Allora** il comando esce con codice `2` e messaggio chiaro su `stderr`.

## 2. Impact Analysis (`architecture/`)
- [x] `architecture/functional-spec.md` — aggiungere `FR-004` e `BR-003` (validazione ISO `YYYY-MM-DD`)
- [x] `architecture/database-schema.md` — nuova migrazione `000002_add_due_date.up.sql` / `.down.sql` (colonna nullable `due_date TEXT` + indice parziale)
- [x] `architecture/api-spec.md` — aggiungere flag `--due` su `add` e `--overdue` su `list`
- [ ] `architecture/security.md` — nessun impatto
- [ ] `architecture/infrastructure.md` — nessuna nuova env var

## 3. Piano di Implementazione e Verifica
- [ ] Aggiornare `functional-spec.md`, `database-schema.md`, `api-spec.md` e aggiungere `FR-004` in `architecture/state/features.json`.
- [ ] Creare migrazione `000002_add_due_date.up.sql` e `.down.sql` idempotenti e retrocompatibili (`up -> down -> up`).
- [ ] Implementare `--due` e `--overdue` + test unit/integration e verifica runtime CLI.
- [ ] Eseguire `ruff`, `mypy`, `pytest` e `validate_harness.py --mode all --require-approved`.
- [ ] Bump versione a `0.3.0`, aggiornamento `CHANGELOG.md`, `architecture/state/progress.md` e `architecture/changes/HISTORY.md`.
