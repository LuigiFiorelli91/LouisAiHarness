---
trigger: always_on
description: LouisAiHarness auto-bootstrap and SSOT workflow rules for Windsurf
---

# Windsurf Rules — LouisAiHarness

Questo repository utilizza **LouisAiHarness** (`harness/` + `architecture/`).
Applica automaticamente questo flusso ad ogni sessione senza attendere che l'utente ti chieda di leggere `AGENTS.md`:

1. Consulta [`AGENTS.md`](../../AGENTS.md) e il playbook master [`harness/start.md`](../../harness/start.md) (oppure [`harness/check-request.md`](../../harness/check-request.md) per compilare `architecture/request.md`).
2. Leggi lo stato corrente in `architecture/state/progress.md`, `architecture/state/features.json` e `architecture/state/lessons-learned.md`.
3. Carica solo i file di `architecture/` pertinenti al task tramite la **Context Map** (`harness/start.md` Sezione 9.2).
4. Rispetta i confini di autonomia, il triage `SMALL`/`COMPLEX` (`harness/start.md` Sezione 10.0), il divieto di Test Gaming e il Circuit Breaker (3 tentativi).
5. Prima di chiudere verifica con `python harness/scripts/validate_harness.py --mode all` e aggiorna `architecture/state/progress.md` e `architecture/changes/HISTORY.md`.
