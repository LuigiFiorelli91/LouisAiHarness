# Golden Example — `TaskTrack CLI` (Profilo `LITE`)

Questo è un **esempio completo e compilato** che mostra il livello di dettaglio
atteso dall'AI Harness su un progetto reale con **Profilo `LITE`** (strumento
CLI locale con persistenza SQLite).

Serve a due scopi:
1. **Riferimento qualitativo (Few-Shot / Golden Sample)** per umani e agenti AI.
2. **Fixture di test reale** per verificare il validatore meccanico:

```bash
python template/harness/scripts/validate_harness.py --root examples/task-tracker-lite --mode all --require-approved --strict-warnings
```
