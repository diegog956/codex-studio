# Workspace

Use one overall root named after the project with independent sibling modules:

```text
<project-root>/
  identidad/
  landing/
  backoffice/
```

Backoffice Builder owns only `backoffice/`. Never write to sibling modules while importing their output. Each module is an independent repository and deployment unit.

## Backoffice skeleton

```text
backoffice/
  _inputs/
    inbox/
    requirements/
    data-model/
    references/
    legacy/
    handoffs/{business,brand,design}/
  .backoffice-builder/
    brief.md
    scope-contract.md
    data-audit.md
    project-state.md
    assets.md
    release-state.md
  src/
  worker/
  shared/
  supabase/{migrations,tests,seed}/
  tests/{unit,integration,e2e,visual}/
  docs/{operator,technical}/
  deliverables/integration-kit/portable/
```

The initializer creates directories and starter records without overwriting existing files. Keep private resumable state ignored; keep sanitized briefs, contracts, architecture, and release manifests versioned. Never store secrets, real preview data, unnecessary personal data, or another project's information.

Treat `_inputs/handoffs/` as immutable provenance. Consume or copy assets into runtime directories when the build requires it; never reference `../identidad` or `../landing` at runtime. Record packet ID, source module, manifest hash, installed path, and deviations.

Initialize Git only at the backoffice root. If a parent repository would make it nested, stop and resolve ownership rather than silently creating ambiguous version control.

Clean only disposable artifacts created by this workflow. Preserve unknown files and user changes.
