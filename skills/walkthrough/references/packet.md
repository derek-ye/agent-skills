# Written packet

Deliver a self-contained explanation in chat unless the user requests another
destination. Keep it proportional. For a system or concept, use the architecture,
example and design choices from the walkthrough and omit diff-specific sections.

For a change, account for every file and hunk, including deletions. Group
mechanical changes together after verification. Flag any inaccessible scope.
Cite the relevant source, symbol or hunk alongside each material claim.

- **Overview.** In a few sentences give the base, target, scope, behavioral
  delta, recommendation, confidence and main unknown.
- **Reading order.** Map the affected components and explain which behavior
  depends on which. Link the places a reader should open first.
- **Per behavior.** Trace one example before and after. Explain the design,
  alternative, contract and invariant. Connect callers and side effects to
  tests and exact lines requiring judgment. Recommend keep, change or discuss
  and explain the smallest consequential decision.
- **Risks across behaviors.** Check relevant failure handling, concurrency,
  performance, compatibility, migration order and rollout. Identify redundant
  wrappers, duplicated logic, stale fallbacks or weakened types only when they
  cause concrete harm or maintenance cost. Classify supported concerns as
  blocker, should change, question or cleanup. Say when none surfaced.
- **Evidence and decisions.** Distinguish tests inspected from safe targeted
  checks actually run. State what remains unverified. End with checkboxes only
  for unresolved choices, risks or cleanup worth a human decision.
