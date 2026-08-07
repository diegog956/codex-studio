# Security report format

## Executive result

State the tested target/version, environment, highest verified risk, release verdict, and most important limitation in plain language.

## Scope and threat model

Summarize authority, protected assets, actors, entry points, trust boundaries, priority abuse cases, exclusions, assumptions, and untested areas.

## Findings

Use stable IDs and order by verified impact:

| ID | Severity | Confidence | Status | Asset / boundary | Evidence | Impact | Remediation direction | Acceptance condition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Severity:

- **Critical:** demonstrated path to catastrophic compromise or material broad data/control loss requiring immediate containment.
- **High:** demonstrated or highly credible path to consequential unauthorized access, data exposure, privileged action, or system compromise.
- **Medium:** meaningful weakness requiring conditions, limited scope, or defense failure without immediate high-impact exploitation.
- **Low:** bounded hardening issue with concrete impact.

Do not assign CVSS unless enough evidence exists to calculate and explain the vector. Keep unverified scanner leads in a separate section, never padded into findings.

For each finding include reproduction preconditions and minimal redacted evidence. Do not include reusable live credentials, personal data, bulk record identifiers, or weaponized payload detail beyond what authorized remediation requires.

## Coverage and evidence

List inspected components, roles, flows, tools/versions/rules, commands or configurations, environments, synthetic data, manual confirmations, and scan freshness. Separate successful checks from checks that could not run.

## False positives and accepted risk

Record rejected leads and why stronger evidence disproved them. Record accepted risk only with owner, rationale, compensating control, expiry/review date, and affected version.

## Verdict and next actions

Return `Block`, `Conditional`, or `Ready within tested scope`. List containment first, then remediation, revalidation, external/provider actions, and remaining uncertainty. Never call the result a certification.
