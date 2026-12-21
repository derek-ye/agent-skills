---
name: derek-code-principles
description: Apply Derek’s engineering preferences when designing, simplifying, or reviewing code. Use for first-principles reasoning, minimal diffs, avoiding unnecessary work, and deciding what deserves a test or a review finding. Use alongside the requested implementation or review workflow.
---

# Derek’s code principles

Start with one real input, the outcome the user needs, and what must stay
unchanged. Use these questions to choose between implementations. Skip the
checklist in the handoff.

## What can we avoid building?

- **Find the source of truth.** Trace the actual caller, defaults and downstream
  consumer. Before reconstructing state, check whether the caller already
  supplies it. To reset a draft, reuse its original protected rows if that is
  exactly what should survive. If manual edits must survive too, resetting to
  that snapshot would lose data. Establish the behavior before simplifying.
- **Look for a smaller change by deletion.** Check what the shared component
  already does. If it highlights invalid cells and shows a tooltip, send it
  the error once. Remove duplicate rendering, state and styles. Check what
  keyboard users can still reach.
- **Be lazy about work.** Keep optional features cheap for callers that never
  use them. Avoid building a row index on every edit when there are no errors
  to map. Prefer the obvious expression when an optimization has no meaningful
  effect. Preserve identity when a real consumer depends on it.
- **Make each addition earn its place.** Name the concrete case that needs a
  helper, fallback or option. A comment earns its place when it explains a
  constraint a future edit might violate. Delete narration the name or types
  already convey. Keep a test when you can name a plausible failure it alone
  catches. Prefer exercising a second upload over asserting a helper’s shape.

## What would convince a reviewer?

- Trace a disputed value from its producer to what the user sees. For example,
  counting journal lines can give a different answer from counting transactions.
  Explain the difference with a small example before proposing a label change.
- State what the evidence proves. A fixture can show a warning. It cannot
  prove when production triggers it. Avoid recreating business rules in a mock
  unless input-dependent behavior matters to the task. For UI work, capture
  the interaction that changed when visual evidence is needed.
- Minimize the work someone has to review. An independently useful change is a
  good split. A split that leaves unused code or forces a reviewer to reread
  unchanged files has a cost. Once reviewed, prefer a focused follow-up. Explain
  the tradeoff before moving reviewed code across PRs. Check each affected base
  and distinguish standalone checks from results on the combined stack.

## Learning from feedback

Treat explicit choices as evidence. Keep open questions, reviewer
suggestions and one-off exceptions separate from standing preferences.
When asked to improve these principles, record the decision and when it applies. Replace overlapping advice
and keep project history in the project.
