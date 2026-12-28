---
name: ticket-to-pr
description: Take a non-trivial implementation request from ticket to merge-ready PR with one up-front round of decisions. Use when Derek asks to implement a ticket, bug, feature or refactor and deliver a PR, or says "one-shot this". Not for questions, reviews, investigations, prototypes, or one-line fixes.
---

# Ticket to PR

The goal is a merge-ready PR after one round of decisions from Derek. Every extra round trip means a step below was skipped. Open the first message, each agent brief and the final report with the goal in one sentence.

Match the work to the task. For a small task, do steps 1–3 briefly and inline, but still write down the facts, the decisions and the PR shape before any code change.

## How Derek works

Apply [Derek’s code principles](../derek-code-principles/SKILL.md) when choosing the design.
Carry the relevant constraints into each agent brief.

- Build only what the task needs. If you added anything extra, say what and why in one line, or take it out.
- Pick the simplest design that works. If rewriting is simpler than patching, say so before you patch.
- Read the code before you say what it does. When you report a problem, say whether it was there before this change.
- Write a test only for behaviour this change adds, and only when no existing test covers it. Do not write one because a reviewer asked, and do not test another component or service.
- Check the behaviour that could break. Skip slow checks that have no bearing on it, and say which you skipped.
- Explain each change with one real example: this input goes through this code and gives this output. For a flow or a data model, draw a small diagram first.

## 1. Read the ground truth before anything else

This step is most of the work. Do not edit code yet. Load `model-picking` before spawning any agent; use research agents only when the sources can be read independently.

Fetch first and read the default branch as it is on the remote. A stale checkout gives wrong facts.

Find out, from source:

- **Backend.** Does the backend for this feature exist yet? If so, what does it accept, reject and ignore? Read the service code, not the frontend types. If it does not exist, say what the frontend must guard alone.
- **Nearest existing feature.** How does it do the same thing, and which shared components does it use? Do those components need to change at all?
- **Every action the reused parts expose.** List each one: menu items, keyboard, paste, upload, drag, close, retry. Each needs an answer for the new case.
- **What you need to run it.** Flags (find them by search, do not guess), mocks, API wrappers, stories.
- **What is already decided** in the ticket, design and linked threads.
- **How sound the foundation is.** For each part you will build on (shared component, design-system piece, endpoint), look for known bugs, missing tests, copied code, and missing states such as disabled or loading. Call each one sound or shaky, with the evidence.

Write a facts list in the thread. Each line carries its source (file and symbol, or ticket link) and a label: `code`, `decision`, `inference` or `unknown`. A source that is missing is a finding; write `unknown`, do not infer it. Mark which frontend rules the backend already enforces: those exist for the user's benefit, not to protect data.

## 2. One decision card

Send Derek one numbered card before coding. Put the card in a message he will see in full, then ask through the question tool: at most four prompts, related choices grouped, each prompt carrying the facts it needs. Give one recommended set of answers so he can accept it whole or change numbered items.

The card covers:

- Behaviour for every action from step 1 in each new state or row kind, as a small grid of action against state.
- Edge cases the facts leave open.
- User-facing copy.
- What is out of scope and becomes a ticket.
- Foundation debt: each shaky part from step 1, what it will cost this PR, a rough size to fix it properly, and a recommendation. The default is to work around it and ticket the fix, so Derek can budget that work apart from this project.
- PR shape (step 3).
- One check that proves "done", which someone can run.

Choose a default yourself only when it cannot change what the user sees or the scope, and list those defaults on the card. Do not ask product questions one at a time later. If one appears mid-build, collect it for the next card unless it blocks all work.

## 3. Plan the PR shape before coding

List each PR with its purpose, base, what it depends on, files it shares with another PR, and rough size. This list goes on the decision card.

- One PR does one thing. Before moving reviewed code, compare the churn with a
  smaller follow-up. Check for dependent PRs and identify the first consumer
  of each new file. Verify affected layers against their actual bases.
- A change to a shared component goes in its own PR when it can be reviewed, tested and merged alone.
- Follow the repo's branch rules. Never rebase or force-push without Derek's say-so.

## 4. Build

- Run independent work as parallel background agents in separate worktrees. Stay free to talk.
- A brief states the goal, the bounded task, files to read, the facts list, the acceptance check, allowed side effects, the hard rules of the repo, and the report format.
- Fix the case that happened, not every case that could. Propose anything wider; do not build it.
- Read every diff an agent returns. Its report is a claim, not proof.

## 5. Prove it before pushing

- Run the check from the card. For a bug, watch the same repro fail and then pass.
- For UI, run the real surface and look at it. Green mocked tests do not prove the screen works.
- Read your own diff for work that does nothing, repeated queries, and a smaller way to do the same thing. Run [test-guidance](../test-guidance/SKILL.md) on added or changed tests.
- One agent that did not write the code reviews the diff once. Check each finding against the code yourself and fix the confirmed ones. No second round unless a fix was large.
- Push when this passes, unless the repo has its own rule for when to push.

## 6. Publish

- PR body under 40 lines. Lead with the problem, then what changed, scope, and how it was verified.
- Take screenshots last, once, after code and copy are frozen. Keep the dev server warm.

## 7. Review bots and CI

- Wait for the full pass. Sort the plain cases yourself: a clear bug in this PR's own code is a fix, a clear style nit is a decline.
- Put the rest to the review panel in one batch: anything marked blocking or important, anything whose fix would add a guard or grow the PR, anything you are unsure of. A bot calling something a blocker does not make it one. Only the vote does.
- Show Derek the sorted list once.
- A guard added on top of a guard needs Derek's OK.
- Review loops grow a PR one cheap fix at a time. Prefer the fix that deletes code. If the PR has grown more than 15% since first push, stop and say so.
- Two fix rounds at most. After that, hand Derek the open threads with a recommendation for each.

## The review panel

Used only in step 7, once per review pass. Three reviewers, each a different model, none of them the author and none a frontier model (no Fable, no Astra): for example Opus, Sonnet and GPT Sol. Each gets the goal, the facts list, the decision card, the diff and the whole batch of findings in one brief, and works alone. They vote; they do not hunt for new findings.

For each finding, a reviewer first checks it against the code and the facts list, then votes:

- **fix**: this PR fails its goal or harms a user without it.
- **ticket**: real, but not needed for this PR's goal.
- **foundation**: real, but the cause lies in a part this PR builds on, not in this PR. Name the part.
- **decline**: wrong, a matter of taste, or a guard the backend already provides.

A finding whose only remedy is a new test cannot be a **fix**.

Two votes decide. A finding with no majority goes to Derek with the three views. Only **fix** changes this PR. **foundation** findings never block: add them to the foundation debt list, file or update one ticket per part, and reply on the thread with the ticket.

## 8. Report

Each fix report and the final report say, briefly: what changed, why (with one example), what else it affects, any earlier decision it reverses, and any default you chose that changed the result. Label a claim only when it is not measured. Never hand Derek a check you could run.

The final report ends with the foundation debt list: each shaky part, the findings that traced back to it, the ticket, and a rough size, so Derek can plan that work on its own.

Keep these states apart: built, verified, pushed, CI green, approved, merged.

## 9. Retro

After the handoff, list each time Derek had to step in after the decision card. For each, name the step that should have caught it and propose the edit: to this skill, to `CLAUDE.md`, or to the repo (a lint rule, a script, a doc). Make the edit only when he agrees. A lesson seen in two sessions is no longer optional.

## When to stop and ask

Only for these: you cannot prove the change; the next step cannot be undone or reaches outside the task (deploys, data deletion, messages to people, other people's branches); the goal is unclear in a way that changes the result. Ask through the question tool so the thread does not look finished. Carry on with whatever does not depend on the answer.
