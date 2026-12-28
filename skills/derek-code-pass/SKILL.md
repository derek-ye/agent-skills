---
name: derek-code-pass
description: Refine changed code before review using Derek's preferences for simple structure, direct comments, and focused tests.
---

Use [Derek’s code principles](../derek-code-principles/SKILL.md) as the rubric.
In review-only mode, report findings without editing. When changes are
requested, make worthwhile improvements within the agreed scope.
No changes is a valid outcome. Don't manufacture cleanup to demonstrate
that the skill ran.

## Structure

- Trace callers, return values, and side effects before editing.
- Reuse existing code; remove duplicate schemas, empty subclasses, and
  thin wrappers when they add no meaningful contract.
- Keep distinctions that represent different behavior.

## Comments

- State what the operation does. Explain why when it helps.
- Remove narration and redundant caveats.
- Prefer clear wording over compressed wording.
- Make ownership explicit where it matters.

## Tests

For added or changed tests, apply [test-guidance](../test-guidance/SKILL.md)
within this pass. Identify the distinct failures protected by the remaining tests.
In review-only mode, recommend changes without editing.

## Behavior

- Treat the pre-cleanup candidate as the behavior baseline: preserve its intended
  behavior, including intentional feature changes relative to the branch base.
  Report discovered product defects separately from cleanup; fix them only within
  the authorized task scope.
- Preserve authorization, audit handling, and data integrity.
- Surface unresolved behavior changes rather than silently making
  product decisions.
- Stay within the task's scope.

## Verification and delivery

- When invoked by a parent workflow, return the cleanup delta, any checks already
  run, and remaining verification needs. The parent owns final verification and
  PR-description preparation; do not duplicate those stages here.
- When standalone, run checks appropriate to the edits. If PR preparation is
  part of the request, use [pr-description-style](../pr-description-style/SKILL.md)
  after verification. Follow existing authorization before publishing updates.
- Don't commit or push unless authorized.
- Briefly report changes and verification, or say no worthwhile
  changes were found.
- Flag material unresolved decisions.
