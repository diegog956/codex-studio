# Active validation

Active testing can affect availability, data, logs, accounts, providers, and third parties. Use this reference only after the operator explicitly invokes `VALIDAR ACTIVAMENTE`.

## Required authorization envelope

Record before sending traffic:

- target URLs/IPs/APIs and the matching version;
- ownership or client authorization and the operator approving the run;
- preview/test/production classification;
- allowed paths, roles, accounts, APIs, repositories, and test data;
- excluded hosts, integrations, actions, records, and vulnerability classes;
- rate/concurrency/time window, source IP when relevant, alert contacts, and stop conditions;
- whether source, prompts, requests, responses, credentials, or findings may leave the machine;
- cleanup and evidence-retention requirements.

If any boundary is ambiguous, do not infer it from DNS, repository links, credentials, or prior access. Stop the active portion.

## Safe defaults

- Prefer a production-equivalent preview with synthetic users/data and disabled real email, payments, CRM, analytics, destructive webhooks, and notifications.
- Use least-privilege test credentials per role. Never place credentials in command arguments, prompts, reports, shell history, or committed instruction files.
- Start with the lowest request rate and narrowest path. Monitor availability and stop on elevated errors, latency, data mutation, provider alarms, scope escape, or unexpected third-party traffic.
- Validate only enough to prove the condition. Do not enumerate unrelated records, persist access, extract datasets, pivot infrastructure, or weaponize a finding.

## Strix policy

Strix is an optional deep validation engine, not the default auditor. Prefer its local Docker sandbox when local source and data must remain controlled. Inspect the installed version, image provenance, provider/model data policy, skills, configuration, and command help before use. Never use `curl | shell`; install only from a reviewed, pinned release through an approved method.

Create a sanitized rules-of-engagement file containing targets, exclusions, safe accounts, forbidden actions, rate/time limits, evidence policy, and stop conditions. Do not embed secrets. Run only against the authorized envelope and preserve the run ID, version, target fingerprint, instructions hash, and redacted evidence.

Disable or exclude credential attacks, denial of service, persistence, destructive post-exploitation, data exfiltration, third-party reconnaissance, cloud-resource claims, and real transaction/notification flows. A Strix PoC is reportable only after manual confirmation that it stayed inside scope and demonstrates the claimed impact.

## Completion

Stop the run, verify service health, clean synthetic artifacts, revoke temporary credentials, retain evidence according to the agreed policy, and compare findings with deterministic/source evidence. Report tool failures and scope gaps; do not transform incomplete execution into a pass.
