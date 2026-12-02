# AGENTS — Entrypoint Universale per Agenti AI

> **Single Source of Truth (SSOT):** tutte le regole operative vincolanti di
> questo repository vivono in [`harness/start.md`](./harness/start.md). Questo
> file è un puntatore intenzionalmente snello compatibile con ogni agente AI
> (Codex, Cursor, Windsurf, Copilot, Antigravity, OpenCode, ecc.).

## Avvio Obbligatorio (Session Boot)

1. **Leggi il playbook operativo:** [`harness/start.md`](./harness/start.md).
2. **Identifica subito cosa chiede l'utente:**
   - **Compilare / verificare `request.md`:** segui [`harness/check-request.md`](./harness/check-request.md).
   - **Avviare o riprendere il progetto:** segui [`harness/start.md`](./harness/start.md) (rileva automaticamente Fase 0 Brownfield / Fase 1 Specifiche / Fase 2 Sviluppo / Fase 3 Manutenzione).
   - **Review / Adversarial QA indipendente:** segui [`harness/protocols/review-protocol.md`](./harness/protocols/review-protocol.md).
   - **Change Request / Bugfix (Fase 3):** segui `harness/start.md` Sezione 10 e [`harness/protocols/change-request.md`](./harness/protocols/change-request.md).
3. **Verifica meccanica:**
   ```bash
   python harness/scripts/validate_harness.py --mode all
   ```

## Regole Non Negoziabili (Estratto Rapido)

- **Zero invenzioni silenziose:** rispetta i confini di autonomia in `harness/start.md` (Sezione 9.4).
- **No Test Gaming:** vietato saltare test (`.skip`) o indebolire assertion/linter per forzare un verde.
- **Circuit Breaker:** dopo 3 tentativi falliti sullo stesso errore, fermati, diagnostica la causa radice e scala all'utente.
- **Handoff pulito:** prima di chiudere una sessione aggiorna `harness/state/progress.md`, `harness/state/features.json` e (se utile) `harness/state/lessons-learned.md`.

## Mappa Rapida (`harness/`)

| Percorso | Ruolo |
|---|---|
| [`harness/request.md`](./harness/request.md) | Input iniziale dell'utente |
| [`harness/check-request.md`](./harness/check-request.md) | Assistente AI guidato per compilare e validare `request.md` |
| [`harness/start.md`](./harness/start.md) | Playbook operativo master (SSOT) |
| [`harness/specs/`](./harness/specs/) | I 10 documenti di specifica SSOT |
| [`harness/state/`](./harness/state/) | `progress.md`, `features.json`, `lessons-learned.md` |
| [`harness/protocols/`](./harness/protocols/) | `review-protocol.md`, `change-request.md` |
| [`harness/prompts/`](./harness/prompts/) | Prompt pronti copia-incolla per ogni fase/ruolo |
| [`harness/scripts/validate_harness.py`](./harness/scripts/validate_harness.py) | Validatore automatico deterministico |
