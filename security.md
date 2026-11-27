# SECURITY — Specifica di sicurezza

> **Scopo:** definire requisiti e misure di sicurezza dell'applicazione,
> coprendo autenticazione, autorizzazione, protezione dei dati, minacce comuni
> e conformità normativa. Da applicare in modo coerente a backend e frontend.

---

## 1. Modello di minaccia e contesto

- **Livello di sensibilità dei dati:** [...]
- **Attori e superfici di attacco principali:** [...]
- **Asset da proteggere:** [...]

---

## 2. Autenticazione

- **Meccanismo:** password / SSO / OAuth2 / OIDC / MFA: [...]
- **Gestione credenziali e hashing (algoritmo, salt, pepper):** [...]
- **Politiche password (lunghezza, complessità, scadenza):** [...]
- **Gestione sessione (JWT, cookie, server-side):** [...]
- **Protezione da attacchi (brute force, credential stuffing):** [...]
- **Flussi di recupero/ripristino account:** [...]

---

## 3. Autorizzazione e controllo accessi

- **Modello:** RBAC / ABAC / ReBAC: [...]
- **Ruoli e permessi (matrice):** [...]
- **Enforcement su API e UI:** [...]
- **IDOR / controllo accessi a livello di oggetto:** [...]
- **Principio di least privilege:** [...]

---

## 4. Protezione dei dati

- **Dati in transito:** TLS, versioni, HSTS: [...]
- **Dati a riposo:** crittografia database, dischi, backup: [...]
- **Dati sensibili da cifrare/mascherare (PII, ...):** [...]
- **Gestione chiavi crittografiche:** [...]

---

## 5. Input validation e minacce comuni (OWASP Top 10)

Indicare per ciascuna voce la contromisura adottata (o "Non applicabile"):

- [ ] Injection (SQL, NoSQL, command): [...]
- [ ] Broken Authentication: [...]
- [ ] Sensitive Data Exposure: [...]
- [ ] XXE: [...]
- [ ] Broken Access Control: [...]
- [ ] Security Misconfiguration: [...]
- [ ] XSS: [...]
- [ ] Insecure Deserialization: [...]
- [ ] Using Components with Known Vulnerabilities: [...]
- [ ] Insufficient Logging & Monitoring: [...]
- [ ] SSRF: [...]
- [ ] CSRF: [...]

---

## 6. Sicurezza API e frontend

- **Security headers (CSP, X-Frame-Options, ...):** [...]
- **CORS e politica di origine:** [...]
- **Rate limiting e throttling:** [...]
- **Protezione CSRF (se cookie-based):** [...]
- **Content Security Policy e sandbox lato client:** [...]

---

## 7. Gestione dei segreti

- Dove e come vengono conservati i segreti (vault, env, gestore cloud): [...]
- Politica di rotazione: [...]
- Nessun segreto nel codice/version control: [...]

---

## 8. Logging e auditing di sicurezza

- Eventi di sicurezza da registrare (login, accessi, modifiche privilegiate): [...]
- Conservazione e integrità dei log: [...]

---

## 9. Dipendenze e supply chain

- Scansione vulnerabilità dipendenze (SCA): [...]
- Politica di aggiornamento/patching: [...]

---

## 10. Conformità normativa

- Normative applicabili (GDPR, HIPAA, PCI-DSS, ...): [...]
- Misure relative (consenso, diritto all'oblio, portabilità, ...): [...]

---

## 11. Risposta agli incidenti

- Procedura di gestione incidenti: [...]
- Punti di contatto e responsabilità: [...]

---

## 12. Questioni aperte

- [ ] ...
