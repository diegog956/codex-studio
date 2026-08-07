# Isolated remediation mode

Use only after `CREAR CORRECCION` and against a completed audit with stable finding IDs.

## Baseline and isolation

Resolve the repository root, commit/snapshot, audit report, environment, tests, and target version. Prefer a clean Git commit. Never stash, reset, discard, or commit user changes merely to create a candidate.

Create a new sibling worktree and branch such as `security-remediation/<timestamp>`. If worktrees are unavailable, create an explicit safe copy excluding VCS internals, caches, builds, logs, local databases, credential stores, and secret files. Never copy provider credentials; use placeholders or separately authorized test-only secrets.

## Remediation ledger

For every stable finding classify:

- `implemented`: validated, locally remediable, and testable;
- `superseded`: resolved by a root-cause fix, with evidence;
- `blocked`: needs business/legal authority, production/provider access, secret rotation, migration, purchase, or missing facts;
- `rejected after verification`: stronger evidence disproved it;
- `accepted risk`: only when the authorized owner explicitly accepts the documented consequence and review date.

Implement the smallest root-cause fix consistent with the architecture. Do not rotate credentials, migrate production data, change external services, weaken functionality, or add paid dependencies without separate approval. If a secret was exposed, removing it from code does not complete remediation; record rotation and history cleanup as external controlled actions.

## Revalidation

Rerun the original acceptance condition, relevant deterministic scanners, negative authorization tests, regression-critical journeys, and build/tests. Check the patch for new trust-boundary, error-handling, privacy, availability, and dependency risks. Do not claim resolution until the original exploit path or risk condition fails safely.

Report baseline and candidate commits/paths, ledger status, before/after evidence, commands and versions, regressions, blocked actions, residual risk, and a recommendation. Never merge, publish, deploy, or delete either copy within this command.
