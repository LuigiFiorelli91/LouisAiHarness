# LESSONS LEARNED — TaskTrack CLI

## Regole Operative Apprese

### `LL-001` — Trigger `AFTER UPDATE` su SQLite e ricorsione
- **Data / Contesto:** `2026-12-02 — M0 / SQLite migrations`
- **Ambito:** `DB`
- **Sintomo / Errore riscontrato:** Il trigger `AFTER UPDATE` su `tasks` aggiornava `updated_at` in modo ricorsivo se `PRAGMA recursive_triggers = ON`.
- **Causa radice:** Mancava la guardia `WHEN NEW.updated_at = OLD.updated_at` nella definizione del trigger.
- **Regola per le prossime sessioni:** Ogni trigger SQLite su `updated_at` deve includere la clausola `WHEN NEW.updated_at = OLD.updated_at` ed essere verificato anche con `recursive_triggers = ON`.
