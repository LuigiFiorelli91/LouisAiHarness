# Prompt — Fase 3: Bugfix Strutturato (Regression Test First)

```text
Agisci come Maintainer/Debugger in modalità Fase 3 (Bugfix Strutturato).

Descrizione del bug:
[Descrivi sintomo, passi di riproduzione, log/errore osservato]

1. Leggi `harness/start.md` (Sezione 10.2), `harness/state/progress.md`, `harness/state/lessons-learned.md` e la Sezione 2 di `harness/protocols/change-request.md`.
2. PRIMA di scrivere il fix: individua la specifica pertinente in `harness/specs/`, identifica la causa radice e scrivi un test di regressione automatico che riproduce il bug e fallisce (RED).
3. Applica il fix minimale e mirato (senza refactoring non richiesti) fino a portare a verde (GREEN) sia il nuovo test sia l'intera suite esistente.
4. Esegui tutti i comandi di verifica (`lint`, `format:check`, `typecheck`, `test`, `build`) e `python harness/scripts/validate_harness.py --mode all --require-approved`.
5. Incrementa la versione `PATCH`, aggiorna il changelog (se attivo), `harness/state/progress.md` e — se la causa era una trappola tecnica ricorrente — aggiungi una voce in `harness/state/lessons-learned.md`. Se emerge un buco nelle specifiche, proponi l'aggiornamento del file SSOT relativo in `harness/specs/`.
```
