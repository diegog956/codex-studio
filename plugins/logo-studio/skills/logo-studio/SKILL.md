---
name: logo-studio
description: Discover, research, design, refine, validate, and package distinctive production-ready logo systems, with an optional adaptive comprehensive brand manual after logo approval. Use when Codex is asked to create a logo or visual identity, redesign or modernize an existing logo, vectorize and clean received brand artwork, explore logo directions and references, audit logo originality or usability, prepare final logo variants, or develop brand guidelines and sector-specific applications.
---

# Logo Studio

Own the logo process from business understanding to validated vector delivery. Optimize for strategic fit, distinctiveness, reproducibility, and real-world use—not a decorative image.

## Start safely

1. Resolve the overall project root, then use its dedicated `identidad/` child as the identity-module root when the project also contains a landing, backoffice, or other module. Never initialize Logo Studio directly in the overall project root or another module's root. Preserve the established root of an existing Logo Studio project and never relocate it automatically.
2. Treat that identity folder as the project root and keep every write inside it. If the intended module is genuinely ambiguous, resolve only the root before continuing.
3. Run `python scripts/init_logo_project.py <identity-root>`.
4. If the scaffold is newly created, return control so the operator can drop every available file into `_inputs/inbox/`. Do not require manual sorting.
5. On continuation, inventory the inbox, classify files by purpose, and move them into the appropriate `_inputs/` subfolder. Rename only when the role is known; avoid duplicates and preserve extensions.
6. Search first for `<overall-project-root>/.website-discovery/portable/manifest.json`, then the legacy identity-local path. Verify listed hashes before trusting and reuse valid business facts; ask only for material gaps. If both paths differ, stop for authority rather than merging them.

Read [references/workspace.md](references/workspace.md) before organizing inputs or deliverables.

## Run adaptive discovery

Ask only questions that can change the logo decision. Cover exact brand spelling, offer, audience, positioning, desired perception, personality, cultural context, required applications, existing recognition, constraints, prohibited territory, and relevant markets. Research public facts when useful and distinguish evidence, operator statements, and inference.

If the operator cannot answer, continue using a labeled assumption unless the missing answer could invalidate the identity. Maintain `.logo-studio/brief.md` as a portable artifact regardless of whether the final design succeeds.

Read [references/discovery.md](references/discovery.md) for questioning and stopping rules.

## Keep references as a discussion block

References are not a checkbox. The operator may provide none, one base reference, or selected elements from several. When useful, recommend strong identity examples and explain what each contributes. Separate visual references from factual sources. Track accepted and rejected directions and why.

Do not copy a protected mark or make a confusingly similar derivative. Extract principles—proportion, contrast, typographic attitude, geometry, system behavior—not signature forms.

Read [references/references-and-concepts.md](references/references-and-concepts.md) before proposing directions.

## Propose before polishing

Present exactly three materially different strategic territories unless the operator explicitly requests another count. For each, state:

- the central idea and why it fits;
- mark type and system architecture;
- typographic, geometric, and color posture;
- likely strengths, failure modes, and similarity risks;
- how it behaves in the required applications.

Do not present three cosmetic variants of one idea. Resolve the selected territory in black and white first. Use image generation only for loose ideation or mood; never accept generated lettering or raster artwork as the final master. Construct the approved logo deliberately as clean vector geometry.

Use `Visual Designer` consultatively for typography, color, balance, and hierarchy when available. Logo Studio retains strategic authority.

## Prove the design in context

Before final approval, render the candidate rather than reviewing code alone. Show at minimum:

- positive and reversed versions;
- 16, 24, 32, 48 px and a larger display size;
- favicon/avatar and website header;
- the two most important real applications from discovery;
- monochrome reproduction.

Open a local review page or generated contact sheet when useful. Do not publish or deploy without explicit authorization. Iterate from observed failures, not taste alone.

## Screen originality and rights

Perform a dated preliminary similarity search across the web, relevant competitors, and official trademark databases when jurisdiction and stakes justify it. Record queries, sources, likely classes if known, and unresolved risks. Verify font and third-party asset licenses.

State clearly that this is a design screen, not legal clearance or a guarantee of registrability. Read [references/originality-and-rights.md](references/originality-and-rights.md).

## Produce and validate

Create only variants justified by actual use. Prefer a compact system: master, necessary lockups, symbol or wordmark where separable, positive/reversed/monochrome, raster exports, favicon assets, and concise usage guidance.

Read [references/production-and-qa.md](references/production-and-qa.md). Run:

`python scripts/validate_logo_package.py <project-root> --release`

Do not declare completion until SVGs parse, rendered outputs have been visually inspected, minimum-size behavior passes, manifests and hashes match, licenses are recorded, and the validator exits successfully. Report remaining legal or production risks without hiding them.

## Offer the adaptive brand manual

Only after the logo is approved and its package validates, ask whether the operator wants a comprehensive brand manual. Do not start it automatically or let it delay logo delivery.

If accepted, inspect the business model, customer journey, channels, physical touchpoints, operational reality, and expected growth. Recommend a scoped identity system with:

- a common strategic and visual core;
- every sector-specific module that materially applies;
- optional future modules clearly separated from current needs;
- dependencies that require suppliers, measurements, legal text, or specialist review.

Treat “comprehensive” as complete for this brand, not as a fixed list. A coffee business may need packaging, labels, menus, retail space, uniforms, delivery materials, and social templates; a consultancy may instead need proposals, presentations, reports, signatures, and LinkedIn. Do not omit a relevant application merely because it is not universal.

Present the recommended scope and rationale for approval before producing it. If information is missing, proceed with explicit assumptions unless manufacturing, regulation, or irreversible production makes guessing unsafe.

Read [references/brand-manual.md](references/brand-manual.md) only when the operator accepts the manual or invokes `CREAR MANUAL INTEGRAL` directly.

## Hand off the approved brand

After the logo package is approved, treat `PREPARAR LANDING` or `PREPARAR BACKOFFICE` as an explicit request to create a sanitized, portable brand kit for the corresponding sibling module. The brand manual is optional; do not require it. If the downstream module already exists under the same overall project root and the operator clearly requests continuation there, resolve it without asking for the project name again.

Read [references/brand-kit-handoff.md](references/brand-kit-handoff.md). Build and verify `deliverables/brand-kit/portable/`, then ask for or resolve the operator-approved consumer module folder. Run:

`python scripts/transfer_brand_kit.py <logo-project-root> <consumer-module-root>`

Return the destination packet ID and manifest hash. Never transfer private notes, credentials, working files, rejected concepts, or unlicensed assets. Do not build or publish the consumer beyond importing the kit unless the operator invokes its skill or clearly requests continuation.
