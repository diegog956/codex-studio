# Portable handoffs

## Inputs

Search the overall project root for these sources before asking the operator:

1. `.website-discovery/portable/manifest.json` for approved business context;
2. `identidad/deliverables/brand-kit/portable/manifest.json` for identity;
3. `landing/deliverables/design-kit/portable/manifest.json` for approved visual direction;
4. explicit requirements, data-model, and legacy artifacts under the backoffice `_inputs/` tree.

Install verified packets immutably under `_inputs/handoffs/<kind>/<packet-id>/` and maintain `current.json` with packet ID, source, and manifest hash. Reject unsafe paths, symlinks, missing files, duplicate entries, hash mismatches, or unsupported structure. Never modify a sibling source.

If no portable packet exists but approved sibling deliverables are clear, inventory them as candidates and ask only when authority/version is ambiguous. Do not silently treat a draft or rejected artifact as approved.

## Backoffice output

Create `deliverables/integration-kit/portable/` after contracts are approved. Use schema `backoffice-builder.integration-kit.v1` and include only applicable sanitized artifacts:

- public route and login-entry map;
- API/OpenAPI or event contracts intended for consumers;
- public environment-variable names without values;
- brand/design packet references and permitted assets needed downstream;
- role-independent terminology and status dictionary safe to share;
- integration instructions, version compatibility, license notes, and known limitations.

The manifest needs `schema`, `packet_id`, `created_at`, `source_release`, and a non-empty `files` array. Each file entry needs a unique safe POSIX `path`, lowercase SHA-256, and semantic `role`. List every file except the manifest.

Never export database credentials, private endpoints, service-role keys, personal data, internal permission details that create avoidable exposure, private notes, rejected designs, production logs, or unlicensed assets.
