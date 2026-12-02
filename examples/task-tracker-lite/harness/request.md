# REQUEST — Richiesta applicazione (Esempio Compilato)

## 1. Identità del progetto `[OBBLIGATORIO]`

- **Nome del progetto:** `TaskTrack CLI`
- **Riassunto in una frase:** Un tool da terminale locale e veloce per gestire attività personali con priorità, stati e persistenza su SQLite.
- **Tipo di iniziativa:**
  - [x] Nuovo progetto da zero (greenfield)
  - [ ] Evoluzione / riscrittura di un sistema esistente
  - [ ] Prototipo / Proof of Concept (PoC)
  - [x] Prodotto destinato alla produzione (MVP → evoluzione continua)
- **Profilo Harness desiderato:**
  - [x] **LITE** — PoC, script, CLI o micro-tool locale
  - [ ] **STANDARD**
  - [ ] **FULL**
  - [ ] **Proponi tu**

---

## 2. Problema, scopo e obiettivi `[OBBLIGATORIO]`

### 2.1 Quale problema risolve e perché serve?
Gli sviluppatori che lavorano da terminale perdono tempo passando tra app web lente per annotare e spuntare task giornalieri. Serve uno strumento locale istantaneo, offline e scriptabile anche in formato JSON.

### 2.2 Obiettivi principali
1. Creare, filtrare e completare un task da terminale in meno di 100 ms.
2. Garantire persistenza affidabile in un database SQLite locale con migrazioni versionate.
3. Offrire output sia leggibile a schermo sia `--json` per automazioni.

### 2.3 Cosa NON deve fare l'applicazione `[CONSIGLIATO]`
- Nessuna sincronizzazione cloud, nessun login multi-utente e nessuna interfaccia web nella v1.

---

## 3. Utenti target, ruoli e accesso `[OBBLIGATORIO]`

### 3.1 Chi userà l'applicazione?

| Ruolo / Tipo utente | Chi è | Cosa può fare in sintesi | Deve fare login? |
|---|---|---|---|
| Utente locale | Sviluppatore sulla propria macchina | Crea, elenca, completa ed elimina task locali | No |

### 3.2 Come accedono gli utenti?
- [x] Nessun login richiesto (strumento locale monoutente)

### 3.3 Multi-organizzazione / multi-tenant?
- [x] No, un'unica organizzazione / spazio condiviso

---

## 4. Funzionalità principali e priorità `[OBBLIGATORIO]`

| # | Area / Modulo | Descrizione della funzionalità | Chi la usa | Priorità |
|---|---|---|---|---|
| 1 | Gestione Task | Aggiungere un task con titolo e priorità (`low`, `medium`, `high`) | Utente locale | MVP |
| 2 | Consultazione | Elencare i task filtrando per stato (`todo`, `done`) e priorità, con opzione `--json` | Utente locale | MVP |
| 3 | Stato Task | Marcare un task come completato (`done`) o riaprirlo (`todo`) | Utente locale | MVP |

---

## 5. Tipo di applicazione, piattaforme e canali `[OBBLIGATORIO]`

- [x] **Strumento CLI / Script / Automazione da terminale**

**Note su piattaforme:** compatibile con Windows, macOS e Linux (Python 3.11+).

---

## 6. Dati, file e contenuti gestiti `[OBBLIGATORIO]`

### 6.1 Informazioni principali
- `Task`: identificativo intero, titolo (obbligatorio, max 140 caratteri), stato (`todo` / `done`), priorità (`low` / `medium` / `high`), timestamp creazione e modifica automatici.

### 6.2 File, immagini, documenti o media
- [x] No, solo dati testuali/numerici

---

## 10. Vincoli tecnici e preferenze `[FACOLTATIVO]`

- **Linguaggi / Framework:** Python 3.11+, libreria standard (`argparse`, `sqlite3`) senza dipendenze pesanti.
- **Database:** SQLite 3 locale con PK intere, `created_at`/`updated_at` automatici e migrazioni SQL manuali `up`/`down`.
- **Versionamento e Changelog:** SemVer (`0.1.0`) + file `CHANGELOG.md` aggiornato ad ogni modifica + flag `--version`.
- **Sicurezza:** Preset A — Base (tool locale monoutente offline, query parametrizzate).
