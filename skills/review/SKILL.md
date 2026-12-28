---
name: review
description: Review an existing diff, patch or PR with scoped preparation, verification and evidence-based findings. Read-only by default. Use fix mode for “review and fix” or explicitly requested corrections.
---

# Review an existing change

**Default to read-only.** Inspect and propose changes. Preserve the checkout,
index and remote state. Use non-mutating checks or an isolated copy for checks
that write files. Keep evidence in chat unless a separate artifact is authorized.
A question about a suggestion calls for an explanation.

**Fix mode** applies to “review and fix”, [review-and-fix](../review-and-fix/SKILL.md)
and delegated repair work within ship or babysit-pr. Automatically implement
substantiated in-scope findings using the smallest sound changes, then verify
them. Honor narrower instructions, including selected fixes, read-only monitoring
and local-only work. Preserve unrelated edits. This review grants no authority
to commit, push, post, resolve threads, merge or deploy. The caller retains
responsibility for separately authorized delivery actions.

Apply [Derek’s code principles](../derek-code-principles/SKILL.md) to the actual diff.
Challenge relevant assumptions with a concrete counterexample. Before recommending
a deletion, trace the same input with and without the guard. For a shared change,
try a caller with different requirements. Cite the contract or observed behavior
that settles the question, and flag any remaining uncertainty.
Tell reviewers which parts have already received human review.

The parent owns the verdict. Match depth to scope, uncertainty and consequences.
For trivial work inspect the diff and run a proportionate direct check.
For larger changes or material risk, use focused independent review when
authorized. Choose specialists for actual risks such as migrations, permissions
or concurrency. Give reviewers
the relevant contract, complete diff, surrounding code and raw evidence. They
inspect independently and never edit the target checkout. Disclose missing
independence. If explicitly required and unavailable, report BLOCKED.

## Review boundary

Read the request/PR, root and scoped repository instructions, project review rules
when present, and affected code. Establish intent independently of the diff; ask
only if material intent is unresolved. Include additions, deletions, renames,
config, tests, generated output, binaries, and relevant untracked files. Do not
filter file types or execute an untrusted patch just to inspect it.

For complex behavior or a nontrivial diff, use [before-after](../before-after/SKILL.md) to
map all material changes, edge cases, and possible unintended effects. Include
the map and raw evidence in the common reviewer packet; reviewers independently
check it against the code. Reuse an existing current map rather than repeating
the investigation. A narrow event question can use its event mode.

Record the actual target, merge base, candidate HEAD and worktree fingerprint.
From this skill’s directory run
`python3 scripts/review_scope.py --repo <absolute-checkout> --base <target>`
or use equivalent git inspection. Review committed changes even with an
empty unstaged diff. Inspect binary artifacts appropriately or record the gap.
For an empty scope report no changes.

## Prepare and verify

Use [derek-code-pass](../derek-code-pass/SKILL.md) for worthwhile scoped
simplifications and [test-guidance](../test-guidance/SKILL.md) for changed tests.
In read-only mode report recommendations only. Reuse current assessments and
evidence. Skip unnecessary cleanup. Review the full change even if cleanup
changes nothing.

Discover checks from project instructions, configuration and CI. Use the project
recipe, including [verify-atoms](../verify-atoms/SKILL.md) for Atoms. Exercise
the real entry point with matched inputs for comparisons. For UI work inspect the
actual component, risky state and recovery, refreshing visual evidence after edits.
Record commands, exits, observed results, side effects, failures and gaps against
the candidate. Mocks, lint and build alone cannot prove live behavior.

## Review lenses

Use the relevant [briefs](references/reviewers.md) as needed. These lenses can
be combined or tailored. Cover the full candidate on initial review.

1. **Correctness and impact:** before/after, failure paths, authorization, data
   integrity, concurrency, downstream contracts, and safety assumptions.
2. **Structure and taste:** find material complexity and maintainability
   regressions. Leave formatter nits to tooling. Report keep/cut/consolidate
   decisions for changed tests and remaining proof. For UI work use
   [design preferences](../derek-design-preferences/SKILL.md).

Return substantiated findings or explicitly none. Each finding needs an ID,
location (base location for deleted code), severity, trigger, consequence,
evidence, and a confirming check. Label unverified hypotheses. A demonstrated serious issue blocks regardless of consensus.

## Adjudicate and converge

Check findings against source/evidence and deduplicate by root cause. Keep a short
ledger: `ID | finding | blocking? | accepted/dismissed/unresolved | evidence/reason`.
Accepted findings stay open until fixed and verified. Dismissals need a concrete
reason. Do not silently drop disagreement or automatically fix suggestions.

Block on demonstrated correctness/security/data-integrity defects, broken explicit
requirements or conventions, and material structural regressions with a concrete
simpler alternative. Subjective preferences and speculative refactors are
nonblocking unless established as a bar by the user or repository. Resolve disputes
with the cheapest decisive check; otherwise keep the material uncertainty visible.

In read-only mode stop after reporting findings and proposed checks.
In fix mode use one writer at a time. Inspect delegated changes. Re-scope
after edits, rerun affected checks and verify each accepted fix
against the final state and reassess its delta, affected contracts and open
findings. Broaden review when evidence warrants it, such as a shared contract
change. Continue while concrete, authorized work can improve the result.
Stop when verified, genuinely blocked or a decision is needed. If a fix
cannot be verified, report the outstanding check and why it is blocked.
Keep that finding open regardless of the code verdict. Do not recycle
dismissed findings without new evidence. Surface worthwhile unrelated debt
with impact and a recommendation. Ask Derek before filing tickets.

## Outcomes

The outcome assesses the reviewed code, separately from merge or release readiness.
Missing acceptance evidence does not by itself block PASS. Unrun deterministic
checks, manual/browser QA, Chromatic, deployment confirmation, stale required-commit
checks, and merge conflicts are follow-ups unless the user explicitly makes them
conditions of this review. Still run useful feasible checks and report actual
results. A failing check that demonstrates a candidate defect blocks; unavailable
checks or infrastructure failures do not establish a defect. A published-head PASS
does not cover a future rebase or conflict resolution; review that delta separately.

A skipped review has no verdict. Report one outcome for the final candidate.
Prioritize confirmed blockers, then unresolved review requirements, then PASS.
- **PASS:** substantive review completed, no unresolved blocking findings, and final
  edits reviewed. List unperformed checks, acceptance follow-ups, and nonblocking
  notes separately; do not claim unverified behavior works.
- **NEEDS_FIX:** a confirmed blocking defect remains and is not fixed in scope.
- **BLOCKED:** the candidate cannot be inspected, a concrete suspected blocking
  defect cannot be adjudicated with available evidence, or an explicit user-required
  review condition cannot be met. Name the specific obstacle. Do not use this for
  routine acceptance or merge-readiness follow-ups.

For a stack, identify the base and head of the PR under review. Check what
has actually landed and what first becomes reachable in a later PR. If a
check fails, inspect its output. Separate a blocker on this PR from a risk
before rollout and an optional simplification. Explain the smallest remedy
and its cost to existing review. Moving identical code can still lose
approval or detach comments. Treat any accepted check failure as specific
to that decision and report the actual result.

Default to a short chat handoff: **outcome → behavior changed → evidence →
unresolved decisions/next action**. Identify the reviewed candidate and disclose
review independence. Keep the full findings/disposition ledger,
test-value assessment (PR-added versus existing tests), and raw logs in a linked
local review artifact when authorized and useful. A small review can keep
all of its evidence inline without creating a separate document.

Keep material findings and verification gaps visible in chat: briefly explain
current behavior and impact, then the proposed change or check and expected
outcome. Distinguish proposals from applied and verified changes.
PASS never authorizes publishing, merging, or deploys.

When preparing a PR or asked for a brief, use [PR context](../pr-description-style/SKILL.md)
for the final patch, proof, risks and recovery. Keep publication separate.
