---
name: ship
description: Drive a ticket, bug, feature, refactor or existing PR stack to Derek’s personal review. Use for $ship, one-shot implementation and delegated delivery. Respect narrower stopping points. Skip standalone questions, reviews, audits and deploys.
---

# Ship to personal review

Own integration, verification and readiness across all layers. Resume from current
evidence and prior decisions. Follow repository rules and the requested scope.
For investigation alone, report evidence and stop before edits. For local-only
work, verify locally and stop before publication or remote management. Respect
read-only requests and any limits on private recordkeeping. A walkthrough
is read-only unless Derek asks for changes.

This skill grants no permissions. Respect boundaries on data, other people's
branches, publishing, messaging, resolving threads, requesting review, draft or
queue changes and deployment. Get Derek's authorization before rebasing or force
pushing. Never merge or enable automatic merging as part of ship.

1. **Understand and plan.** For new or unclear work read [discovery and slicing](references/discovery.md).
   For existing PRs inspect the hosted diff against each actual base and recover
   the behavior contract. Resolve empirical questions yourself. Batch only
   unresolved choices that materially change behavior, scope or risk, with
   evidence and a recommendation. Proceed on reversible details and independent
   work. No decision form or routine approval checkpoint.
2. **Build and prove.** Apply [Derek's code principles](../derek-code-principles/SKILL.md)
   and [test guidance](../test-guidance/SKILL.md) for changed tests. Use
   [review](../review/SKILL.md) in fix mode within ship’s permissions,
   reusing current proof. Exercise the real path. Match review depth
   and specialist help to risk. Trivial work can finish with a direct check.
   Automatically fix substantiated in-scope findings. Verify each change
   and revisit affected contracts while useful work remains. Surface
   worthwhile unrelated debt with impact, rough effort and a recommendation. Ask Derek before filing or updating tickets.
3. **Deliver within scope.** For hosted work follow [checks and handoff](references/handoff.md)
   before pushing and through personal review readiness. Preserve approvals,
   check dependent diffs and own feedback and CI until handoff. Stop when verified,
   genuinely blocked or further work requires a decision. Give the smallest
   outstanding ask and explain any missing proof. End watches at handoff.
   Further monitoring is a separate [babysit-pr](../babysit-pr/SKILL.md) request.
4. **Pair and learn.** Offer one linked brief for the outcome. When Derek joins,
   use [walkthrough](../walkthrough/SKILL.md). At each ready handoff
   including clean ones, record private evidence per [pilot](references/pilot.md).
   Update it for walkthrough events and revisions. For blocks or corrections use
   [learning](references/learning.md). Leave audits to [retrospective](../retrospective/SKILL.md).
   Propose persistent edits only for explicit approval.
