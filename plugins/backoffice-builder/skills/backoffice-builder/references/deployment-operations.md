# Deployment and operations

## Environments and secrets

Use local, preview, and production environments with independent data, auth users, Storage, secrets, Workers bindings, and Supabase projects. Reusable operator authentication for GitHub/Cloudflare may live in the approved global credential store. Keep Supabase, email, provider, and client secrets project- and environment-specific. Commit only `.env.example`-style names and explanations.

## Preview

Before `PREVIEW`, require a clean pushed commit, reproducible build, applied preview migrations, passing required tests, synthetic data, private access, and current release metadata. Record artifact digest, commit, runtime/toolchain, lockfile, build command, public build variables, binding manifest without values, migration hashes, deployment ID, URL, and target account/project.

Client approval applies only to that immutable preview evidence. Any artifact, migration, or unapproved binding change invalidates it.

## Production

Before `PUBLICAR`, independently verify authenticated account, target Worker, domain, production Supabase project, approved artifact, allowed configuration delta, migration plan, recovery point, maintenance impact, and alert destinations.

Apply the exact audited migration files, promote the exact application artifact without rebuilding, and run authentication, authorization, primary workflow, integration, health, and observability smoke tests. Record the deployed version and last known-good target.

## Backups and recovery

Define per project:

- recovery point objective: acceptable data loss;
- recovery time objective: acceptable outage;
- included databases, auth configuration, Storage objects, provider configuration, and external source-of-truth data;
- backup frequency, retention, encryption, access, ownership, and cost;
- pre-migration recovery point and verified restore procedure.

Run restoration drills in a non-production environment and record evidence. Provider backup existence alone is not proof of recoverability.

## Observability

Instrument frontend and Worker errors, structured logs, traces, availability, latency, background jobs, external adapters, security events, and approved business health metrics. Redact secrets and personal content; set retention deliberately.

Route infrastructure, security, backup, and deployment alerts to the operator. Route actionable business alerts to the responsible client role. Every alert needs severity, owner, expected action, deduplication, and escalation.

## Rollback

Application rollback restores the recorded compatible artifact and verifies critical paths. Do not automatically reverse schema/data changes. Prefer a forward migration or compatible application release. A data restore requires explicit scope, downtime, recovery-point comparison, authorization, and post-restore reconciliation.
