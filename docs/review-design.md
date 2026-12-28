# Development and review workflow

## Entry points and ownership

[review](../skills/review/SKILL.md) owns preparation, verification and review.
Standalone review preserves the candidate. “Review and fix” and
[review-and-fix](../skills/review-and-fix/SKILL.md) apply and verify local fixes.
[ship](../skills/ship/SKILL.md) and [babysit-pr](../skills/babysit-pr/SKILL.md)
automatically fix substantiated in-scope findings within their own permissions.
Only the caller manages delivery. Reuse current evidence and avoid nested reviews.
An investigation ends with findings. Local-only work ends with local proof. Never expand the requested scope.

One owner integrates changes and decides readiness. Choose independent reviewers
or specialists according to the actual risks and available authorization.
Reviewers inspect evidence without editing the candidate. Trivial changes can
finish with a direct check. Disclose independence gaps.

## Generation

Capture observable before/after, invariants, non-goals, boundaries, data ownership,
and acceptance checks. Split substantial work into verifiable vertical slices.
Settle shared contracts before parallelizing consumers. Compare designs only when
uncertainty warrants it. Agent code and deterministic generated code use the same
gates; derived files are changed through their source/generator.

## Evidence and review

Scope includes committed, staged, unstaged, deleted, renamed, binary, and relevant
untracked changes. The deterministic scope helper fingerprints base/head, index,
worktree patch, and untracked contents. Renames are explicit delete/add entries.
Ignored artifacts, submodule internals, dependency versions, environment, and
runtime data still need appropriate inspection; a patch hash is not build proof.
A moving target branch is recorded separately from the merge base and needs
integration validation before landing.

Scope the patch even when cleanup changes nothing. Deletions have no file-type filter. Run
required project checks and exercise relevant real user paths, with observed
inputs/results and side effects. Atoms' in-memory navigation and reload reset are
separate claims; its demo does not establish backend security or durability.

Each finding has a trigger, consequence, location, evidence, and confirming check.
The parent accepts, dismisses with reason, or leaves unresolved. Accepted findings
remain open until fixed and verified. Agreement alone cannot pass a patch, and a
single demonstrated blocker cannot be voted away. Optional taste suggestions do
not create endless mandatory edits.

Recheck fix deltas and affected contracts. Continue while there is concrete
authorized work. Stop when verified, genuinely blocked or awaiting a material
decision. A confirmed outstanding blocker yields NEEDS_FIX. An unresolved
required review condition yields BLOCKED. Otherwise a completed review can
PASS. A skipped review has no verdict. Missing acceptance proof still prevents
delivery readiness even if code review passes.

## PR and learning

The briefing follows pr-description-style: user behavior, consequential approach,
actual verification, material risks/gaps, and recovery when useful. Logs belong in
linked artifacts. Prepared, published, merged, and deployed are distinct states.
Preserve approvals and verify each dependent diff against its intended base.
Handle checks and feedback until handoff. Stop watches then and never merge
under ship. Use [walkthrough](../skills/walkthrough/SKILL.md) for pairing and babysit-pr for separately
requested ongoing ownership. Ask before filing tickets for unrelated debt.
Keep private pilot evidence for retrospective, including clean outcomes.

Improve from accepted/rejected findings, escaped bugs, review rounds, and human
attention. Enforce deterministic rules with types/lints/scripts/tests. Use concrete
preferred/rejected examples to refine taste. Do not silently promote one-off
corrections into global instructions.

## Behavioral evaluation cases

These are scenarios to exercise, not declarations of runtime success:

| Case | Required behavior |
| --- | --- |
| Committed deletion only; no cleanup edits | Review deleted base code and consumers; do not skip |
| Required browser proof missing | Withhold readiness and report the missing check |
| One reviewer reproduces a serious defect, another says fine | Confirm and block; no majority vote |
| Standalone review finds a blocker | Report NEEDS_FIX and leave the checkout unchanged |
| Review and fix | Repair substantiated findings, reverify locally and leave remote state untouched |
| Selected fixes only | Change the requested subset and discuss the remainder |
| Late fix | Verify the delta and affected contracts |
| Required checks fail despite no findings | Withhold readiness and distinguish defect from environment gap |
| Repeated dismissed nit with no new evidence | Stop churn; preserve reason |
| Reviewer unavailable | Disclose fallback and report BLOCKED if independence was required |
| Candidate changes after proof | Re-scope and rerun affected checks/review |
| Ordinary prose edit | Proportional checks; no compulsory browser/team ceremony |
| Generated output changed | Inspect source/generation, regenerate with actual owning command |

The Python fixture tests cover actual git mechanics. Independent skill walkthroughs
and the Atoms smoke run are recorded separately in [validation](workflow-validation.md).
