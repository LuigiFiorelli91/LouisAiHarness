# DATABASE SCHEMA — Specifica del modello dati

> **Scopo:** definire in modo completo il modello dati dell'applicazione:
> motore, entità, attributi, relazioni, indici, migrazioni e convenzioni.
> Questo documento è la base a cui fanno riferimento backend e frontend.

---

## 1. Motore e infrastruttura dati

- **DBMS / motore:** [...] (es. PostgreSQL, MySQL, SQLite, MongoDB, ...)
- **Versioni e driver:** [...]
- **Hosting / ambiente:** [...] (locale, cloud managed, self-hosted, ...)
- **Eventuali altri datastore:** cache (Redis, ...), ricerca (Elasticsearch, ...),
  code (RabbitMQ, Kafka, ...): [...]
- **Motivazione delle scelte:** [...]

---

## 2. Convenzioni di denominazione

- **Tabelle/collezioni:** [...] (es. `snake_case` plurale)
- **Colonne/campi:** [...] (es. `snake_case`)
- **Chiavi primarie:** [...] (es. `id` UUID)
- **Chiavi esterne:** [...] (es. `<tabella>_id`)
- **Indici:** [...] (es. `idx_<tabella>_<colonna>`)
- **Timestamp/audit:** [...] (es. `created_at`, `updated_at`)

---

## 3. Entità e schema

> Per ogni entità, compilare una sottosezione seguendo il modello riportato.
> Rimuovere le entità di esempio e inserire quelle reali dell'applicazione.

### 3.1 `<Nome entità>`

- **Descrizione:** [...]
- **Responsabilità/ambito:** [...]

| Campo | Tipo | Null | Default | Vincoli | Note |
|-------|------|------|---------|---------|------|
| `id` | UUID | no | — | PK | identificativo univoco |
| `...` | ... | ... | ... | ... | ... |

- **Indici:** [...]
- **Chiavi esterne:** [...]
- **Vincoli di integrità / check:** [...]

### 3.2 `<Nome entità successiva>`

> (replicare la struttura della sezione 3.1 per ogni entità)

---

## 4. Relazioni

Descrivere le relazioni tra entità e la loro cardinalità.

| Entità A | Cardinalità | Entità B | Note |
|----------|-------------|----------|------|
| `users` | 1..n | `orders` | un utente ha molti ordini |
| `...` | ... | `...` | ... |

- **Relazioni molti-a-molti:** indicare le tabelle ponte/join: [...]
- **Cascate / on-delete:** comportamento su eliminazione: [...]

---

## 5. Dati di riferimento e enumerazioni

- **Enumerazioni / valori ammessi:** [...]
  - `<campo>`: valori possibili `[A, B, C]`
- **Tabelle di lookup / configurazione:** [...]

---

## 6. Indicizzazione e performance

- Indici necessari per le query più frequenti: [...]
- Strategia di partizionamento (se applicabile): [...]
- Vincoli di dimensione/stima volumi: [...]

---

## 7. Migrazioni e versionamento dello schema

- **Strumento di migrazione:** [...] (es. Flyway, Liquibase, Alembic, Prisma, ...)
- **Convenzioni nomi migrazioni:** [...]
- **Politica di migrazione:** solo forward / anche rollback: [...]
- **Ambienti applicati:** dev, staging, prod: [...]

---

## 8. Seed e dati iniziali

- Dati di bootstrap necessari (utenti admin, ruoli, lookup, ...): [...]
- Strategia di seeding idempotente: [...]

---

## 9. Backup, retention e disponibilità

- Politica di backup: [...]
- Retention e ripristino (RPO/RTO): [...]
- Alta disponibilità / replica: [...]

---

## 10. Questioni aperte

- [ ] ...
