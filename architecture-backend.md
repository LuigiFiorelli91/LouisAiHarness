# ARCHITECTURE BACKEND — Specifica architetturale lato server

> **Scopo:** definire stack, architettura, organizzazione del codice, API e
> aspetti operativi del backend. Deve essere coerente con `database-schema.md`,
> `security.md` e `coding-standards.md`.

---

## 1. Stack tecnologico

- **Linguaggio:** [...]
- **Framework / runtime:** [...] (es. FastAPI, Spring Boot, Express/NestJS, ...)
- **Gestione pacchetti/build:** [...]
- **Versioni pinning:** [...]
- **Motivazione delle scelte:** [...]

---

## 2. Stile architetturale

- **Modello:** monolite / microservizi / modulare (modular monolith) / serverless:
  [...]
- **Motivazione:** [...]
- **Eventuale suddivisione in servizi/moduli e responsabilità:** [...]

---

## 3. Struttura del progetto

Descrivere la struttura ad alto livello di directory e il ruolo di ciascuna.

```
[...]  (albero delle directory)
```

---

## 4. Strati e responsabilità

- **API/Controller layer:** [...]
- **Service/business layer:** [...]
- **Repository/data access layer:** [...]
- **Domain/entità:** [...]
- **DTO / mapping:** [...]

---

## 5. API e contratti

- **Stile API:** REST / GraphQL / gRPC / WebSocket: [...]
- **Convenzioni di versioning:** [...] (es. `/api/v1`)
- **Formato di risposta standard (successo/errore):** [...]
- **Paginazione, filtri, ordinamento:** [...]
- **Documentazione API:** [...] (es. OpenAPI/Swagger, ...)
- **Link al catalogo endpoint (se `api-spec.md` presente):** [...]

---

## 6. Gestione errori e risposte

- Strategia di gestione centralizzata degli errori: [...]
- Struttura degli errori e codici: [...]

---

## 7. Autenticazione e autorizzazione

> Dettagli di sicurezza in `security.md`; qui solo l'integrazione architetturale.

- Meccanismo di autenticazione applicato agli endpoint: [...]
- Punti di enforcement (middleware, guard, filter): [...]
- Ruoli/permessi e come vengono applicati: [...]

---

## 8. Persistenza e accesso dati

- Riferimento a `database-schema.md`: [...]
- Pattern di accesso (ORM, query builder, raw SQL): [...]
- Strategia di transazioni e consistenza: [...]

---

## 9. Comunicazione e integrazioni

- **Comunicazione sincrona/asincrona interna:** [...]
- **Code / broker:** [...] (se applicabile)
- **Integrazioni esterne e relativi client/adapter:** [...]
- **Politica di retry / circuit breaker / timeout:** [...]

---

## 10. Cache

- Livelli di cache e chiavi: [...]
- Strategia di invalidazione: [...]

---

## 11. Job asincroni e pianificazione

- Job in background / scheduler: [...]
- Strumenti (cron, worker, queue): [...]

---

## 12. Configurazione e ambienti

- Gestione configurazione (env, file, vault): [...]
- Variabili per ambiente (dev, staging, prod): [...]
- Segreti: rinvio a `security.md`

---

## 13. Logging e osservabilità

- Livelli e formato log: [...]
- Strumenti di log/monitoring/tracing: [...]
- Metriche chiave: [...]

---

## 14. Test

- Strategia e livelli di test (unit, integration, e2e): [...]
- Strumenti: [...]

---

## 15. Deploy e infrastruttura

- Target di deploy (container, VM, serverless, PaaS): [...]
- CI/CD: [...]
- Strategia di scaling: [...]

---

## 16. Questioni aperte

- [ ] ...
