# Audit or trim a test suite

## Establish a baseline

Use the requested scope. For a branch, compare against the merge base and include
relevant local changes. Expand to a subsystem or the entire suite only when asked.
For a review, return recommendations and leave files untouched.

Run the scoped tests with the project’s existing tools. Record baseline failures
separately and investigate what they reveal. A failing test may expose a product
bug. Keep it until you understand the failure.

For measured reductions, record test lines and executed cases. Count parameterized
rows separately. Save per-file line and branch coverage for the relevant production
files when available. With no coverage tooling, list the paths checked and mark
coverage unmeasured. Avoid inventing percentages or installing tooling just for an audit.

## Compare by behavior

Group cases by the decision or contract they exercise. Inspect the actual inputs,
assertions, implementation, and overlapping coverage, including callers when a
shared helper is involved. Check history for unclear regression cases. For a large
audit, work through one behavior group at a time and track each proposed change.

| Decision | Evidence |
| --- | --- |
| Keep | Name the failure only this case detects. |
| Strengthen | Show why the assertion passes for the wrong reason and how to reach the intended path. |
| Consolidate | Identify the surviving test and move any unique assertion or input there first. |
| Remove | Identify the equivalent proof or explain why no meaningful behavior is exercised. |

A request to trim tests does not authorize production changes. Remove orphaned
fixtures and test helpers within scope. Flag unused production seams separately.

## Verify preservation

Repeat the baseline commands with the same scope and configuration. Inspect each
newly uncovered line or branch. A line can still execute after its only assertion
disappears. Compare the deleted assertions against the survivors as well.

When a replacement is uncertain, exercise it against a known failing case or an
isolated copy with the suspected defect. Restore or strengthen any check that lost
distinct coverage. If the next cut sacrifices a real contract, stop even when a
requested reduction target remains unmet.

Report before and after counts, measured coverage changes where available,
commands run, remaining failures, and any unverified behavior. Distinguish PR
changes relative to the base from changes made during this cleanup.
