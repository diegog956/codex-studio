# Risk-based audit methodology

Select dimensions according to the product, lifecycle stage, audience, exposure, and critical journeys. Depth should follow risk.

## Product and strategy

Check whether the intended users, jobs, outcomes, scope, success measures, constraints, and exclusions are coherent. For planned work, identify assumptions that need research or prototyping before expensive implementation.

For an incomplete project, reconstruct the smallest coherent intended release and classify every apparent gap as `required unfinished scope`, `optional opportunity`, `blocked dependency`, `contradictory requirement`, or `not actually needed`. Base completion findings on evidence from the brief, references, implemented journeys, or explicit business goals rather than conventional page anatomy.

## Information architecture and UX

Check navigation, hierarchy, task flow, terminology, feedback, discoverability, cognitive load, onboarding, empty/loading/error/success states, recovery, and mobile interaction. Evaluate real critical journeys rather than isolated screens.

## Visual system and fidelity

Check hierarchy, typography, color, spacing, grid, component consistency, imagery, motion, interaction states, density, and brand fit. When a design source exists, compare at matching viewports and separate implementation defects from necessary responsive adaptations.

## Responsive and device behavior

Check relevant widths, orientation, zoom, touch targets, safe areas, wrapping, overflow, sticky/fixed elements, media cropping, virtual keyboards, and reduced-capability devices. Prioritize audience devices over arbitrary coverage.

## Accessibility

Check semantics, names, labels, heading structure, keyboard operation, focus order/visibility, dialogs, errors, announcements, contrast, zoom/reflow, reduced motion, media alternatives, and screen-reader-critical journeys. Automated tools are supporting evidence, never the whole audit.

## Functionality and resilience

Check primary and destructive flows, validation, permissions, session behavior, idempotency, retries, timeouts, offline/network failure where relevant, loading/empty/error states, data integrity, third-party failure, and truthful success feedback.

## Performance

Check loading path, responsiveness, layout stability, media and font cost, JavaScript, rendering work, caching, third-party scripts, animation smoothness, and representative Core Web Vitals when applicable. Distinguish lab measurements, field data, and inference.

## Code and maintainability

Check architecture fit, unnecessary complexity, duplication, boundaries, state ownership, component APIs, dependency risk, typing, error handling, tests, configuration drift, dead code, documentation, and whether implementation matches the project's established conventions.

## Security and privacy

Check exposed secrets, client/server trust boundaries, authentication and authorization, input validation, output encoding, dependency and supply-chain risk, headers, CORS/CSRF, upload handling, rate limiting, sensitive logging, personal-data minimization, retention, trackers, consent, and environment isolation. Limit active testing to explicit authorization.

## SEO and discoverability

Apply only to public indexable surfaces. Check crawl/index controls, canonicalization, metadata, content relevance, internal links, structured data, sitemaps, redirects, rendering, performance, and accidental preview indexation.

## Content and conversion

Apply when persuasion or conversion matters. Check factual support, audience relevance, offer clarity, CTA hierarchy, objections, trust, friction, voice consistency, accessibility of language, and alignment between promise and destination. Never invent proof.

## Deployment and operations

Check environment separation, secrets, build reproducibility, migrations, domain/TLS/redirects, preview safety, approval linkage, rollback, observability, alerts, backups, ownership, recurring costs, renewals, third-party dependencies, and incident recovery.

## Evidence quality

Prefer, in order: reproduced behavior; rendered inspection; test or measurement output; code/config evidence; authoritative specification; clearly labeled inference. Record environment and reproduction conditions for findings whose validity depends on them.
