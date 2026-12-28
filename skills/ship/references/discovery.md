# Discover the contract and plan slices

Read the request, ticket, design, prior decisions, scoped instructions, code and
tests. Verify the actual target and current remote baseline when authorized.
Inspect local changes too. Distinguish sourced facts, decisions, inferences and
unknowns. Keep notes proportional to the work.

Trace a real input from its entry point through service and storage to the
visible result. Read the backend implementation for what it accepts, rejects,
ignores and persists. Identify missing endpoints, client-only protections and
UX checks duplicating server enforcement. Find the nearest working feature,
shared components, flags, wrappers, mocks and stories. Check foundations for
known defects, duplication, missing states and coverage gaps before reuse.

For interactive work map exposed actions against reachable states. Include menu,
keyboard, paste, upload, drag, close and retry where relevant. Check loading,
disabled, empty, partial failure and recovery. Verify wording, editability,
affected data and reversibility against the service. Use a small grid if helpful.

Capture the consumer, observable before and after, inputs, outputs, owners,
side effects, invariants, failure cases, non-goals and acceptance checks. Use
[before-after](../../before-after/SKILL.md) for complex transitions.

- For bugs reproduce first, locate the cause and replay the same case after the
  fix. Add a failing-before regression when it provides meaningful new coverage.
- For refactors specify what stays identical and compare matched baseline and
  candidate results, including failures and side effects.
- For features settle interfaces and data shapes first. Compare alternatives or
  prototype only where uncertainty warrants it. Explain the reachable failure
  that justifies extra complexity.

Plan the smallest observable vertical slices. For each PR identify purpose,
actual base, dependencies, shared files, first consumers, expected size and
independent acceptance and integration checks. Split shared work when useful
and independently testable and landable. Compare moving reviewed code with a
smaller follow-up. Give shared contracts one owner. If delegating, isolate
independent work, specify boundaries, permissions, evidence and dependencies,
then inspect every returned diff and verify integration yourself.

For repeated changes prove one instance before automating. Edit generator inputs,
regenerate with the owning command and inspect derived output. Report unavailable
tooling. Apply the same checks to generated and handwritten changes.
