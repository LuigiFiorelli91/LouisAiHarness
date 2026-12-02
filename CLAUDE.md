# CLAUDE — Istruzioni per Claude Code

Questo repository usa l'AI Harness auto-contenuto nella cartella `harness/`:

- **Entrypoint universale:** [`AGENTS.md`](./AGENTS.md)
- **Compilazione guidata richiesta:** [`harness/check-request.md`](./harness/check-request.md)
- **Playbook operativo master (SSOT):** [`harness/start.md`](./harness/start.md)
- **Stato vivo multi-sessione:** [`harness/state/progress.md`](./harness/state/progress.md), [`harness/state/features.json`](./harness/state/features.json), [`harness/state/lessons-learned.md`](./harness/state/lessons-learned.md)
- **Specifiche SSOT:** [`harness/specs/`](./harness/specs/)

Leggi `AGENTS.md` e `harness/start.md` (o `harness/check-request.md` se
l'utente vuole compilare/verificare `harness/request.md`) prima di agire, ed
esegui `python harness/scripts/validate_harness.py --mode all` per verificare
oggettivamente lo stato del harness.
