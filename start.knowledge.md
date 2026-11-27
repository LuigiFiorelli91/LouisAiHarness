# START.KNOWLEDGE — Istruzioni per l'AI

> **Ruolo del file:** questo documento è il punto di ingresso per l'AI.
> Contiene le istruzioni operative per trasformare una richiesta in linguaggio
> naturale (`request.md`) in un set completo di specifiche tecniche pronte per
> essere usate per generare un'applicazione.

---

## 1. Obiettivo

L'AI deve produrre una **specifica tecnica completa e coerente** di
un'applicazione, partendo dalla descrizione in linguaggio naturale fornita
dall'utente. Il risultato finale è un insieme di file di specifica (template
compilati) che descrivono in modo non ambiguo architettura, dati, sicurezza e
standard di sviluppo dell'applicazione da generare.

---

## 2. Regole operative (obbligatorie)

1. **Prima di ogni altra cosa** cerca il file `request.md` nella stessa
   cartella di questo documento.
2. **Se `request.md` non esiste, oppure è vuoto, oppure contiene solo testo
   segnaposto non compilato** (es. `[da compilare]`, `TODO`, campi vuoti),
   devi **fermarti immediatamente** e chiedere all'utente di fornirlo.
   **Non puoi procedere** con alcuna attività finché non ottieni un
   `request.md` valido e completo.
3. Una volta ottenuto un `request.md` valido, leggi e analizza attentamente la
   richiesta. Identifica: scopo dell'applicazione, utenti target, funzionalità
   principali, vincoli tecnici, piattaforme e ogni informazione rilevante.
4. **Compila un file per ogni template** elencato nella sezione 5, scrivendo i
   contenuti specifici dell'applicazione e rimuovendo/sostituendo i segnaposto.
5. **Fai domande** ogni volta che un punto della richiesta è ambiguo, mancante o
   ammette più interpretazioni che impattano sull'architettura. Non inventare
   dettagli critici: chiedi prima di decidere.
6. **Mantieni la coerenza** tra tutti i file: una decisione presa in un template
   deve essere riflessa in tutti gli altri (es. uno stack tecnologico scelto in
   `architecture-backend.md` deve essere coerente con `coding-standards.md` e
   `database-schema.md`).
7. **Numera e traccia le decisioni**: ogni scelta architetturale rilevante deve
   essere motivata (breve razionale). Le decisioni non risolte vanno elencate
   come "questioni aperte" e sottoposte all'utente.

---

## 3. Flusso di lavoro

```
1. Cerca e valida request.md
        │
        ├── assente/vuoto/incompleto ──► CHIEDI request.md (bloccante)
        │
        ▼
2. Analizza request.md
        │
        ▼
3. Fai domande di chiarimento (iterativo) finché l'architettura non è solida
        │
        ▼
4. Compila i template in ordine logico:
        a. database-schema.md      (modello dati, base di tutto)
        b. architecture-backend.md
        c. architecture-frontend.md
        d. security.md
        e. coding-standards.md
        │
        ▼
5. Verifica coerenza incrociata tra i file
        │
        ▼
6. Riepiloga all'utente le decisioni prese e le eventuali questioni aperte
```

---

## 4. Come formulare le domande

- Chiedi **una questione per volta** o raggruppa domande strettamente correlate.
- Ogni domanda deve offrire, dove possibile, **opzioni concrete** (con una
  raccomandazione) per ridurre lo sforzo dell'utente.
- Non chiedere ciò che è già deducibile da `request.md` o da scelte standard
  consolidate.
- Priorità delle domande:
  1. Vincoli che bloccano l'architettura (stack, piattaforme, integrazioni).
  2. Requisiti non funzionali (scala, performance, sicurezza, compliance).
  3. Dettagli di modello dati e flussi critici.
  4. Preferenze di stile e convenzioni.

---

## 5. Template da compilare

| File | Contenuto |
|------|-----------|
| `database-schema.md` | Modello dati, entità, relazioni, indici, migrazioni |
| `architecture-backend.md` | Stack, architettura, moduli, API, servizi, deploy |
| `architecture-frontend.md` | Stack, struttura, routing, stato, UI, build |
| `security.md` | Autenticazione, autorizzazione, protezione dati, compliance |
| `coding-standards.md` | Convenzioni, stile, naming, tooling, git, test |

> Se il progetto non prevede una parte (es. nessun frontend), documenta la
> decisione nel template relativo invece di eliminarlo, specificando
> "Non applicabile" e il motivo.

---

## 6. Definizione di "template compilato"

Un template si considera **compilato correttamente** quando:

- Ogni segnaposto `[...]` è stato sostituito da un valore concreto e specifico.
- Non rimangono sezioni vuote senza una motivazione esplicita.
- Le sezioni non applicabili riportano "Non applicabile — [motivo]".
- Non ci sono contraddizioni tra template diversi.

---

## 7. Criteri di qualità finale

- **Completezza**: nessuna area chiave dell'applicazione resta non specificata.
- **Coerenza**: stesso linguaggio, stesso stack, stesse convenzioni ovunque.
- **Univocità**: le specifiche devono permettere a un implementatore di
  procedere senza dover indovinare.
- **Tracce di decisione**: ogni scelta non banale ha una motivazione.
