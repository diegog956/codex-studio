# Workspace contract

## Root isolation

Use one overall root named after the project, with isolated sibling modules such as `<project-root>/identidad/`, `<project-root>/landing/`, and `<project-root>/backoffice/`. Logo Studio owns only `identidad/`; the overall project root organizes the complete project but is not Logo Studio's write boundary. Do not move an established project automatically; apply this convention to new modules and record legacy layouts.

Use this stable layout:

```text
_inputs/
  inbox/             # operator drops everything here
  current-brand/     # existing logos and identity files
  references/        # visual references, mood, screenshots, links
  business/          # factual documents, copy, discovery material
.logo-studio/
  brief.md
  project-state.md
  originality-screen.md
deliverables/logo/
  master/
  variants/
  exports/
  previews/
  brand-guide.md
  manifest.json
deliverables/brand-system/  # create only if the manual is accepted
  manual/
  applications/
  templates/
  tokens/
  manifest.json
  deliverables/brand-kit/portable/  # create only for an approved downstream handoff
  manifest.json
  brand-brief.md
  brand-rules.md
  brand-tokens.json
  asset-map.json
  licenses.md
  assets/
```

## Intake rules

- Inventory before moving anything.
- Classify by content, not filename. Inspect visual files when needed.
- Move rather than duplicate unless conversion requires a derivative.
- Rename only after intended use is known. Use lowercase ASCII kebab-case: `brand-wordmark-dark.svg`, `brand-symbol-32.png`.
- Keep a received original only when it is the sole editable source, contains provenance, or is needed for rollback. Otherwise avoid redundant copies.
- Never overwrite a collision; append a meaningful role or numeric suffix.
- Record origin, license, and transformations in project state.

## State separation

Keep `brief.md` portable and free of secrets. Keep operating notes, rejected paths, private URLs, and unresolved issues in `project-state.md`. Do not put credentials in the project.

The brand kit is an intentional versioned handoff copy, not an intake duplicate. Include only approved assets needed by downstream projects.
