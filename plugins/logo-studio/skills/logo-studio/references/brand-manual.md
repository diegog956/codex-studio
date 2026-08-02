# Adaptive comprehensive brand manual

## Scope before production

Map every meaningful brand touchpoint across discovery, purchase, delivery, use, support, and retention. Classify each candidate module:

- **Required now:** necessary for consistency, launch, sales, or production.
- **Recommended:** high-value but not launch-critical.
- **Future:** plausible later; document principles without manufacturing unused assets.
- **Not applicable:** explicitly excluded with the reason.

Present this map to the operator. The approved map—not a generic checklist—defines completeness.

## Common core

Include what is relevant from:

- brand purpose, positioning, audiences, personality, principles, and promise;
- logo architecture, clear space, minimum sizes, backgrounds, misuse, and co-branding;
- color system with accessible digital values and production values where verified;
- licensed typography, hierarchy, language coverage, and fallbacks;
- composition, grids, spacing, shape language, graphic devices, patterns, and data visualization;
- photography, art direction, illustration, iconography, motion, and sound behavior;
- verbal identity: voice principles, tone by context, vocabulary, examples, and prohibited patterns;
- accessibility, file governance, naming, ownership, and versioning.

Do not invent print conversions or legal specifications. Obtain them from the relevant supplier, regulation, or specialist and label placeholders clearly.

## Adaptive application modules

Derive modules from the actual business. Examples include:

- **Food, coffee, retail:** packaging architecture, label hierarchy, variants/SKUs, traceability fields, menus, price cards, bags, cups, uniforms, storefront, delivery, marketplace thumbnails, and social commerce.
- **Professional services:** proposals, reports, invoices, presentations, case studies, email signatures, LinkedIn, webinars, and document templates.
- **Digital product:** UI brand layer, app icon, launch assets, product illustration, motion principles, notifications, app stores, and support surfaces.
- **Hospitality/events:** signage, wayfinding, menus, reservations, uniforms, environmental graphics, tickets, and sponsor lockups.

These are prompts, not limits. Add or remove modules according to the touchpoint map.

For packaging, signage, uniforms, or other manufactured objects, distinguish visual specification from production-ready artwork. Require dielines, dimensions, substrates, printing method, regulatory copy, tolerances, and supplier confirmation before declaring production files ready.

## Deliverables

Create `deliverables/brand-system/` only after scope approval. Deliver:

- `manual/brand-manual.md` as the editable canonical source;
- `manual/brand-manual.pdf`, rendered and visually inspected;
- `applications/` with approved specifications and representative proofs;
- `templates/` only for assets the operator will actually reuse;
- `tokens/brand-tokens.json` when digital reuse justifies it;
- `manifest.json` listing paths, roles, versions, hashes, licenses, and production status.

Use the PDF skill when available to create and verify the PDF. Keep source files editable in practical formats; do not promise proprietary formats that cannot be generated reliably.

## Quality gate

Verify that every rule has an example, every application traces to the core system, color and typography values agree across files, links and fonts resolve, PDF pages render without clipping, and uncertain production/legal items are visibly marked. Separate mockups from production-ready artwork. Record excluded and future modules so “comprehensive” remains auditable.
