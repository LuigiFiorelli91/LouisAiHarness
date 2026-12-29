# CLAUDE — Istruzioni Automatiche per Anthropic Claude Code / Claude

Questo repository utilizza **LouisAiHarness** (`harness/` + `architecture/`).
Applica automaticamente questo flusso ad ogni sessione senza attendere che l'utente ti chieda di leggere `AGENTS.md`:

- **Entrypoint universale:** [`AGENTS.md`](./AGENTS.md)
- **Playbook operativo master (SSOT):** [`harness/start.md`](./harness/start.md)
- **Compilazione guidata richiesta:** [`harness/check-request.md`](./harness/check-request.md)
- **Audit di sicurezza on-demand:** [`harness/security-audit.md`](./harness/security-audit.md)
- **Stato vivo multi-sessione:** [`architecture/state/progress.md`](./architecture/state/progress.md), [`architecture/state/features.json`](./architecture/state/features.json), [`architecture/state/lessons-learned.md`](./architecture/state/lessons-learned.md)
- **Specifiche SSOT:** [`architecture/`](./architecture/)

Prima di modificare codice:
1. Leggi `AGENTS.md` e `harness/start.md` (oppure `harness/check-request.md` se l'utente vuole compilare/verificare `architecture/request.md`).
2. Carica solo i file pertinenti tramite la **Context Map** (`harness/start.md` Sezione 9.2).
3. Esegui `python harness/scripts/validate_harness.py --mode all` per verificare oggettivamente lo stato del harness.
