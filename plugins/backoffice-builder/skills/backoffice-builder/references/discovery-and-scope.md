# Discovery and scope

Maintain a working operational model rather than a rigid questionnaire. Ask a question only when its answer changes scope, data, permissions, UX, integration, risk, or acceptance.

Cover:

- actors, responsibilities, frequency, devices, and technical comfort;
- tasks, inputs, outputs, volumes, deadlines, dependencies, and success;
- resources, ownership, states, transitions, approvals, cancellation, and exceptions;
- role × resource × action × scope permissions and separation of duties;
- simultaneous editing, bulk operations, imports, exports, files, search, notifications, and reporting;
- external systems, source of truth, webhook behavior, failure recovery, and reconciliation;
- personal or regulated data, jurisdiction, retention, deletion, audit, backup objectives, and recovery time;
- current pain, prohibited behavior, launch criteria, future ideas, and explicit exclusions.

## Scope contract

Classify capabilities as:

- `current`: understood well enough to build and test completely now;
- `next`: valuable but missing a resolvable dependency or decision;
- `future`: plausible direction without enough evidence to shape current architecture;
- `excluded`: explicitly out of scope.

Do not defer a capability merely because it is difficult. Defer when implementing it would encode an unsupported business rule or destabilize the model. Avoid speculative abstractions for future items; preserve extension points only where current evidence justifies them.

Treat a substantial customer-facing portal or application as a separate sibling module with its own repository and release cycle, sharing only versioned contracts and approved brand assets. Keep a small external flow inside Backoffice only when it is operationally inseparable and does not create a second product surface.

## Data proposal audit

Accept SQL, diagrams, spreadsheets, prose, exports, or an existing database. Trace every proposed table and field back to an operation, rule, integration, report, compliance duty, or verified future need. Report:

- `critical`: integrity, security, authorization, recoverability, or core-operation defect;
- `recommended`: material correctness, usability, performance, or maintainability improvement;
- `optional`: beneficial but not needed for the approved version;
- `excess`: unsupported complexity, duplication, premature abstraction, or retained data without purpose.

Check identifiers, ownership, normalization, constraints, nullability, enumerations, money/time/timezone semantics, history, soft deletion, versioning, indexes, RLS feasibility, file metadata, integration IDs, idempotency keys, retention, and migration compatibility. Show the corrected model or explicit diff and obtain one approval before implementation.
