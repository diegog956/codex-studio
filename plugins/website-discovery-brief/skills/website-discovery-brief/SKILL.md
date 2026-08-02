---
name: website-discovery-brief
description: Understand a business and turn research, interviews, assets, constraints, and website goals into a portable, model-neutral brief and comparison packet. Use before asking Premium Landing or any other agent, model, agency, or provider to create a website; also use when the user wants to compare web-generation results fairly from identical business context.
---

# Website Discovery Brief

Build a trustworthy source of business context before anyone designs or codes. Stop at the handoff package: do not generate the website, choose a provider, or bias the brief toward a predetermined visual or technical solution.

## Core behavior

- Treat the operator-selected current directory as the project boundary. Read applicable `AGENTS.md` files and inspect existing context before asking questions.
- Ask only questions whose answers could materially change audience, offer, positioning, content, conversion, trust, constraints, or evaluation, and that the user is better positioned to answer.
- Research public facts independently. If an answer is unavailable, choose research, evidence-backed inference, a low-risk default, omission, or an explicit unknown instead of repeatedly blocking.
- Distinguish user statements, verified public facts, customer evidence, inference, decisions, and unresolved unknowns. Never merge them into one voice.
- Never invent customers, testimonials, metrics, guarantees, certifications, prices, legal claims, market leadership, personas, or customer quotations.
- Keep solution freedom explicit: separate fixed business constraints from open creative and technical decisions.
- Preserve sensitive information locally. Put no secrets, unnecessary personal data, confidential transcripts, or identifying customer information in the portable packet.

## Workflow

### 1. Inspect available evidence

Look for existing briefs, business plans, product-marketing context, websites, analytics summaries, proposals, sales material, brand assets, research, transcripts, reviews, competitor notes, legal constraints, and prior decisions. Record provenance and recency.

### 2. Run adaptive business discovery

Read [discovery-method.md](references/discovery-method.md). Maintain a working model after every answer and pursue the highest-impact uncertainty next. Use `customer-research` when supplied evidence or reliable public voice-of-customer material can materially improve the brief; preserve source, segment, confidence, bias, and gaps.

Do not force a questionnaire or require every category. Stop asking when research and reasonable inference can safely resolve the rest.

### 3. Research and reconcile

Verify public facts and study relevant alternatives, market language, audience evidence, and category conventions when useful. Use current authoritative or primary sources where possible. Do not treat competitor copy as truth or public reviews as representative without bias checks.

Resolve contradictions explicitly. If the user cannot verify an internal claim, retain it as an unverified user statement or exclude it from publishable instructions.

### 4. Confirm the canonical understanding

Present one compact synthesis of the business, offer, audience, customer job, desired outcome, positioning, evidence, conversion path, constraints, references, assumptions, open decisions, and forbidden claims. Ask for corrections once. If judgment is delegated, proceed and label consequential assumptions.

### 5. Produce the portable packet

Read [packet-format.md](references/packet-format.md). Create `.website-discovery/` inside the project root with private notes separated from `.website-discovery/portable/`. The portable directory must be self-contained and understandable without this conversation or this skill.

Generate:

- `portable/brief.md`: canonical business and web brief;
- `portable/handoff-prompt.md`: provider-neutral creation request that points only to portable assets and leaves open decisions open;
- `portable/asset-manifest.md`: available assets, licenses, references, roles, and missing items;
- `portable/manifest.json`: packet version, creation date, language, file list, fixed constraints, unresolved blockers, and SHA-256 hashes;
- `evaluation-rubric.md`: evaluator-only criteria derived from business priorities;
- `comparison-protocol.md`: fair execution and comparison procedure;
- `private-notes.md`: optional local source details and sensitive context excluded from sharing.

Add `.website-discovery/private-notes.md` to the project `.gitignore` when a repository exists. Never place secret values in any artifact.

### 6. Freeze and hand off

Compute hashes only after the operator approves the canonical brief. Any portable-file change creates a new packet version and invalidates comparisons against the previous version.

Report the exact portable directory, version, material assumptions, excluded private context, unresolved blockers, and which files may be shared. Do not silently invoke Premium Landing or another provider; the packet is ready for a separate creation run.

## Model/provider comparison

Read [comparison-protocol.md](references/comparison-protocol.md) when comparison is intended. Give every candidate the exact same frozen portable packet and task mode. Keep provider identity hidden during evaluation when practical.

Use `web-project-audit` on each implemented result with the same scope, journeys, viewports, and evidence rules. Treat popularity, model reputation, or persuasive explanations as irrelevant unless supported by the delivered result.
