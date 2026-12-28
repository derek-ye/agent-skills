---
name: test-guidance
description: Write, review, and prune automated tests. Use when choosing coverage for a change, checking whether assertions catch real regressions, or auditing a suite for duplication. Running existing tests alone needs no audit.
---

# Test guidance

**What plausible defect would this test catch that the remaining suite would miss?**
Use the answer to choose the test, its assertions, and where it belongs.

Stay within the requested change. For a PR, focus on tests it adds or changes and
read surrounding coverage as needed. In review mode, suggest changes without editing.
For an explicit suite audit, trim request, or measured reduction, use the
[audit procedure](references/suite-audit.md).

## Write a test

1. Identify the observable result, invariant, or external contract and the failure
   that would break it. Inspect the implementation and nearby tests first.
2. Exercise the public path that owns the decision. Prefer an existing fixture or
   table row over another setup. Avoid adding production exports or flags solely
   to reach private logic.
3. Assert an independently known result. For a bug fix, reproduce the failure on
   the old behavior when practical, then confirm the fix passes for the intended
   reason. Say when the pre-fix failure could not be verified.

## Review an assertion

Trace the input to the assertion. Would the check still pass if the relevant
decision were removed? Would an internal rename break it while behavior stayed
the same? Use those questions to find weak checks.

- **Empty results.** If an unmatched search must return an empty list,
  `expect(search("absent")).toEqual([])` catches a regression to `undefined`.
  Check for a matching case elsewhere that catches an always-empty implementation.
- **Missing side effects.** An unapproved payment must never be charged. Ensure
  the input reaches the approval check and assert the rejection and absence of
  a charge. A malformed fixture rejected earlier can make this test pass by accident.
- **Independent expectations.** A formatter used on both sides can hide a defect.
  Use a known example or an independent invariant. A mock that supplies the very
  result under test proves little about the real path.
- **Contracts.** Keep payloads, ordering, public defaults, relationships across
  tables, and type checks when callers rely on them. Question source greps,
  copied constants, private call sequences, and fixture self-comparisons unless
  they independently enforce a real contract.

## Choose the layer

Choose the cheapest reliable layer that can detect the actual failure. Reuse the
repository's established tools; this guidance does not require installing a new
framework or covering every change at every layer.

| What could break? | Preferred coverage |
| --- | --- |
| UI variants: layout, color, typography, truncation, responsive or theme states | Existing Storybook stories with visual regression checks. Select representative states, including relevant empty/loading/error states; do not enumerate every prop combination. |
| Component interactions: validation feedback, selection, menus, keyboard and focus behavior | Storybook interaction tests if that runner is established, otherwise the existing component-testing setup. Assert what users observe after an action; avoid duplicating the same scenario in both. |
| Business rules: calculations, permissions, precedence, parsing, transformations and fallbacks | Focused unit tests with concrete inputs and expected outcomes, including meaningful boundaries and failure cases. Prioritize risk and distinct logic, not a blanket rule that only critical code deserves tests. |
| Wiring and contracts: caller/dependency behavior, API payloads, persistence, error propagation | Focused integration or contract tests that exercise the actual boundary. Avoid mocking away the behavior being tested; unit tests and static types cannot prove runtime external contracts. |
| Critical user journeys spanning routes or services | A small set of end-to-end tests for completion and consequential failures. Keep detailed permutations in cheaper tests; mocked browser runs do not prove real backend or vendor integration. |
| Accessibility | Automated accessibility checks where supported, plus targeted keyboard/focus interactions for changed controls. Visual snapshots alone cannot establish accessibility; manual assistive-technology checks may still be needed. |
| Static constraints already enforced by types or lint | Run the existing checks instead of adding runtime tests that merely repeat them. Keep runtime checks for untrusted or external data. |

Stories count as regression protection only when the relevant visual/interaction
checks actually run and failures are reviewed. If that infrastructure is missing,
report the gap and use the existing appropriate test setup; do not remove working
coverage on the promise of future Storybook checks.

## Keep, strengthen, consolidate, or remove

- Keep distinct boundaries, permission checks, data integrity, error paths, and
  loading states. Equal outputs can come from different decisions. A helper test
  cannot catch a caller that skips the helper or sends the wrong input.
- Strengthen a weak assertion when it is the only check of a real behavior.
  Consolidate equivalent permutations and setup. Remove a test only when you can
  name the remaining protection or explain why there is no contract to protect.
- Treat 80/20 as a prompt to look for waste. Stop when further cuts would lose
  distinct protection. A passing suite alone cannot justify a deletion.
- Run the affected checks after edits. Report meaningful changes, what still
  catches each regression, and any gaps. If a parent workflow owns verification,
  pass along the checks already run and those still needed.
