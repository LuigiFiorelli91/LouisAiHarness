# SECURITY-AUDIT — Playbook di Analisi Sicurezza, Report e Piano di Risoluzione

> **Scopo del file:** questo playbook trasforma qualsiasi agente AI in un
> **Security Auditor Senior (difensivo)** lanciabile **in qualsiasi momento** su
> qualsiasi repository (con o senza `architecture/` già compilato) per:
> 1. costruire un **piano di verifica sicurezza mirato** allo stack reale del repo;
> 2. eseguire l'audit al livello di profondità scelto (**Veloce**, **Medio** o **Completo**);
> 3. produrre un **Report di Sicurezza dettagliato** con gravità, evidenze reali e indicazioni concrete di risoluzione;
> 4. permettere all'utente di **scegliere quali vulnerabilità risolvere** e generare un **Piano di Risoluzione** verificabile (integrato con l'harness se presente).
>
> **Come lanciarlo in qualsiasi momento:**
> > *"Leggi `harness/security-audit.md` ed esegui un'analisi di sicurezza sul repository."*
> *(Puoi anche specificare subito il livello: `"controllo veloce"`, `"controllo medio"` oppure `"controllo completo"`.)*

---

## 1. Regole Vincolanti dell'Audit

1. **Modalità rigorosamente sola lettura durante l'analisi:** nelle Fasi 1–4 **NON modificare mai** codice sorgente, configurazioni, dipendenze o file di infrastruttura. L'unico file che puoi scrivere su richiesta (o al termine del report) è il report di audit / piano di risoluzione.
2. **Zero falsi positivi e zero invenzioni:** ogni vulnerabilità segnalata DEVE basarsi su **evidenza reale verificata nel codice, nelle configurazioni o nell'output di comandi/scanner** (file, righe esatte, simbolo/configurazione). Se un sospetto non è confermabile, segnalalo esplicitamente come `DA VERIFICARE` e non come vulnerabilità confermata.
3. **Analisi difensiva e responsabile:** non generare exploit distruttivi né eseguire test contro ambienti di produzione remoti. Tutti i controlli si eseguono localmente sul codice, sulle configurazioni e su eventuali strumenti di analisi/audit locali.
4. **Adattamento automatico allo stack:** se una categoria di controllo non è pertinente (es. sicurezza LLM su un'app senza AI, o frontend su un backend solo API), marcala `Non applicabile — [motivo]` invece di saltarla silenziosamente.
5. **Nessuna modifica senza selezione e conferma esplicita dell'utente:** dopo il report, attendi sempre che l'utente scelga **quali** vulnerabilità risolvere e confermi il **Piano di Risoluzione** prima di toccare il codice.

---

## 2. Livelli di Profondità Selezionabili (`VELOCE` / `MEDIO` / `COMPLETO`)

Se l'utente **non ha già specificato** il livello nel prompt iniziale, chiediglielo subito **prima di avviare la scansione profonda** presentando queste 3 opzioni:

| Livello | Durata stimata | Obiettivo | Domini coperti |
|---|---|---|---|
| **`VELOCE`** *(Quick Triage)* | ~5–15 min | Intercettare subito rischi critici/immediati (pre-commit, check rapido, triage) | **D1** Segreti & Config esposte, **D2** Dipendenze critiche (SCA), **D3** Auth/Access Control ovvi, **D4** Injection palesi (SQLi, Cmd, XSS, Path Traversal), **D8** Errori critici di configurazione (CORS `*`, debug in prod) |
| **`MEDIO`** *(Standard Audit — Raccomandato)* | ~15–45 min | Copertura sistematica OWASP Web + API e sicurezza applicativa standard | Tutto `VELOCE` **+** **D3** completo (Auth, Sessioni/JWT, RBAC, IDOR/BOLA, Mass Assignment, CSRF, Rate Limit), **D4** completo (Validazione, Upload, CSV/PDF Injection, SSRF), **D5** Crittografia & Segreti, **D6** Logging/Error Handling sicuro, **D7** Security Headers/TLS/Proxy/Docker base, allineamento con `architecture/security.md` (se presente) |
| **`COMPLETO`** *(Deep & Exhaustive Audit)* | ~45+ min | Analisi approfondita end-to-end su ogni superficie possibile del repository | Tutto `MEDIO` **+** analisi *source-to-sink* su tutti gli endpoint/handler, **D8** Infrastruttura/Hardening/CI-CD/Supply Chain/Installer, **D9** Business Logic & Race Conditions (TOCTOU, lock DB, abuso risorse), **D10** Multi-Tenancy, Real-Time/WebSocket/Centrifugo & Webhook, **D11** Sicurezza Frontend avanzata, **D12** Sicurezza AI/LLM *(se presente)*, **D13** Privacy/GDPR & Copertura Test di Sicurezza |

---

## 3. Flusso Operativo in 6 Fasi

### Fase 1 — Discovery del Repository e Mappatura Superfici di Attacco
Prima di definire il piano, esplora in sola lettura il repository per identificare:
1. **Stack tecnologico reale:** linguaggi, framework BE/FE, package manager, versioni runtime, DBMS, ORM/query builder, librerie auth/crypto.
2. **Superfici esposte:** endpoint HTTP/REST/GraphQL/RPC, canali Real-Time (WebSocket/SSE/Centrifugo), webhook in ingresso/uscita, form upload/export, CLI/script, bot, cron job, pannelli admin.
3. **Configurazioni e infrastruttura:** `.env*`, `config/`, `Dockerfile`, `docker-compose*`, Nginx/Caddy/Apache, `systemd`, script di build/install (`build.sh`, `install.sh`), workflow CI/CD (`.github/workflows/*`, ecc.).
4. **Contesto Harness (se presente):** leggi `architecture/security.md`, `architecture/api-spec.md`, `architecture/infrastructure.md` e `architecture/request.md` per verificare anche eventuali **deroghe già accettate (`SEC-DER-XXX`)** e il **Preset di Sicurezza (`A / B / C / D`)**.

---

### Fase 2 — Selezione Livello e Piano di Verifica Mirato
1. Se l'utente non ha già scelto tra **`VELOCE`**, **`MEDIO`** e **`COMPLETO`**, chiedigli di selezionare il livello (indicando **`MEDIO`** come raccomandato di default, oppure **`COMPLETO`** prima di un rilascio in produzione).
2. Presenta un **Piano di Verifica Compatto** adattato allo stack rilevato:
   - elenco dei domini che verranno verificati (tra D1–D13);
   - elenco dei file/directory critici e degli strumenti automatici locali che intendi lanciare (es. `npm audit`, `composer audit`, `pip-audit`, `govulncheck`, `bandit`, `phpstan`, `eslint`, ricerca pattern segreti/injection).
3. Se l'utente ha già indicato il livello nel prompt iniziale, presenta brevemente il piano e **procedi direttamente con la Fase 3** senza bloccare il flusso.

---

### Fase 3 — Esecuzione dell'Audit Approfondito (Catalogo Completo D1–D13)

Esegui i controlli previsti dal livello scelto (`VELOCE`: D1, D2, D3-base, D4-base, D8-critici; `MEDIO`: D1–D7; `COMPLETO`: D1–D13), combinando **ispezione manuale mirata del codice** e **comandi di audit locali**.

#### D1 — Segreti, Credenziali e Gestione Configurazioni
- Ricerca di API key, token, password, chiavi private (`BEGIN PRIVATE KEY`), connection string, JWT secret, webhook secret hardcoded in codice, test, script, YAML, JSON o commenti.
- Verifica `.gitignore` (file `.env`, `config/config.json`, chiavi `*.pem`/`*.key`, backup DB/dump esclusi da Git).
- Verifica eventuale esposizione di file di configurazione dentro directory pubbliche/webroot (`public/`, `dist/`, `static/`).
- *(Livello `COMPLETO`)* Verifica storia Git recente (`git log -p` / file tracciati) per segreti committati per errore in passato.

#### D2 — Dipendenze e Supply Chain (SCA)
- Esecuzione dei tool di audit disponibili per lo stack (es. `npm audit`, `pnpm audit`, `composer audit`, `pip-audit` / `safety`, `cargo audit`, `govulncheck`, `dotnet list package --vulnerable`).
- Verifica presenza e integrità dei lockfile (`package-lock.json`, `pnpm-lock.yaml`, `composer.lock`, `poetry.lock`, `go.sum`), dipendenze deprecate/non mantenute o versioni non pinnate (`latest`, `*`).
- *(Livello `COMPLETO`)* Analisi di script post-install sospetti, immagini Docker non pinnate (`:latest`), download binari negli script senza verifica checksum SHA256.

#### D3 — Autenticazione, Sessioni e Controllo Accessi (OWASP A01 / A07 / API1 / API2 / API5)
- **Default-Deny:** verifica sistematica che ogni route/endpoint/comando sensibile richieda autenticazione e autorizzazione esplicita.
- **IDOR / BOLA (Object-Level Authorization):** controllo che ogni lettura/modifica/cancellazione verifichi la proprietà/appartenenza della risorsa all'utente o tenant autenticato (non solo che l'utente sia loggato).
- **BFLA (Function-Level Authorization) & Privilege Escalation:** verifica che utenti normali non possano invocare endpoint admin/moderatore o cambiare il proprio ruolo.
- **Mass Assignment / Over-Posting:** verifica accept-list esplicita dei campi aggiornabili nei DTO/validator (mai binding diretto del body su modelli DB con campi come `role`, `is_admin`, `tenant_id`, `status`).
- **Password & Credenziali:** algoritmo di hashing forte (`Argon2id` o `bcrypt` >= 12; segnalare `MD5`, `SHA1`, `SHA256` puro, testo in chiaro), confronto constant-time per token/HMAC (`hash_equals` / `timingSafeEqual`), protezione user enumeration.
- **Sessioni & Token (Cookie / JWT):**
  - Cookie con flag `HttpOnly`, `Secure`, `SameSite=Lax|Strict`, rigenerazione ID sessione al login, revoca effettiva al logout/cambio password;
  - JWT: verifica firma rigorosa, algoritmo pinnato (prevenzione `alg: none` e confusion RS256/HS256), scadenza breve (`exp`), claims `iss`/`aud`/`sub`, chiave ad alta entropia, rotazione/revoca refresh token.
- **Brute-Force & Rate Limiting:** presenza di throttling su login, registrazione, reset password, OTP/2FA, form pubblici e endpoint costosi.
- **CSRF:** protezione su endpoint state-changing quando si usano cookie di sessione (token CSRF / `SameSite` + controllo `Origin`/`Referer`).

#### D4 — Input Validation, Injection e Gestione File (OWASP A03 / A04 / A10)
- **SQL / NoSQL / ORM Injection:** verifica query parametrizzate / prepared statements ovunque; attenzione a concatenazioni su `ORDER BY`, `LIMIT`, nomi colonne/tabelle, `LIKE`, raw query.
- **Command Injection / Code Injection:** verifica di ogni uso di `exec`, `shell_exec`, `system`, `passthru`, `proc_open`, `child_process`, `subprocess(shell=True)`, `eval`, `Function`, deserializzazione insicura (`unserialize`, `pickle`, `yaml.load` senza `SafeLoader`).
- **XSS (Reflected, Stored, DOM) & Template Injection (SSTI):** verifica escaping contestuale, sanitizzazione input/output, usi di `dangerouslySetInnerHTML`, `v-html`, `innerHTML`, `{!! !!}`, `|safe`, rendering HTML/Markdown non sanitizzato.
- **Path Traversal & File Inclusion:** verifica su ogni percorso costruito da input utente (canonicalizzazione `realpath` + controllo prefisso directory consentita).
- **Upload File Sicuri:** controllo dimensione massima, verifica MIME reale/magic bytes (non solo estensione o header `Content-Type`), rinomina file con nomi casuali, storage fuori dalla webroot / esecuzione script disabilitata.
- **Export & Generazione Documenti:** protezione da **CSV Formula Injection** (`=`, `+`, `-`, `@`, `\t`, `\r` all'inizio cella), SSRF/XSS in generatori PDF/HTML-to-PDF, XML External Entities (**XXE**).
- **SSRF (Server-Side Request Forgery):** controllo di ogni chiamata HTTP server-side verso URL influenzabili dall'utente (blocco IP privati/loopback/link-local/metadata cloud `169.254.169.254`, allowlist schemi/domini, gestione redirect).

#### D5 — Crittografia e Protezione Dati (OWASP A02)
- Algoritmi obsoleti o insicuri (`MD5`, `SHA1`, `DES`, `RC4`, `ECB`, chiavi corte, IV/nonce statici o riutilizzati).
- Generazione numeri casuali crittograficamente sicuri (CSPRNG: `random_bytes`, `crypto.randomBytes`, `secrets`, `crypto/rand` — segnalare `Math.random()`, `rand()`, `mt_rand()`, `uniqid()` per token/password/ID segreti).
- Protezione dati sensibili a riposo e in transito (TLS 1.2+, nessuna disabilitazione di verifica certificati `verify=False`, `CURLOPT_SSL_VERIFYPEER=false`, `NODE_TLS_REJECT_UNAUTHORIZED=0`).

#### D6 — Logging, Error Handling e Information Disclosure (OWASP A05 / A09)
- Nessuno stack trace, query SQL, percorso interno filesystem o versione dettagliata di server/framework esposti nelle risposte di errore in produzione.
- Nessun dato riservato nei log (password, token JWT/sessione, API key, cookie, carte di credito, PII non mascherati).
- Protezione da Log Injection (CRLF/JSON escaping) e presenza di audit log sugli eventi critici (login falliti, azioni admin, cambi permessi, accessi negati).

#### D7 — Sicurezza Web, Header HTTP, CORS e Proxy
- **Security Headers:** `Content-Security-Policy` (assenza di `unsafe-inline`/`unsafe-eval` ingiustificati), `Strict-Transport-Security` (HSTS), `X-Content-Type-Options: nosniff`, `X-Frame-Options` / `frame-ancestors`, `Referrer-Policy`, `Permissions-Policy`.
- **CORS:** mai `Access-Control-Allow-Origin: *` combinato con `Access-Control-Allow-Credentials: true`; mai reflection cieca dell'header `Origin`.
- **Limiti richiesta:** `client_max_body_size` / body size limit, timeout connessioni, protezione payload JSON profondamente annidati o oversized.

#### D8 — Infrastruttura, Container, CI/CD e Script di Deploy *(Completa in `COMPLETO`; critici in `VELOCE`/`MEDIO`)*
- **Docker / Container:** utente non-root (`USER`), immagini pinnate, nessun segreto nei layer `ENV`/`ARG`/`COPY`, `.dockerignore` completo, nessuna porta DB/cache esposta su `0.0.0.0`.
- **Reverse Proxy / Server (Nginx, Apache, systemd):** blocchi `deny all` su file nascosti/config/backup, servizi interni (DB, Redis, Centrifugo) vincolati solo su `127.0.0.1`/socket, permessi file config (`0640`/`0600`).
- **CI/CD & Script (`build.sh`, `install.sh`, GitHub Actions):** `permissions:` minimali (least privilege), actions pinnate, nessuna injection tramite `${{ github.event.* }}` in `run:`, gestione sicura file temporanei (`mktemp`), quoting variabili shell, nessuna modifica distruttiva non autorizzata a file di sistema.

#### D9 — Business Logic Flaws e Race Conditions *(Livello `COMPLETO`)*
- Operazioni concorrenti critiche senza transazione/lock (`SELECT ... FOR UPDATE`, vincoli `UNIQUE`, idempotency key): double-spend, doppi voti/prenotazioni, superamento limiti/quote, bypass di macchine a stati.
- Bypass di flussi multi-step (saltare step di verifica/pagamento/approvazione).
- Abuso di risorse / DoS applicativo (paginazione senza limite massimo, query N+1 o filtri senza indici su endpoint pubblici, ReDoS su regex complesse, zip bomb).

#### D10 — Multi-Tenancy, Real-Time / Push e Webhook *(Livello `COMPLETO`)*
- **Multi-Tenancy:** isolamento rigoroso su ogni query, cache key, file storage e job asincrono (nessun accesso cross-tenant).
- **Real-Time (WebSocket / SSE / Centrifugo):** autenticazione all'handshake/sottoscrizione, token JWT scoped per canale e a breve scadenza, isolamento namespace multi-app, assenza di dati sensibili/PII sul broker (pattern Push-to-Invalidate), verifica `Origin`, limiti connessioni.
- **Webhook:** verifica firma crittografica HMAC con confronto constant-time, controllo timestamp anti-replay, idempotenza su `event_id`.

#### D11 — Sicurezza Frontend & Client-Side *(Livello `COMPLETO`)*
- Token/segreti sensibili esposti in `localStorage`/`sessionStorage` (valutazione rischio XSS) o in variabili build client (`VITE_*`, `NEXT_PUBLIC_*`, `REACT_APP_*`).
- **Open Redirect** su parametri `next`/`redirect`/`returnUrl`, **Clickjacking**, **Prototype Pollution**, `target="_blank"` senza `rel="noopener noreferrer"`, `postMessage` senza verifica rigorosa di `event.origin`.

#### D12 — Sicurezza AI / LLM *(Livello `COMPLETO`, solo se presenti integrazioni AI)*
- Prompt Injection / Indirect Prompt Injection (separazione netta istruzioni di sistema vs dati utente/esterni non fidati).
- Data/PII Leakage verso provider LLM esterni (mascheramento/minimizzazione).
- Validazione rigorosa degli output LLM prima di eseguirli/renderizzarli/salvarli e principio del minimo privilegio su tool/function calling (Excessive Agency).

#### D13 — Privacy, Compliance e Copertura Test di Sicurezza *(Livello `COMPLETO`)*
- Minimizzazione dati, retention, flussi export/cancellazione (GDPR se applicabile), esposizione involontaria di campi sensibili nelle risposte API.
- Verifica presenza di **test di sicurezza automatici** (test negativi `401`, `403`, IDOR, Mass Assignment, XSS, SQLi, rate limit) e controllo anti-test-gaming (nessun test disabilitato/skippato).

---

### Fase 4 — Produzione del Report di Sicurezza

Al termine dell'analisi, produci un **Report di Sicurezza completo e strutturato** usando il formato obbligatorio della Sezione 4:
- **Se il repository ha una cartella `architecture/`**, proponi (o salva su richiesta dell'utente) il report in `architecture/security-audit-YYYY-MM-DD.md` oltre a mostrarne il riepilogo completo in chat.
- **Scala di severità univoca:**
  - **`CRITICA`:** compromissione diretta del sistema/DB, esposizione segreti/credenziali reali, RCE/SQLi/Auth bypass totale, leak massivo dati riservati → *risoluzione immediata obbligatoria*.
  - **`ALTA`:** IDOR/BOLA, privilege escalation, XSS stored, CSRF su azioni critiche, vulnerabilità dipendenze con exploit noto, hashing debole → *risoluzione prioritaria prima del rilascio*.
  - **`MEDIA`:** hardening mancante (CSP/headers, rate limit parziale), leak informativi moderati, validazioni incomplete, configurazioni sub-ottimali → *pianificare risoluzione a breve*.
  - **`BASSA`:** difese in profondità, miglioramenti di igiene del codice/configurazione a basso rischio sfruttabile → *risolvere in manutenzione ordinaria*.
  - **`INFO`:** osservazioni architetturali, hardening opzionali o deroghe già documentate (`SEC-DER-XXX`).

---

### Fase 5 — Selezione Interattiva delle Vulnerabilità da Risolvere

Subito dopo il report, **NON modificare ancora nulla**: presenta all'utente una **Tabella Decisionale Compatta** ordinata per severità e chiedi esplicitamente quali voci vuole risolvere:

```markdown
## Quali vulnerabilità vuoi risolvere?

| ID | Severità | Titolo | Area / File | Effort stimato |
|---|---|---|---|---|
| `SEC-001` | `CRITICA` | ... | `...` | Basso / Medio / Alto |
| `SEC-002` | `ALTA` | ... | `...` | ... |

Rispondi indicandomi quali voci includere nel **Piano di Risoluzione**:
- **"Tutte"** (risolvi tutte le vulnerabilità `CRITICA` → `BASSA`)
- **"Solo Critiche e Alte"**
- **"Solo: `SEC-001`, `SEC-003`, ..."** (selezione personalizzata)
- Puoi anche indicare eventuali voci da marcare come **rischio accettato / rimandato** (es. *"Escludi `SEC-005` perché..."*).
```

---

### Fase 6 — Creazione del Piano di Risoluzione (e Conferma Prima di Implementare)

Dopo la scelta dell'utente, genera un **Piano di Risoluzione operativo e verificabile**:
1. **Integrazione con LouisAiHarness (se presente):**
   - Se il repository usa `architecture/changes/` e le modifiche impattano sicurezza/contratti/multi-modulo (`COMPLEX`), crea il piano persistito in `architecture/changes/CR-XXX-security-remediation.md` (o `BUG-XXX-security-remediation.md`) seguendo `harness/protocols/change-request.md`.
   - Se il repository **non** usa l'harness, presenta il piano strutturato in chat (e, se l'utente vuole, salvalo in `SECURITY-REMEDIATION-PLAN.md`).
2. **Contenuto obbligatorio del Piano di Risoluzione:**
   - **Perimetro selezionato:** lista degli ID `SEC-XXX` inclusi e lista separata degli ID esclusi/accettati (con motivazione e eventuale aggiornamento di `architecture/security.md` Sezione 1.4 `SEC-DER-XXX`).
   - **Ordine di esecuzione ragionato:** sequenza a step (Critiche e quick-win prima, gestione dipendenze tra fix, eventuali rotazioni segreti/chiavi manuali a carico dell'operatore).
   - **Dettaglio per ogni `SEC-XXX`:**
     - file da modificare (codice, config, infra, documentazione/specifiche);
     - modifica tecnica esatta prevista;
     - **test di regressione / sicurezza negativo obbligatorio** che dimostri la chiusura della vulnerabilità (es. test che prima fallisce/riproduce il problema e dopo passa).
   - **Verifica finale (Gate di Chiusura):** lint, typecheck, suite test completa (inclusi nuovi test sicurezza), re-run degli scanner (`npm audit` / `composer audit` / ecc.), build e (se presente) `python harness/scripts/validate_harness.py --mode all`.
3. **Stop per approvazione:** chiedi conferma esplicita (*"Confermi questo Piano di Risoluzione per avviare l'implementazione?"*) prima di applicare qualsiasi modifica al codice.

---

## 4. Formato Obbligatorio del Report di Sicurezza

```markdown
# Security Audit Report — [Nome Progetto]

- **Data:** YYYY-MM-DD
- **Livello Audit:** `VELOCE` | `MEDIO` | `COMPLETO`
- **Commit / Branch analizzato:** `<branch @ git-sha o working tree>`
- **Stack rilevato:** `[es. PHP 8.3/Slim + React 19/Vite + MariaDB + Nginx + Centrifugo]`
- **Preset di Sicurezza di riferimento:** `[es. Preset B da architecture/security.md | Non definito — standard OWASP produzione]`

---

## 1. Executive Summary

- **Valutazione sintetica rischio complessivo:** `CRITICO` | `ALTO` | `MODERATO` | `BASSO`
- **Conteggio vulnerabilità rilevate:**
  - **Critiche:** `X`
  - **Alte:** `Y`
  - **Medie:** `Z`
  - **Basse:** `W`
  - **Informative:** `K`
- **Punti di forza rilevati:** *(elencare 2–4 controlli già implementati bene nel repo)*
- **Priorità immediate (Top 3):** *(sintesi dei rischi più urgenti)*

---

## 2. Copertura Audit e Strumenti Eseguiti

| Dominio | Stato | Note / Strumenti eseguiti |
|---|---|---|
| D1 — Segreti & Configurazioni | `OK` / `FINDING` / `NON APPLICABILE` / `FUORI LIVELLO` | ... |
| D2 — Dipendenze (SCA) | `...` | `es. npm audit, composer audit` |
| D3 — Auth, Sessioni & Access Control | `...` | ... |
| D4 — Input Validation, Injection & File | `...` | ... |
| D5 — Crittografia & Protezione Dati | `...` | ... |
| D6 — Logging & Error Handling | `...` | ... |
| D7 — Web Headers, CORS & Proxy | `...` | ... |
| D8 — Infrastruttura, Container & CI/CD | `...` | ... |
| D9 — Business Logic & Race Conditions | `...` | ... |
| D10 — Multi-Tenancy, Real-Time & Webhook | `...` | ... |
| D11 — Sicurezza Frontend & Client-Side | `...` | ... |
| D12 — Sicurezza AI / LLM | `...` | ... |
| D13 — Privacy, Compliance & Test Sicurezza | `...` | ... |

---

## 3. Dettaglio Vulnerabilità Rilevate

*(Ordinate sempre da `CRITICA` → `ALTA` → `MEDIA` → `BASSA` → `INFO`. Se nessuna vulnerabilità rilevata, dichiararlo esplicitamente.)*

### `SEC-001` — [Titolo chiaro e specifico]
- **Severità:** `CRITICA` | `ALTA` | `MEDIA` | `BASSA` | `INFO`
- **Dominio / Riferimento:** `es. D3 — OWASP A01:2021 / CWE-639 (IDOR)`
- **Dove:** `percorso/file.ext#L42-L68` *(elencare tutti i punti interessati)*
- **Evidenza reale:** descrizione oggettiva di ciò che fa oggi il codice/configurazione (con breve estratto o output dello scanner).
- **Impatto e scenario di rischio:** cosa può succedere concretamente se sfruttata (chi può sfruttarla, quali dati/funzioni sono esposti).
- **Come risolverla (Remediation consigliata):**
  1. Passi tecnici concreti e specifici per lo stack del repository (non consigli generici).
  2. Eventuali azioni operative collegate (es. rotazione chiavi, migrazione dati, aggiornamento config proxy).
  3. Test di verifica/regressione consigliato per confermare la chiusura.
- **Effort stimato:** `Basso (< 30 min)` | `Medio (1–3 ore)` | `Alto (> 3 ore)`

---

## 4. Tabella Decisionale — Selezione per Piano di Risoluzione

| ID | Severità | Titolo | Dove | Effort |
|---|---|---|---|---|
| `SEC-001` | `CRITICA` | ... | `...` | ... |

*(Chiedi all'utente quali `SEC-XXX` vuole risolvere per generare il Piano di Risoluzione della Fase 6.)*
```
