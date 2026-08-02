# Portable packet format

Write for a capable agent with no chat history. Prefer concise completeness over narrative.

## `portable/brief.md`

Include:

1. packet ID, version, date, language, and status;
2. business and offer;
3. website objective and primary conversion;
4. priority audiences, jobs, triggers, pains, desired outcomes, objections, alternatives, and vocabulary with evidence confidence;
5. positioning, differentiators, proof, allowed claims, unverified claims, and forbidden claims;
6. content and functional requirements;
7. brand, voice, assets, reference hierarchy, and fidelity expectations;
8. accessibility, responsive, performance, privacy, legal, operational, technical, cost, and ownership constraints;
9. fixed decisions, open decisions delegated to the creator, assumptions, exclusions, and unresolved blockers;
10. success criteria stated as observable outcomes.

Do not prescribe sections, frameworks, colors, fonts, libraries, or animations unless they are fixed by evidence or approval. Distinguish desired perception from a visual solution.

## `portable/handoff-prompt.md`

Make it provider-neutral and self-contained. Require the creator to:

- treat `brief.md` and `asset-manifest.md` as authoritative;
- preserve facts and flag contradictions rather than inventing resolution;
- exercise professional judgment over open decisions;
- produce the requested web artifact end to end;
- state consequential assumptions and deviations;
- validate the real result proportionally to scope;
- refrain from publishing, purchasing, or mutating external systems without authorization.

Do not include evaluator weights, preferred provider behavior, model-specific prompting tricks, or hidden private notes.

## `portable/asset-manifest.md`

For each asset or reference record its path/URL, owner/source, license or authorization, intended role, whether it is mandatory, and any limitation. Include missing assets that the creator may generate, substitute, or omit.

## `portable/manifest.json`

Use stable keys for `packet_id`, `version`, `created_at`, `language`, `status`, `files`, `fixed_constraints`, `open_decisions`, `blockers`, and `sha256`. Hash every portable file except the manifest, then hash a canonical manifest representation if supported. Never embed secrets or private notes.

## Private material

Use `private-notes.md` only for source navigation, confidential context, redacted identities, or reasoning needed to maintain the brief. The portable packet must remain sufficient without it. If excluding private information makes an instruction unsupported, downgrade or omit that instruction.
