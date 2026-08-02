# Audit report format

Keep the report decision-oriented and concise enough to act on.

## Header

- project and audit mode;
- date, environment, URL, commit/design version when available;
- scope and explicitly excluded areas;
- tools, viewports, journeys, and evidence used;
- areas not tested and why.

## Executive result

State `Block`, `Conditional`, or `Ready within tested scope`. Summarize the few root risks that drive that result. Do not use an overall numerical score.

## Findings index

List findings in severity order with:

| ID | Severity | Confidence | Finding | Evidence | Status |
|---|---|---|---|---|---|

Use stable IDs such as `UX-01`, `A11Y-02`, `PERF-01`, `SEC-01`, or `OPS-01`.

## Finding detail

For every finding include:

1. **Observation:** what is wrong, without speculation.
2. **Evidence:** exact file/line, URL/state, screenshot, command result, or reproduction steps.
3. **Impact:** affected user, journey, business outcome, or operational risk.
4. **Cause:** verified root cause or clearly labeled inference.
5. **Recommendation:** smallest effective direction; do not implement it during audit-only mode.
6. **Acceptance:** observable condition proving resolution.

Include verified positives only when they establish a useful constraint or prevent unnecessary rework.

## Priorities and dependencies

Group actions into release blockers, next meaningful improvements, and optional refinements. Identify decisions, credentials, specialists, client input, or external services needed. For a planned project, convert risks into pre-build decisions, prototypes, or acceptance tests.

## Residual uncertainty

End with what remains unverified, what evidence would resolve it, and the limits of the conclusion. `Ready within tested scope` must list the tested scope beside it.
