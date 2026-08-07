# Web security matrix

Select dimensions according to the architecture and threat model.

## Identity and authorization

Check invitation and signup policy, recovery, session rotation/revocation, cookie attributes, token storage, MFA proportionality, role/resource/action/scope enforcement, tenant isolation, privileged server boundaries, enumeration, and negative authorization cases. Test server decisions, not hidden UI.

## Input, output, and execution

Check injection, XSS, CSRF, SSRF, redirects, path traversal, prototype pollution, deserialization, command execution, template rendering, regex denial of service, URL fetching, and unsafe client/server trust. Trace input to consequential sinks in context.

## Data and storage

Check minimization, classification, encryption, RLS/policies, backup exposure, retention/deletion, exports, caches, logs, analytics, object storage, signed URLs, and cross-user access. For Supabase, test `anon`, authenticated roles, service-role boundaries, and every CRUD operation relevant to each table/bucket.

## Files and media

Check extension/MIME/content validation, size and decompression limits, filename/path handling, malware strategy when risk warrants it, private storage, download headers, active content, image/PDF processing, metadata, and cleanup.

## APIs and integrations

Check authentication, authorization, schema validation, mass assignment, idempotency, replay, webhook signatures and timestamps, retries, rate controls, outbound allowlists, timeout limits, email/CRM destinations, and failure logging without sensitive payloads.

## Browser and transport

Check HTTPS/TLS, HSTS when appropriate, CSP based on actual scripts, framing policy, MIME sniffing, referrer policy, permissions policy, CORS, cache-control for sensitive responses, mixed content, service workers, third-party scripts, and source-map exposure. Headers are defense-in-depth, not a substitute for authorization.

## Supply chain and build

Check lockfile integrity, dependency provenance and advisories, install scripts, typosquatting, abandoned packages, pinned CI actions/images, generated artifacts, source maps, SBOM feasibility, secrets in history, build reproducibility, and separation of build credentials.

## Infrastructure and operations

Check environment isolation, least-privilege provider tokens, Cloudflare bindings/routes/caches, Supabase keys, DNS/domain ownership, preview index/exposure, error monitoring, alert ownership, backups/restoration, incident response, rotation, rollback, and recurring access reviews.

## Business logic and resilience

Check state transitions, duplicate/replayed actions, race conditions, approval bypass, price/quantity manipulation, account lifecycle, impersonation/support flows, dangerous bulk actions, and truthful success/failure feedback. Apply availability testing only through non-destructive design review unless separately authorized.
