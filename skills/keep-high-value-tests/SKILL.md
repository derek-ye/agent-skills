---
name: keep-high-value-tests
description: Prune redundant tests and choose focused coverage when reviewing a diff, simplifying a test suite, or deciding which tests to add. Keep distinct behavior and regression coverage; do not expand into unrelated test cleanup.
---

# Keep high-value tests

Keep the smallest suite that protects distinct observable behaviors and meaningful
failures. Use 80/20 as a critique, not a test-count or coverage quota. A useful
regression check need not protect a catastrophic failure to earn its place.

## Decide what earns a test

- Inspect the changed behavior and relevant existing tests before adding or
  removing coverage. Ask what plausible defect each test would catch that the
  remaining suite would miss.
- Keep representative inputs for equivalent outcomes. Add cases when boundaries,
  precedence, input handling, or failure paths differ; identical expected output
  alone does not prove two paths are equivalent.
- Test behavior where it is owned. Caller tests should protect the caller's
  decisions and integration, not repeat a dependency's built-in behavior.
  Shared tests do not automatically protect how a caller uses that dependency.
- Prefer observable results and concrete expected values over internal call
  sequences or assertions that just restate a constant. Keep names clear about
  actors and expected outcomes.
- Preserve meaningful regression checks, authorization boundaries, data
  integrity, and distinct loading/error behavior. Do not trade these away to
  meet a reduction target.

## Choose the testing layer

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

For bug fixes, prefer one regression that reproduces the observed failure and
fails before the fix. Test an additional layer only when it protects a different
failure mode. Exploratory mock UI testing complements these checks; it is not a
substitute for retained automated coverage of important behavior. Add specialized
performance or resilience checks when the change creates a concrete related risk,
not as a routine checklist for every PR.

## Remove duplication at the right layer

- Trim repeated permutations, unchanged pass-through mappings, and duplicate
  assertions across unit and rendering suites when they protect no distinct
  contract, integration, configuration, or failure mode.
- Distinguish helper coverage from full-flow coverage. A helper test cannot prove
  the UI works when a caller can fail before reaching it. Report that limitation
  rather than treating the helper test as end-to-end protection.
- For example, a source label independent of sync status usually needs a healthy
  and a non-syncing example, not every status permutation. Retain separate source
  paths and fallback behavior when they exercise different logic.

## Scope and verification

- Default to tests introduced or changed by the current task. Leave unrelated
  existing tests alone unless broader cleanup is requested.
- Do not add tests for pre-existing components outside the PR's scope. Explain
  missing coverage and seek authorization before expanding the work.
- Remove unused fixtures, imports, and setup along with redundant tests. Name
  the remaining coverage that justifies each meaningful cut.
- Run the affected suite and relevant checks. Report cases before/after, cases
  added by the PR versus its base when relevant, and material coverage gaps.
  Count parameterized cases separately; multiple assertions are not multiple tests.
- Follow existing authorization for commits, pushes, and PR updates.

## References

- [Storybook UI testing](https://storybook.js.org/docs/writing-tests/index)
- [Testing Library guiding principles](https://testing-library.com/docs/guiding-principles/)
- [Playwright best practices](https://playwright.dev/docs/best-practices)
