# Production and QA

## Vector master

- Use a finite `viewBox`; remove accidental clipping and excess canvas.
- Avoid scripts, `foreignObject`, external references, and embedded raster images.
- Deliver distribution SVGs without live text. Preserve an editable source separately only when justified and licensed.
- Minimize unnecessary points, compound paths, masks, filters, hairlines, and fragile overlaps.
- Set explicit fills/strokes and test transparency.

## Required proofs

- Render every SVG and inspect it; parsing alone is insufficient.
- Test positive, reversed, and one-color output.
- Test 16/24/32/48 px plus display size at 1× and high-density screens.
- Check optical centering, counters, joins, negative space, edge clearance, and legibility.
- Test grayscale and the production methods that matter: browser, office print, embroidery, vinyl, signage, or packaging as applicable.

## Package contract

Use `deliverables/logo/master/` for canonical SVGs, `variants/` for justified lockups, `exports/` for PNG/ICO, and `previews/` for non-master mockups. Include `brand-guide.md` with clear space, minimum size, colors, typography, variants, misuse, and license notes.

`manifest.json` must contain a `files` array. Each item needs `path`, `sha256`, and `role`; paths are relative to `deliverables/logo/`. Do not include previews as production masters. Generate new hashes after every final edit.

