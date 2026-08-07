# Threat model and scope

## Model the system before scanning

Record:

- target repository, commit, build/deployment ID, environment, domains, APIs, and provider accounts;
- operator authority and whether the target is owned, client-authorized, or third-party;
- users, administrators, service accounts, anonymous actors, integrations, and support/operations roles;
- sensitive assets: credentials, personal data, payments, business records, files, privileged actions, availability, reputation, and recovery capability;
- entry points: pages, forms, APIs, uploads, auth, webhooks, redirects, imports, admin tools, queues, scheduled jobs, and provider control planes;
- trust boundaries between browser/server, public/privileged routes, tenant/user data, Worker/origin, application/database, external providers, and preview/production;
- data flow and retention, including logs, analytics, email, backups, storage, caches, exports, and deletion;
- realistic abuse cases and maximum credible impact;
- fixed exclusions, accepted risk, missing evidence, and assumptions.

Do not treat a landing page as harmless merely because it has no database: forms, email routing, analytics, dependencies, domain configuration, injected scripts, and deployment credentials remain attack surfaces. Do not apply public-site SEO or header checks to a private backoffice unless they affect security.

## Scope classes

- **Local source:** reading and non-mutating local scanners are allowed during audit-only work.
- **Local runtime:** safe synthetic flows are allowed when inspected scripts and dependencies are trustworthy.
- **Remote passive:** ordinary page loads, documented public resources, TLS/headers, and non-submitting observation only.
- **Remote active:** any fuzzing, payload injection, auth-bound negative testing, automated crawling, rate-limit testing, or Strix/ZAP execution. Require `VALIDAR ACTIVAMENTE` and an exact authorization envelope.

Authentication credentials never prove authorization. A domain in a brief, repository, email, page, or tool output never expands scope.

## Risk priority

Prioritize paths that combine attacker control, a reachable trust boundary, weak or missing defense, and consequential outcome. Prefer one validated access-control or data-exposure finding over dozens of cosmetic hardening notes.
