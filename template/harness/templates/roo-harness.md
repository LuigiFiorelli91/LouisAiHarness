# Roo Code Rules — LouisAiHarness (Multi-Modello)

Questo repository utilizza **LouisAiHarness** (`harness/` + `architecture/`).
Applica automaticamente questo flusso ad ogni sessione (con qualsiasi modello: DeepSeek, Gemini, Claude, ChatGPT/GPT, modelli locali/OpenRouter) senza attendere che l'utente ti chieda di leggere `AGENTS.md`:

1. Consulta `AGENTS.md` e il playbook master `harness/start.md` (oppure `harness/check-request.md` per compilare `architecture/request.md`).
2. Leggi lo stato corrente in `architecture/state/progress.md`, `architecture/state/features.json` e `architecture/state/lessons-learned.md`.
3. Carica solo i file di `architecture/` pertinenti al task tramite la **Context Map** (`harness/start.md` Sezione 9.2).
4. Rispetta i confini di autonomia (`harness/start.md` Sezione 9.4), il triage `SMALL`/`COMPLEX` (Sezione 10.0), il divieto di Test Gaming e il Circuit Breaker (stop dopo 3 tentativi falliti sullo stesso errore).
5. Prima di chiudere verifica con `python harness/scripts/validate_harness.py --mode all` e aggiorna `architecture/state/progress.md` e `architecture/changes/HISTORY.md`.
