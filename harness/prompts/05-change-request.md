# Prompt — Fase 3: Nuova Change Request (Feature o Modifica Post-MVP)

```text
Agisci come Maintainer in modalità Fase 3 (Change Request).

Richiesta di modifica:
[Descrivi qui la nuova funzionalità o modifica desiderata]

1. Leggi `harness/start.md` (Sezione 10.1), `harness/state/progress.md`, `harness/state/lessons-learned.md` e `harness/protocols/change-request.md`.
2. Compila una bozza di Change Request (`CR-XXX` in `harness/changes/`) con:
   - criteri di accettazione verificabili (Given/When/Then) e perimetro Out of Scope;
   - Impact Analysis esatta su quali file di `harness/specs/` sono impattati;
   - eventuali rischi, implicazioni su sicurezza/DB (migrazioni retrocompatibili) o alternative.
3. Chiedimi conferma sul piano e sull'impatto PRIMA di modificare il codice.
4. Dopo la mia approvazione: aggiorna solo i file SSOT impattati in `harness/specs/` e `harness/state/features.json`, implementa con test completi, esegui tutti i check + `python harness/scripts/validate_harness.py --mode all --require-approved`, aggiorna versione, changelog e `harness/state/progress.md`.
```
