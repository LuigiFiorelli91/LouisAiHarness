# ARCHITECTURE FRONTEND — Specifica architetturale lato client

> **Scopo:** definire stack, architettura, organizzazione del codice e aspetti
> UI/UX del frontend. Deve essere coerente con `architecture-backend.md`,
> `security.md` e `coding-standards.md`.
>
> **Nota:** se l'applicazione non prevede frontend, indicarlo qui come
> "Non applicabile" con motivazione.

---

## 1. Stack tecnologico

- **Framework / libreria:** [...] (es. React, Vue, Angular, Svelte, Next.js, Nuxt, ...)
- **Linguaggio:** [...] (TypeScript / JavaScript / altro)
- **Build tool / bundler:** [...] (es. Vite, Webpack, ...)
- **Meta-framework (SSR/SSG) se applicabile:** [...]
- **Versioni pinning:** [...]
- **Motivazione delle scelte:** [...]

---

## 2. Tipo di applicazione

- **Modello di rendering:** SPA / SSR / SSG / PWA / ibrido: [...]
- **Target:** web desktop, mobile web, app mobile (vedi `request.md`): [...]
- **Supporto browser minimo:** [...]

---

## 3. Struttura del progetto

Descrivere l'albero delle directory e il ruolo di ciascuna.

```
[...]  (albero delle directory)
```

---

## 4. Routing e navigazione

- Libreria e strategia di routing: [...]
- Struttura delle rotte e layout condivisi: [...]
- Rotte protette / guard: [...]
- Gestione stato di navigazione: [...]

---

## 5. Gestione dello stato

- Libreria/pattern (Redux, Zustand, Pinia, Context, ...): [...]
- Stato server vs stato client: [...]
- Persistenza locale (localStorage, ...): [...]

---

## 6. Architettura dei componenti

- Convenzioni di organizzazione (atomic design, feature-based, ...): [...]
- Componenti condivisi / design system: [...]
- Comunicazione tra componenti: [...]

---

## 7. Stile e UI

- Approccio CSS (CSS Modules, Tailwind, styled-components, ...): [...]
- Design system / libreria componenti: [...]
- Theming (temi, variabili, dark mode): [...]

---

## 8. Data fetching e integrazione API

- Client HTTP e libreria: [...]
- Strategia di fetching/caching (React Query, SWR, ...): [...]
- Gestione errori e loading state: [...]
- Mappatura dei DTO del backend (coerenza con `database-schema.md`): [...]

---

## 9. Form e validazione

- Libreria di gestione form e validazione: [...]
- Messaggi di errore e UX: [...]

---

## 10. Autenticazione e sessione lato client

- Storage del token/sessione: [...]
- Gestione refresh e scadenza: [...]
- Rinvio a `security.md`: [...]

---

## 11. Accessibilità (a11y)

- Standard di riferimento (WCAG 2.1 AA, ...): [...]
- Strumenti/regole: [...]

---

## 12. Internazionalizzazione (i18n)

- Libreria e gestione traduzioni: [...]
- Lingue, formati data/numero/valuta: [...]

---

## 13. Performance

- Ottimizzazioni (code splitting, lazy loading, ...): [...]
- Bundle budget / metriche target: [...]

---

## 14. Test

- Strategia e livelli (unit, component, e2e): [...]
- Strumenti: [...]

---

## 15. Build e deploy

- Pipeline di build: [...]
- Output e hosting (statico, CDN, container, ...): [...]

---

## 16. Questioni aperte

- [ ] ...
