# Deterministic tooling

## Operating rules

- Inspect existing scripts, versions, configuration, and lockfiles before execution.
- Prefer installed, version-pinned tools. Never pipe a remote installer into a shell or silently download an offensive toolkit.
- Run scanners from a clean, explicit repository root. Exclude dependency/build caches and generated evidence when appropriate without hiding source files.
- Disable telemetry when supported, keep credentials out of subprocess environments, and do not upload source or findings without explicit approval.
- Record tool name, version, configuration/ruleset, target commit, timestamp, exit status, coverage limits, and redaction behavior.
- A scanner hit is a lead. Confirm reachability, attacker control, defense, and impact in source or a safe reproduction before reporting it as verified.

## Tool layers

Use only applicable layers:

1. **Repository inspection:** Git history exposure, ignored files, environment templates, manifests, lockfiles, CI, deployment, migrations, and policy definitions.
2. **Secrets:** Gitleaks or equivalent with redaction. Never echo secret values. Distinguish live, revoked, example, generated, and false-positive material without testing credentials against providers.
3. **SAST:** Semgrep with the smallest relevant official/project rules and metrics disabled when supported. Pair it with the `code-security` rule guidance for manual contextual review.
4. **Dependencies:** ecosystem-native audit plus OSV-Scanner or equivalent. Do not run automatic fix commands; validate reachability and upgrade compatibility.
5. **Filesystem/IaC/container:** Trivy or equivalent for vulnerabilities, secrets, misconfiguration, Docker, CI, and infrastructure files. Review noisy or duplicate results at the root cause.
6. **Tests:** existing unit/integration/SQL/RLS tests plus targeted negative tests written only in an authorized correction candidate.
7. **Browser/transport:** passive inspection of TLS, headers, cookies, caches, CORS, CSP, console/network errors, and public artifacts.

Before using any tool, run its current local `--help` and verify official syntax. Tool interfaces and vulnerability databases change. If a required database update needs network access, record the source and time; never claim an offline stale scan is current.

OWASP ZAP, Nuclei, Strix, fuzzers, crawlers, and payload-driven API tools send active traffic. They belong only under `VALIDAR ACTIVAMENTE`, even when described as baseline or passive scanners.
