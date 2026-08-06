# Isolated comparison mode

Use this mode only after `CREAR COMPARATIVA` and against a completed audit with stable finding IDs. The goal is a reviewable candidate, not an automatic replacement.

## Preconditions

Resolve the audited baseline: repository root, commit or snapshot, audit report, runtime configuration, available tests, critical journeys, viewports, and current URL when live. Reject ambiguity about which audit or version to remediate.

Prefer a clean Git commit. Never discard, stash, reset, commit, or relocate user changes merely to create the candidate. If the audited state depends on uncommitted changes, stop and offer a separately authorized snapshot commit or a safe filesystem-copy fallback.

Capture baseline evidence before editing: build/test status, representative screenshots, critical-flow results, console/runtime errors, and relevant performance measurements. If the baseline cannot run, record the limitation and compare only verifiable dimensions.

## Isolation

For a clean Git repository, create a new branch such as `audit-comparison/<timestamp>` in a sibling Git worktree such as `<project>-audit-comparison-<timestamp>`. Resolve absolute source and destination paths first, verify the destination does not exist, and keep the original worktree untouched.

If Git worktrees are unavailable, create a new explicitly named sibling copy without overwriting anything. Exclude VCS internals, dependency/build caches, logs, temporary output, local databases, credential stores, and secret files. Do not follow symlinks or junctions outside the source root. Reinstall dependencies from the lockfile inside the candidate.

For a planned project with no executable code, duplicate only the audited brief/specification/design-plan artifacts and revise that candidate. Do not silently turn a planning comparison into a full implementation.

Never copy credentials. Use placeholders, test/sink integrations, or separately authorized read-only/local access to existing secrets. Disable production analytics, email, payments, CRM writes, destructive APIs, migrations, webhooks, and real user notifications in the candidate.

## Implement findings

Create a remediation ledger keyed by the audit's stable finding IDs. For each finding classify:

- **implemented:** safe, local, evidence-backed and testable;
- **superseded:** resolved by another root-cause fix, with evidence;
- **blocked:** requires missing facts, credentials, external access, cost, legal/business approval, destructive migration, or an unsupported environment;
- **rejected after verification:** the finding was disproved by stronger evidence; explain why.

Implement all `implemented` findings, including consequential refactors when justified, while preserving product intent and established architecture unless the audit demonstrates that architecture is the root problem. Do not invent claims, customer facts, brand decisions, policies, or production configuration. Resolve overlapping findings once at the root rather than stacking contradictory patches.

Use specialist creation tools only to remediate a recorded finding, never to redesign opportunistically:

- use `copywriting` for approved, evidence-backed copy corrections, then rerun CRO, factual, terminology, and Humanizer checks;
- use Motion Primitives only when purposeful motion is part of the accepted direction and the existing stack supports it without disproportionate runtime cost; otherwise prefer a lighter native implementation and always test reduced motion;
- use Haikei only for direction-appropriate vector geometry, exporting a sanitized and optimized local SVG with recorded source and current license rather than adding a hosted dependency or generic decoration;
- use Realtime Colors to compare candidate role assignments, then validate the chosen palette across actual interaction states and WCAG contrast without overriding approved brand tokens;
- use image generation only when a finding establishes a genuine asset gap, the result cannot be mistaken for factual evidence, and its intended use and replacement of supplied material are authorized. Preserve rights and provenance records.

Install or update dependencies only inside the candidate, inspect packages and lifecycle scripts first, preserve the lockfile, and document supply-chain or bundle impact. Do not enable paid services or download assets without verified usage rights.

## Validate the candidate

Run the same baseline checks against the candidate under equivalent conditions, then rerun the relevant audit dimensions and regression-critical journeys. Capture matching screenshots and measurements. Check for new functional, visual, responsive, accessibility, performance, security, content, and operational regressions.

Do not claim a finding resolved until its original acceptance condition passes. Do not hide regressions because the aggregate result looks better.

## Comparison output

Report:

- immutable baseline commit/snapshot and candidate branch/path/commit;
- how to open both versions locally and the matching viewports used;
- side-by-side or paired screenshots for material visual changes;
- each finding's before/after evidence and ledger status;
- test, critical-flow, accessibility, performance, and bundle deltas where relevant;
- changed files and architectural/dependency changes;
- new regressions, residual uncertainty, and blocked items;
- recommendation: keep baseline, adopt candidate selectively, or candidate is ready for a separately authorized merge review.

Never merge, overwrite the original, publish a remote preview, deploy, or delete either copy as part of `CREAR COMPARATIVA`. Those actions require separate explicit instructions. Preserve the candidate until the operator decides what to adopt.
