# Brand kit handoff

## Portable package

Create `deliverables/brand-kit/portable/` only after logo approval. It is a module-neutral identity distribution package for Landing, Backoffice, or another authorized consumer. Include:

- `brand-brief.md`: positioning, audience, personality, and relevant business context;
- `brand-rules.md`: non-negotiable identity rules, adaptable guidance, prohibited uses, and channel notes;
- `brand-tokens.json`: verified colors, typography stacks and licenses, plus reusable tokens actually defined;
- `asset-map.json`: recommended logo, symbol, wordmark, and favicon by context/background;
- `licenses.md`: source, owner, commercial permission, restrictions, and evidence location;
- `assets/`: approved SVG, favicon, raster fallback, fonts only when redistribution is permitted, and applicable graphic devices;
- optional `brand-manual.pdf` when it exists and is useful downstream.

Do not include mockups or channel-specific page composition as reusable identity assets.

## Manifest contract

Create UTF-8 `manifest.json` with schema `logo-studio.brand-kit.v1`, a safe lowercase `packet_id`, exact brand name, creation timestamp, approved source logo version, and a non-empty `files` array. Each entry requires a unique safe POSIX `path`, current lowercase SHA-256, and semantic `role`. List every transferred file except the manifest.

The transfer script validates schema, paths, symlinks, hashes, and collisions before copying. It detects the consumer type and installs immutably under:

- Premium Landing: `_inputs/brand-kit/<packet-id>/`;
- Backoffice Builder: `_inputs/handoffs/brand/<packet-id>/`;
- other authorized modules: `_inputs/brand-kit/<packet-id>/`.

It updates `current.json`; older packets remain available for audit. A distribution copy inside each independent repository is intentional and must retain packet provenance.
