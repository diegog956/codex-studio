# Design and UX

## Stable operational grammar

Keep accessibility, predictability, error handling, permissions feedback, navigation, forms, tables, search, filters, empty/loading/error states, and destructive-action safety consistently strong. Adapt visual language, density, composition, typography, and motion to each project.

Design around tasks, not decorative analytics. A role home should prioritize pending work, exceptions, alerts, and next actions. Every metric needs definition, source, period, and freshness. Prefer a counter, list, or table when a chart adds no decision value.

## Reference discussion

Before research, resolve the visual authority:

1. Prefer a verified approved brand packet.
2. Otherwise use a verified approved landing design packet or authored Figma source when the operator confirms its authority.
3. Otherwise treat a template, product reference, or composed reference contract explicitly confirmed by the operator as sufficient visual authority.
4. If no authoritative source exists, pause the visual stage once and ask the operator to choose: provide or identify existing identity, finish identity through Logo Studio first, or authorize a provisional backoffice-only system.

Continue scope and data work while identity is unresolved, but do not select visual candidates or build the proof. A provisional system may define typography, color, density, layout, and a text wordmark; label it provisional, avoid fabricating a logo or brand manual, and keep tokens/assets replaceable.

Never require adjectives, mood words, or descriptive keywords after visual evidence has been approved. Derive a concise, editable visual brief from the reference itself, the business context, and the product's operational needs. State the inferred qualities and proceed unless the operator corrects them; missing vocabulary is not a blocker and must never block the task/goal.

Unless an approved authored design is authoritative or the operator skips research, use [visual-source-catalog.md](visual-source-catalog.md) to present three ranked buildable directions and at most one wildcard. Support each direction with real product-pattern evidence rather than presenting inaccessible products as templates. For each record:

- whether it is product evidence, art-direction inspiration, an authored design, or an implementable kit;
- framework fit, price, license, and acquisition requirement;
- shell/navigation, information density, forms, tables, filters, workflows, permissions, errors, mobile behavior, and accessibility;
- useful qualities, mismatches, implementation risks, and what role it could play.

Show the evidence, not only names or marketplace covers. Every proposed direction must include clear images or recordings of at least the application shell, one representative data-dense screen, and one relevant workflow/form/state sequence, plus mobile evidence when mobile work is material. Use exact deep links and state what would be borrowed. Discard candidates supported only by a marketing page, login screen, blurred thumbnail, generic dashboard cover, or inaccessible gated product.

Do not create fake accounts, bypass access controls, or ask the operator to register merely to judge a candidate. Use public demos, authorized Figma files, gallery captures, archived product screens, and flow libraries. A commercial kit may remain a candidate before purchase only when its public preview demonstrates enough; never buy it without approval.

Rank by operational fit, content/data fit, visual quality, distinctiveness, accessibility, responsiveness, performance, and feasibility. Price does not affect ranking unless the operator establishes a budget. Never purchase or accept a license without approval.

Allow one base plus named influences such as `NAV`, `TABLES`, `FORMS`, `DASHBOARD`, or `MOTION`. Normalize all influences into one system. Track rejections and search adjustments.

Avoid generic AI-admin convergence: default shadcn styling, interchangeable bento metrics, oversized decorative charts, excessive pills, random gradients/glows, needless glass panels, and uniform card grids. Do not ban a pattern when it serves the task; require evidence and coherent execution.

## Design proof

Build the real application shell, the highest-priority role home, and one critical workflow with synthetic data and production component primitives. Include loading, empty, validation, error, success, denied, stale-edit, and destructive states relevant to that flow.

Render at representative desktop and mobile sizes. Full mobile parity is required only for tasks discovery identifies as mobile work; every route must remain safe, readable, and non-destructive on a phone.

Run `ui-visual-validator` before showing the proof. Block clipped/overlapping content, unreadable density, broken responsive behavior, misleading affordances, missing states, inaccessible controls, generic-template treatment, and material divergence from the approved reference contract. Start the local server on `127.0.0.1`, verify the exact app in a real browser, return the URL, and iterate on the same preview until approval.
