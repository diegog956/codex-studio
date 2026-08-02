# Data, authorization, and safety

## Default architecture

For new projects use three isolated environments: local development, private preview, and production. Use separate Supabase projects/credentials for remote preview and production. Never point a local or preview build at production.

Use browser-accessible Supabase operations only where RLS fully enforces the approved scope. Verify JWTs in the Worker for protected endpoints. Keep service-role credentials server-only and use them only for explicit privileged operations that cannot safely run as the user.

Generate database types from the applied schema and keep request/response validation shared where practical. Run schema changes through versioned Supabase migrations; never edit production schema manually as the normal workflow.

## Authorization

Define permissions as role × resource × action × scope. Use deny by default. Hiding a control is UX, not authorization. Test allowed and denied paths at database and API boundaries for every role.

Default to one organization. Branch, location, team, or ownership scopes do not imply SaaS multi-tenancy. Add tenant keys and cross-tenant isolation only for a real multi-organization requirement.

Use invitation-only email/password authentication, secure reset, remembered sessions, session revocation, rate limiting, and risk-based MFA. Require stronger verification for privileged accounts, sensitive actions, or regulated data when the risk assessment warrants it.

## Operational integrity

- Use optimistic concurrency/version checks for sensitive mutable records; never silently overwrite a stale edit.
- Prefer archive, void, deactivate, or reversible state transitions over hard deletion where business and privacy rules allow.
- For destructive or bulk actions show exact scope and consequences, require contextual confirmation, and record the outcome.
- Keep selective audit events for permissions, sensitive data changes, workflow transitions, imports, exports, privileged reads, and configuration changes. Record actor, time, action, object, result, and meaningful diff without secrets.
- Make external commands and webhooks idempotent. Record provider IDs, attempts, terminal state, and reconciliation status.
- Validate file type, size, content, access, retention, and download rules. Use private Storage and time-limited access by default.

## Privacy

Collect and retain only necessary data. Redact secrets and personal content from logs, traces, alerts, screenshots, fixtures, and portable handoffs. Disable session replay by default. Enable it only with a documented purpose, masking, retention, legal basis, and approval.
