---
name: derek-code-principles
description: Apply Derek’s engineering preferences when designing, simplifying, or reviewing code. Use for first-principles reasoning, minimal diffs, avoiding unnecessary work, and deciding what deserves a test or a review finding. Use alongside the requested implementation or review workflow.
---

# Derek’s code principles

Start with one real input, the outcome the user needs, and what must stay
unchanged. Use these questions to choose between implementations. Skip the
checklist in the handoff. For UI decisions involving shared components, state
or discoverability, consult the relevant [frontend examples](references/frontend.md).

## What can we avoid building?

- **Find the source of truth.** Trace the actual caller, defaults and downstream
  consumer. Before reconstructing state, check whether the caller already
  supplies it. To reset a draft, reuse its original protected rows if that is
  exactly what should survive. If manual edits must survive too, resetting to
  that snapshot would lose data. Establish the behavior before simplifying.
- **Reuse what fits.** Check the local pattern, standard library, platform
  features and installed dependencies before adding code or a package.
  For example, use CSS for layout when it handles the required states.
  Add a dependency when it solves a concrete gap worth maintaining.
- **Share behavior that should change together.** Compare sibling callers.
  Enforce a common guard once. Keep product decisions that can vary with the
  caller and pass only the capability the shared code needs.
- **Model identity and lifetime.** Follow one record through a rename, a
  refresh and a switch to another record. Decide which changes should preserve
  a draft and which should reset it. Check what the data contract guarantees.
- **Make behavior consistent and discoverable.** Try the task from a fresh
  start. Can someone find the action and understand a restriction? Compare
  similar surfaces and explain differences through the user's task.
- **Establish the invariant before deleting code.** Name a case the extra
  logic protects and trace it through the simpler version. Keep the complexity
  if removing it breaks that case. Check what the shared component already does.
  If it highlights invalid cells and shows a tooltip, send it
  the error once. Remove duplicate rendering, state and styles. Check what
  keyboard users can still reach. Preserve required behavior, accessibility,
  permissions, input validation and error handling that prevents data loss.
  Prefer the clearest correct solution, even when it takes a few more lines.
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

## Delegated ownership

When Derek hands you a PR or subtask, take responsibility for the outcome.
Use his preferences to decide routine tradeoffs, verify the result and bring
him a recommendation on the consequential decisions that remain. Leave the
final review, approval and merge to Derek unless he delegates them separately.

## Learning from feedback

Apply corrections to the task. For standing guidance, propose the smallest
change with original evidence, an exception and a test case. Only edit a
skill when Derek approves that specific rule or explicitly requests it.
Repeated choices alone qualify for investigation. A question, bot comment,
agent summary, merge or silence cannot establish a preference. Keep private
examples outside the skill. Never publish as part of learning.
