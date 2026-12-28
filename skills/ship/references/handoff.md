# Hosted checks and personal review

Use the runtime's PR tools. Before publishing or updating, refresh the hosted
head, base, approvals, dependents, conflicts, open/draft status, mergeability,
auto-merge and queue. Flag any risk of landing before personal review immediately.
Change state only when authorized. Once review starts avoid discretionary churn.
If a push would cost approval, prepare the delta locally and ask about that
tradeoff unless already decided. Keep real defects visible.

After a push confirm the hosted SHA. After a base move, parent rewrite, squash
or merge, compare each affected child's hosted file list and diff, including
generated files, against its intended slice. Check where behavior first becomes
reachable. Reverify affected paths and refresh outdated PR evidence.

Inspect required checks, human reviews, summary-only bot reports and inline
threads, including older unresolved feedback. Group by cause and compare against
base. Fix demonstrated in-scope harm including exposed old defects. Explain
declines and distinguish proposed replies from posted or resolved threads.
Verify fixes and recheck the changed head. Use confirmed host watches for
pending checks when available. Never claim an unconfirmed watch.

Mark each layer ready only with a current scoped diff, verified behavior,
risk-appropriate review complete, required checks passing or confirmed
inapplicable and no unexamined feedback or unresolved actionable findings.
Inspect actual proof and live state yourself. Report missing proof, dependencies
and mixed readiness per layer. Separate approval, merge eligibility, deployment
and rollout. Do not wait for Derek's review to invite it.

Lead with any decision and recommendation. In one brief for the stack give a
concrete before → after trace, flag unverified hops, link the judgment calls
and explain the simpler alternative and consequence. Mark checked mechanical
changes. Include UI evidence where relevant. Give each PR link, base/head,
proof, remaining risk and owner. Focus updates on meaningful deltas. Offer
the [full packet](../../walkthrough/references/packet.md) on request.

In a [walkthrough](../../walkthrough/SKILL.md), follow Derek's starting point.
Explain the riskiest invariant in context and pause for questions. Questions
alone authorize no changes. After requested edits refresh invalidated evidence
and show the delta.
