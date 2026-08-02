# Build and QA

## Implementation defaults

For a new project use React, TypeScript, Vite, React Router, a Hono Worker serving the API and static application, and Supabase. Select current stable compatible versions at project start and lock them. Prefer npm unless the existing repository establishes another manager.

Use accessible headless primitives and project-owned tokens/components. TanStack Query/Table and a typed form/validation stack are suitable defaults when their complexity is justified; avoid global client state when server or URL state suffices.

Isolate external services behind narrow adapters. Add queues, cron, full-text search, caching, feature flags, or automation platforms only for an approved operational need. Keep browser bundles free of server secrets.

## Required test surfaces

- Unit tests for domain rules, formatting, validation, state transitions, and adapters.
- Component tests for forms, tables, permission states, loading, errors, and keyboard behavior.
- SQL/RLS tests proving allowed and denied access for every role/scope.
- Integration tests for Worker endpoints, Supabase behavior, webhooks, idempotency, retries, files, and migrations.
- Playwright end-to-end tests for every approved workflow and role, including negative and recovery paths.
- Accessibility checks plus manual keyboard, focus, labeling, status-message, error, contrast, zoom, and target-size inspection against WCAG 2.2 AA.
- Current desktop/mobile screenshots, visual regression where stable, console/network error inspection, and the designated visual auditors.
- Performance budgets based on actual usage, with special attention to initial shell, large tables, filters, search, and long tasks.
- Security checks for auth, authorization, input validation, rate limits, CSRF/XSS exposure, headers, dependency risk, file handling, secret leakage, and privileged endpoints.

Coverage must include all behavior in the approved scope. A numeric coverage percentage cannot excuse an untested role, permission, transition, failure, or integration.

## Data and preview safety

Use deterministic synthetic fixtures by default. Anonymized production-derived data requires explicit authorization, a documented transformation, re-identification review, and retention cleanup. Never place production secrets or records in screenshots or test artifacts.

Test migrations against a production-like snapshot or synthetic equivalent before preview and again before production. Test rollback compatibility at the application layer and a forward-recovery path for schema/data failures.

## Audit chain

Use `frontend-design` for initial visual direction and `ui-ux-pro-max` as advice. Run `impeccable` and `web-design-guidelines` on implementation. Run `ui-visual-validator` on current screenshots after the design proof and final changes. Critical or high findings block progression.

## Documentation

Keep `docs/operator/` understandable without code: access, roles, common tasks, costs, alerts, backups, recovery contacts, limitations, and transfer. Keep `docs/technical/` current with architecture, data model, RLS/permissions matrix, APIs/contracts, integrations, migrations, testing, observability, deployment, backups, restore drill, and incident runbooks.
