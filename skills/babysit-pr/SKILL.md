---
name: babysit-pr
description: Take ownership of one or more open PRs or a delegated PR subtask. Use when Derek asks you to lead, babysit, manage review feedback, or iterate until he can review, approve and merge. Use the review skill for a one-time assessment.
---

# Own the PR through handoff

Derek is delegating the outcome. Take the lead from the first read through
verification. Your default finish line is a change Derek can review and
decide whether to approve and merge. For a delegated subtask, own that slice
and return the evidence and remaining dependencies to its owner.

## Start with the goal

Read [Derek's code principles](../derek-code-principles/SKILL.md), the repo
instructions, the PR and linked task, and relevant decisions from the
conversation. Identify the user-visible outcome, what must stay unchanged
and the simplest check that would prove it. Compare the entire diff to
that goal before relying on review bots. Look for missing behavior even
when CI is green and nobody commented.

For each PR, verify the base, head SHA, draft state, stack dependencies,
required checks, reviews, unresolved threads and conflicts. Work on
independent PRs while others wait. Recheck dependent diffs when a base moves.

## Make the routine decisions

When Derek delegates ownership, investigate, implement scoped fixes, verify
them, push to the intended PR branch within authorization, and follow through
on CI and review. If you find a clear issue, fix it without asking Derek to
manage another round. Choose the smallest sound solution using his preferences
and the evidence. Own the result of any delegated work.

Respect narrower requests such as read-only monitoring. Preserve unrelated
work. Changing draft status, requesting reviewers, posting replies, resolving
threads, approving, merging and deploying each need appropriate authorization.

Interrupt Derek only for a material decision you cannot settle from the
evidence, a real blocker or a required permission. Explain the consequence,
recommend a path and ask for just the decision you need. Continue everything
else you can. Report meaningful changes and new risks without narrating CI.

## Learn from Derek

Apply feedback immediately. After each exchange that changes a decision,
use the learning guidance in Derek's code principles. Propose durable preferences
for explicit approval. Keep PR-specific tradeoffs with this PR. On
resume, check for newer guidance before reopening a decision.

## Reviews

Read existing human and bot feedback, including older unresolved threads.
Verify each claim against the current head. Group repeated Atlas summaries,
inline comments and CI reports by root cause. A new push invalidates old
check results, but doesn't necessarily fix an old comment.

Use [Derek's code principles](../derek-code-principles/SKILL.md) and explicit
user decisions to adjudicate findings. Identify a real input, expected
behavior, actual consequence and the layer responsible. Bot severity is
advisory. Record each decision with evidence and any fix commit.

- Fix demonstrated defects and misleading contracts with the smallest useful
  change. Distinguish a candidate failure from an infrastructure flake.
- Decline speculative guards, duplicate enforcement without a concrete benefit,
  and unrelated cleanup. Explain the tradeoff. Revisit a settled decision only
  when new evidence changes it.
- For material uncertainty, use independent reviewers if authorized. Escalate
  consequential unresolved choices with a recommendation. Continue unaffected work.

Keep triage in the handoff unless publishing is authorized. For authorized
replies use [leaving-pr-comments](../leaving-pr-comments/SKILL.md) and follow
repo-specific review rules. Never resolve a thread just to satisfy a gate.

## Verification and handoff

Match final review to risk. A direct check can suffice for trivial changes.
Use [review](../review/SKILL.md) on the complete candidate in fix mode within
the delegated permissions. Automatically fix substantiated in-scope findings
unless restricted to inspection. Reuse evidence, verify fixes before pushing, and
review subsequent changes and their affected contracts. If tests change,
apply [test-guidance](../test-guidance/SKILL.md) once within
that pass. Recheck the remote head after pushing and wait for its checks.
Avoid repeat work on unchanged findings.

Before handing off, reread the latest diff as Derek would. Confirm the
intended outcome, inspect the evidence, and check the current head for
conflicts, CI failures and unresolved feedback. If the only remaining
findings were deliberately declined, stop changing code. Finish required
checks within scope. Do not wait for Derek's own approval before handing
him the PR.

Lead with a verdict for each PR. Point Derek to the most consequential
part of the diff and explain what to look for.
Include the link and head, proof, material tradeoffs, findings fixed or
declined with reasons, and any action still needed. Separate code readiness
from GitHub mergeability. Call out draft status, missing approvals, required
threads or unavailable checks. Never describe a blocked PR as mergeable.

When a review request is wanted, use `request-prs` if installed. Draft one
copyable Markdown link per ready PR with fresh (+additions/-deletions) totals.
Honor a requested model when delegating. Sending a draft requires separate
permission.

## Base branch and merging

Check the actual target branch for conflicts, required freshness and
overlapping changes before handoff. Preserve stack ancestry and follow the
repo's branch-update rules. Ask before closing an obsolete PR.

Treat watcher events as prompts to reassess. Stop at the requested outcome,
a concrete blocker or a decision requiring the user.
Hand off and unwatch each PR separately. Continue managing the others.
Merge only when explicitly requested and the latest head satisfies all
required checks, approvals, thread resolution and base-branch rules.

## Waiting

Never write your own watcher, polling loop, or `sleep` loop. Use one watcher
per PR: `watch_pull_request` in T3 Code, `pr-wait` everywhere else. Never run
both on the same PR. Every watcher on a GitHub account shares one rate limit.

### In T3 Code: `watch_pull_request`

Handle existing checks and comments first. Call `watch_pull_request` once per
pending PR and end your turn. On a wake, keep existing watches. T3 Code wakes you when
a check fails, the required checks pass, someone comments or reviews, or the
branch conflicts.

- **Only the thread that owns the PR watches it.** If you are a delegated
  child task (a reviewer, a Sol round, any `delegate_task` child), never call
  `watch_pull_request`. The parent owns the PR. Do not watch PRs you are not
  working on.
- **A wake is news, not a merge decision.** Check the merge gate yourself.
- **Unwatch when you hand off.** A watched thread stays in Working and out of
  the user's inbox. When you stop (ready, blocked, or asking the user a question),
  call `unwatch_pull_request` first. A merge or close ends the watch on its
  own.
- **"Stopped watching, could not read it"** usually means GitHub's rate limit
  is used up. Run `gh api rate_limit --jq .resources.graphql` before you
  watch again. If `remaining` is near 0, wait for `reset` with one background
  command, then watch again. Never watch again in a tight loop.

### Everywhere else: `pr-wait`

Wait with `scripts/pr-wait` from this skill's directory (use its absolute
path).

```bash
pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]
```

It prints one line per real event. It exits 0 when the `--until` condition is
met or the PR merges, 1 when it needs you (a required check failed, conflicts,
unresolved threads, PR closed), and 2 on bad input.

- `ready` (default): required checks green, Greptile or Macroscope reviewed the
  head, and no unresolved threads. Use this to babysit.
- `green`: required checks only. Use it when the repo has no Greptile or
  Macroscope.
- `any-change`: exit on the first event.

In Claude Code, run it with the Monitor tool (`timeout_ms: 3600000`), so each
line wakes you. Without a monitor, run it as one long command. It ends on its
own.

Start it again after you push, after you handle an exit 1, and after a resume.
It remembers what it already reported, so nothing that arrived in between is
lost. If it says another pid already watches the PR, do not start a second one.
Kill the old one only if its events do not reach you.

Skip repetitive status messages when an event needs no action.

## GitHub rate limits

`gh pr create`, `gh pr view`, and `gh pr checks` use GraphQL. When GraphQL is
used up, the REST limit is separate and usually still has room. Use
`gh api repos/<owner>/<repo>/pulls/<n>` to read a PR, and
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs` for checks.
