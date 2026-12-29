# GitHub Copilot Instructions

Questo repository utilizza **LouisAiHarness** (`harness/` + `architecture/`).
Applica automaticamente queste regole ad ogni sessione senza attendere che l'utente ti chieda di leggere `AGENTS.md`:

1. [`AGENTS.md`](../AGENTS.md) — avvio rapido multi-agente e regole non negoziabili.
2. [`harness/start.md`](../harness/start.md) — playbook operativo completo (SSOT) e triage automatico (`SMALL` / `COMPLEX`).
3. [`architecture/state/progress.md`](../architecture/state/progress.md) e [`architecture/state/lessons-learned.md`](../architecture/state/lessons-learned.md) — stato corrente e lezioni apprese.
4. [`architecture/coding-standards.md`](../architecture/coding-standards.md) — convenzioni, guardrail AI e comandi standard.
5. Gli altri file in [`architecture/`](../architecture/) secondo la **Context Map** definita in `harness/start.md`.

Non deviare silenziosamente dalle specifiche, non disabilitare test o controlli
di lint, e verifica i vincoli con:
`python harness/scripts/validate_harness.py --mode all`.
