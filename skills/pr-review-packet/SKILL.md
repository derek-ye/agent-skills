---
name: pr-review-packet
description: Produce an evidence-backed, one-pass review packet for a pull request, branch, commit range, or local diff by decomposing it into atomic behavioral changes. Use when the user wants to understand or review a PR or diff, especially a large, AI-generated, self-authored, or unfamiliar change. Surface architecture decisions, correctness risks, missing tests, and redundant code without editing by default.
---

# PR Review Packet

Turn a code diff into a dependency-ordered guide that lets a human understand and review it once.

## Boundaries

- Start read-only. Do not edit code, post comments, approve, or submit a review unless the user explicitly asks.
- Use the user-specified base and target. Otherwise prefer PR metadata, then repository conventions; state any inference.
- Read repository instructions first. Inspect the diff before opening surrounding code.
- Treat the PR description as intent. Treat code, tests, and runtime behavior as evidence.
- Inspect only the callers, contracts, tests, history, or neighboring code needed to verify the change.
- Review changed code and directly affected behavior, not unrelated pre-existing problems.
- Label important statements as verified, inferred, or unknown when the distinction is not obvious.

## Method

1. Establish the base, target, diff size, commit shape, and affected runtime flows or public contracts.
2. Account for every changed file and hunk. Mark generated, vendored, lock, or purely mechanical changes instead of narrating them.
3. Cluster the diff into atomic behavioral change units, not files. A unit may span implementation, tests, configuration, migrations, and deleted code.
4. Order units by dependency and by the sequence a human should read them.
5. For each unit, trace enough of the relevant path to explain entry points, state or data flow, side effects, callers, and observable behavior before and after.
6. Review each unit for correctness, architecture, contract changes, failure handling, concurrency, compatibility, tests, and consistency with local patterns.
7. Look specifically for likely AI residue: duplicated logic, needless wrappers or abstractions, speculative fallbacks, redundant validation, stale compatibility paths, verbose comments, weak types, dead code, and scope not required by the stated intent.
8. Report a concern only when there is a concrete consequence or maintenance cost. Do not invent findings to make the review look complete.
9. Run only targeted, safe checks when they materially improve confidence. State exactly what ran and what did not.

## Output

Keep the packet proportional to the diff. Cite `path:line`, a diff hunk, or a symbol for every material claim.

### Overview

Use at most five sentences. Name the base and target, summarize the behavioral change, give a concise verdict, and state confidence plus the main unknown.

### Behavior delta

Summarize what was added, changed, and removed. Separate behavior from mechanical file changes.

### Reading order

List the change units in dependency order with one short reason for each position.

### Change units

For each unit include:

- **Intent and behavior:** the problem, then before → after.
- **Architecture:** the important design choice and the files, symbols, callers, and dependencies involved.
- **Contracts and invariants:** what changed and what must remain true.
- **Evidence:** tests, checks, or code paths that support the behavior.
- **Review hotspots:** exact lines or decisions that deserve human judgment.
- **Findings:** `blocker`, `should change`, `question`, or `cleanup`, each with evidence and a concrete consequence. Say `none` when appropriate.
- **AI cleanup:** exact redundancy candidates and why they can be simplified or removed. Say `none` when appropriate.
- **Decision:** `keep`, `change`, or `discuss`, followed by the smallest decision the human must make.

### Cross-cutting review

Cover interactions between units, shared error handling, data consistency, performance, migrations, backward compatibility, and tests only when relevant.

### Human decisions required

End with a short checkbox list containing only unresolved architectural choices, real risks, and cleanup decisions. Do not repeat settled facts.

## Follow-up

If the user asks for cleanup or fixes, map each edit to an accepted finding, make the smallest coherent diff, run proportional verification, and summarize only the follow-up changes. If the user asks for a skeptical second pass, challenge unsupported claims and look for missed risks without rewriting the whole packet.
