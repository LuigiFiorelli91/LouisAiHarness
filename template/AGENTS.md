# AGENTS — Entrypoint Universale Multi-Modello e Multi-Agente

> **Single Source of Truth (SSOT):** tutte le regole operative vincolanti di
> questo repository vivono in [`harness/start.md`](./harness/start.md).
> Questo file è progettato per funzionare **automaticamente** con qualsiasi
> strumento e modello AI — **OpenAI Codex / ChatGPT, Anthropic Claude Code,
> Google Antigravity, Gemini CLI, GitHub Copilot, OpenCode, Cursor, Windsurf,
> Cline, Roo Code** — e con ogni famiglia di modelli (**Gemini, ChatGPT/GPT,
> Claude, DeepSeek, Qwen, Llama, ecc.**), senza che l'utente debba ricordare
> *"leggi AGENTS.md"* a ogni sessione.

## Avvio Obbligatorio (Session Boot Automatico)

Alla prima interazione in qualsiasi sessione (anche se l'utente non nomina `AGENTS.md` o `harness/`):

1. **Leggi il playbook operativo:** [`harness/start.md`](./harness/start.md) (e lo stato corrente in [`architecture/state/progress.md`](./architecture/state/progress.md)).
2. **Assicura gli entrypoint multi-agente (solo se mancanti nella root):**
   ```bash
   python harness/scripts/setup_agents.py
   ```
   *(Idempotente: crea solo i file di aggancio mancanti da `harness/templates/` senza sovrascrivere personalizzazioni.)*
3. **Instrada subito la richiesta dell'utente:**
   - **Compilare / verificare `request.md`:** segui [`harness/check-request.md`](./harness/check-request.md).
   - **Avviare, riprendere o far evolvere il progetto:** segui [`harness/start.md`](./harness/start.md) (rileva automaticamente Fase 0 Brownfield / Fase 1 Specifiche / Fase 2 Sviluppo / Fase 3 Ulteriori Sviluppi).
   - **Ulteriori sviluppi / Modifiche / Bugfix (Triage Autonomo — `harness/start.md` Sezione 10.0):**
     - **Modifica piccola (`SMALL`):** singolo modulo, nessun cambio DB/API breaking/sicurezza/infra → **esegui direttamente** con test, bump versione/changelog e riga in [`architecture/changes/HISTORY.md`](./architecture/changes/HISTORY.md).
     - **Modifica complessa (`COMPLEX`):** DB/migrazioni, nuovi contratti API/CLI, sicurezza, multi-modulo o nuove feature → **crea prima il piano persistito** in `architecture/changes/CR-XXX-<slug>.md` (o `BUG-XXX-<slug>.md`) secondo [`harness/protocols/change-request.md`](./harness/protocols/change-request.md), attendi conferma, aggiorna `architecture/`, esegui e registra in [`architecture/changes/HISTORY.md`](./architecture/changes/HISTORY.md).
   - **Review / Adversarial QA indipendente:** segui [`harness/protocols/review-protocol.md`](./harness/protocols/review-protocol.md).
   - **Audit di sicurezza on-demand (`VELOCE` / `MEDIO` / `COMPLETO`):** segui [`harness/security-audit.md`](./harness/security-audit.md).
4. **Verifica meccanica:**
   ```bash
   python harness/scripts/validate_harness.py --mode all
   ```

## Regole Non Negoziabili (Valide per Ogni Modello AI)

- **Zero invenzioni silenziose:** rispetta i confini di autonomia in `harness/start.md` (Sezione 9.4). Se un requisito critico è ambiguo, chiedi conferma proponendo opzioni concrete.
- **Context Map (Zero Context Rot):** carica solo i 2–4 file di `architecture/` pertinenti al task corrente (`harness/start.md` Sezione 9.2), mai tutto insieme.
- **No Test Gaming:** vietato saltare test (`.skip`), commentare assertion o indebolire linter/typecheck per forzare un verde.
- **Circuit Breaker:** dopo 3 tentativi falliti sullo stesso errore, fermati, diagnostica la causa radice e scala all'utente.
- **Handoff e storico puliti:** prima di chiudere aggiorna `architecture/state/progress.md`, `architecture/state/features.json`, `architecture/changes/HISTORY.md` (per ogni modifica) e `architecture/state/lessons-learned.md` (se utile).

## Mappa Rapida (`harness/` e `architecture/`)

| Percorso | Ruolo |
|---|---|
| [`architecture/request.md`](./architecture/request.md) | Input iniziale dell'utente |
| [`harness/check-request.md`](./harness/check-request.md) | Assistente AI guidato per compilare e validare `request.md` |
| [`harness/security-audit.md`](./harness/security-audit.md) | Audit di sicurezza on-demand (`VELOCE`/`MEDIO`/`COMPLETO`), report e piano di risoluzione |
| [`harness/start.md`](./harness/start.md) | Playbook operativo master (SSOT) |
| [`architecture/`](./architecture/) | I 10 documenti di specifica SSOT |
| [`architecture/changes/HISTORY.md`](./architecture/changes/HISTORY.md) | Storico cronologico delle modifiche e dei piani `CR-XXX` / `BUG-XXX` |
| [`architecture/state/`](./architecture/state/) | `progress.md`, `features.json`, `lessons-learned.md` |
| [`harness/protocols/`](./harness/protocols/) | `review-protocol.md`, `change-request.md` |
| [`harness/prompts/`](./harness/prompts/) | Prompt pronti copia-incolla per ogni fase/ruolo |
| [`harness/scripts/setup_agents.py`](./harness/scripts/setup_agents.py) | Installer/verificatore automatico degli entrypoint multi-agente |
| [`harness/scripts/validate_harness.py`](./harness/scripts/validate_harness.py) | Validatore automatico deterministico |
