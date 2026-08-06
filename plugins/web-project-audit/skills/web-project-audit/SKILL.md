---
name: web-project-audit
description: Audit planned, in-progress, completed, or live web projects and optionally implement audit findings in an isolated comparison copy. Use when the user asks to review, assess, diagnose, validate, quality-check, launch-check, compare against a design or brief, prioritize improvements, or create a remediated comparison version of a website, web app, e-commerce site, dashboard, portal, or frontend project outside the premium-landing creation workflow.
---

# Web Project Audit

Produce a risk-based, evidence-backed audit adapted to the actual product. Default to audit-only: do not edit source, configuration, dependencies, content, external services, or deployments unless the user separately asks for fixes.

## Core rules

- Treat the current working directory as the project boundary. Read applicable `AGENTS.md` files and preserve user changes. `CREAR COMPARATIVA` alone authorizes one explicitly resolved, new sibling candidate path as an additional boundary; it authorizes no other external writes.
- Separate verified facts, observed behavior, inferences, and untested areas. Never convert lack of evidence into a pass.
- Report only findings with a concrete impact and evidence. Avoid generic checklist advice and false numerical scores.
- Prioritize material risk over finding count. Consolidate symptoms that share one root cause.
- Use `P0` for active catastrophic risk or total critical-path failure, `P1` for release-blocking or high-impact defects, `P2` for meaningful non-blocking defects, and `P3` for minor improvements. Include confidence.
- For every finding provide evidence, impact, recommended direction, and a verifiable acceptance condition. Do not prescribe a rewrite when a smaller fix addresses the cause.
- Never submit destructive forms, create real transactions, probe private systems, bypass access controls, or perform penetration testing without explicit authorization.
- Treat legal, regulatory, privacy, and security conclusions as bounded technical observations, not professional certification.

## Operator command

Normal invocation remains audit-only. Reserve this explicit state-changing command:

- **`CREAR COMPARATIVA`**: read [comparison-mode.md](references/comparison-mode.md), preserve the audited baseline, create an isolated worktree or copy, implement every finding that is safe and locally executable there, validate it, and produce a before/after comparison. Never modify, merge into, deploy, or delete the baseline.

The command is case-insensitive when clearly issued as an instruction and may name a specific audit report. Merely discussing or quoting it does not execute it. It authorizes changes only inside the isolated candidate; it does not authorize production actions, external data mutation, purchases, new paid services, copying secrets, or acceptance of legal/business decisions.

## Choose the audit mode

Read [methodology.md](references/methodology.md) and select only relevant dimensions.

- **Planned project:** audit the brief, requirements, architecture, flows, design, content plan, risks, dependencies, and acceptance criteria before implementation.
- **Existing codebase:** inspect code and configuration, then run the project safely and validate rendered behavior when possible.
- **Incomplete project:** reconstruct the intended outcome from the brief, references, assets, current implementation, and operator statements. Separate defects from unfinished required scope, optional opportunities, blocked work, and contradictory requirements; never assume every absent conventional section or feature is missing.
- **Live site:** inspect the deployed experience and public implementation evidence; connect findings to code only when the repository is also available.
- **Design comparison:** compare implementation against authorized Figma files, screenshots, specifications, or reference hierarchy at matching viewports.
- **Release audit:** focus on blockers, critical journeys, production configuration, rollback, monitoring, and known unverified dependencies.

Combine modes when evidence supports it. If access is missing, complete the safe observable portion and name the exact gap.

## Workflow

### 1. Establish scope

Infer the product type, audience, primary jobs, critical journeys, environment, release stage, and available evidence. Ask only when an unknown would materially change the audit or authorization. Record the target commit, URL, design version, and viewport set when available.

### 2. Inspect before execution

Inspect repository status, structure, manifests, lockfiles, scripts, configuration, tests, deployment files, and existing documentation. Treat unfamiliar code and lifecycle scripts as untrusted. Keep credentials out of build/test processes and isolate uncertain execution.

For a planned project, inspect the supplied brief, user evidence, functional requirements, design artifacts, proposed stack, integrations, content, constraints, and operating assumptions.

### 3. Build a relevant audit matrix

Select dimensions from [methodology.md](references/methodology.md) based on likely impact. Do not apply marketing conversion rules to an internal tool, public SEO requirements to a private app, or a fashionable design system to a project that does not need one.

### 4. Gather evidence

For an existing or live project, prefer the real rendered product over code inference:

- run safe existing build and test commands when provenance is acceptable;
- inspect representative desktop and mobile viewports plus product-specific breakpoints;
- exercise critical journeys, navigation, forms, validation, errors, loading and empty states;
- inspect keyboard use, focus, semantics, contrast, reduced motion and assistive behavior;
- check console/runtime errors, failed requests, broken links, asset behavior and responsive overflow;
- measure performance in a representative environment and distinguish lab evidence from field data;
- inspect implementation and operational configuration for root causes.

For a planned project, challenge missing states, unclear ownership, unsupported claims, hidden operational work, costly assumptions, accessibility gaps, failure handling, and untestable acceptance criteria. Convert risks into decisions or validation tasks, not invented certainty.

### 5. Use specialists proportionally

- Use a real browser or `playwright` for rendered evidence and reproducible critical-flow checks.
- Use `impeccable` with `web-design-guidelines` for interface critique and standards review.
- Use `ui-visual-validator` for screenshot-based visual validation; use `ui-ux-pro-max` only as a consultative library.
- Use `frontend-design` to assess coherence of an intended visual direction, not to impose a new aesthetic.
- Use `seo-audit` only for public, indexable experiences where discoverability matters.
- Use `cro` only when conversion is an actual business objective.
- Use `humanizer` in audit-only mode for important customer-facing copy; never rewrite without approval.
- Use `customer-research` when supplied or reliable public evidence can materially test audience, language, objections, or positioning. Label proxies and gaps; do not turn missing research into invented certainty or an automatic blocker.
- Use `copywriting` only to propose finding-backed alternatives during audit, or to implement approved content remediation inside `CREAR COMPARATIVA`. Preserve verified meaning, brand terminology, claims, and legal constraints; never manufacture proof.
- Use `cloudflare:web-perf` when a safely runnable local or public target permits meaningful browser measurements. Distinguish measured lab evidence from inference and do not impose generic numeric budgets without project context.
- Use Realtime Colors as an optional palette-prototyping aid when diagnosing color-role inconsistency. The approved brand/reference hierarchy and contrast measured in the real interface remain authoritative.
- Keep Motion Primitives, Haikei, and image generation out of audit findings as solutions by default. Use them only inside `CREAR COMPARATIVA` when an accepted finding requires purposeful motion or a legitimate missing visual asset, and only under the safeguards in [comparison-mode.md](references/comparison-mode.md).
- Use the applicable Figma design-to-code skill when an authorized Figma design is part of the source of truth.

If a named specialist is unavailable or inapplicable, perform the equivalent checks directly and record the limitation. Specialist output is evidence, not authority; reconcile contradictions against the product context.

### 6. Report and conclude

Read [report-format.md](references/report-format.md). Deliver the report in chat by default. Write a project-local report only when requested; the report is the only allowed project write during an audit-only run.

Recommend one of:

- **Block:** a verified P0/P1 prevents safe progression or release.
- **Conditional:** progression is reasonable after named conditions or because material areas remain unverified.
- **Ready within tested scope:** no P0/P1 remains in the explicitly tested scope; never imply untested areas passed.

Do not fix findings automatically outside `CREAR COMPARATIVA`. If the user later requests changes to the original, treat that as a separate authorization, confirm the selected scope, implement it, and rerun the affected checks plus regression-critical journeys.
