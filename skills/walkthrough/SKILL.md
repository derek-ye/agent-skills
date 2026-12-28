---
name: walkthrough
description: Teach how a system, feature, concept or code change works. Use for “walk me through this PR”, “help me review this myself”, architecture or data-flow questions, and written review packets. For an autonomous assessment of a diff use review.
---

# Walkthrough

Help the user predict what happens next and judge why the design works.
Default to a live explanation. Keep the project read-only. Questions grant no permission
to edit, publish, comment, approve or submit a review. Use [review](../review/SKILL.md)
when asked to independently find defects. For an explicitly requested written
packet, use [packet mode](references/packet.md) and deliver it in one pass.

## Prepare the smallest useful trace

Start from the user's question and familiarity. Read applicable repo instructions.
For an existing system, follow the actual entry point through its collaborators
to the observable result. For a concept alone, use a small illustrative example
and state its assumptions. Neither requires a PR.

For a PR, branch, range or local change, establish base and target from the
request, then PR metadata or repo conventions. State any inference. Inspect the
diff first. Check the author's claims against callers, contracts, tests and
implementation. Identify which checkout you inspected. Distinguish verified
behavior, inference, proposals and unknowns. A mock shows an expectation.
Confirm the real service separately or mark that hop unverified.

Group changes by behavior across files. Order by dependency, then spend time
where a mistake matters most. Check reachability, shared consumers, reversibility
and impact on existing data. Trace both flag states and work done before the
guard. Inspect generated contracts against their source, test assertions against
the invariant, and styles or moves for changed interaction or wiring. Compress
mechanical changes only after checking them. For a time-boxed review, give a
short reading order with a budget and a question for each stop.

## Teach one decision at a time

Follow the user's starting point. For a broad request, give a brief map, teach
the first meaningful relationship, then pause for questions. Wait for the user
before advancing. Continue through these layers at their pace.

1. **Architecture.** Place the feature in context. Explain who calls whom,
   who owns state and who delegates work. Name each role before its identifier.
   Use a small tree for containment or a labeled flow for movement when useful.
2. **Behavior.** Carry one concrete input all the way to its visible or persisted
   result. For a change, run the same example before and after, separating
   existing behavior from the delta. Show the most consequential failure path
   and what must stay true. For example, when a user renames row 7 from “Rent”
   to “Office”, trace the draft, save callback, stored record and next render.
   Explain what stays on screen if the save fails.
3. **Implementation.** Explain unfamiliar patterns from first principles before
   showing the relevant lines. Cite focused `path:line` links or exact diff
   hunks for material claims. Show where the decision happens, what the tests
   demonstrate and where a change would belong. Compare a plausible alternative,
   its cost and the condition that would change your recommendation. Separate
   engineering judgment from documented author intent.

When [Derek’s code principles](../derek-code-principles/SKILL.md) help explain
a decision, lead with its effect in the example. If row 7 keeps its draft
through a rename, show how its ID stays stable. Walk through what keying by
name would reset and when starting a fresh draft would be appropriate.

For confusing representations, show what one instance means. Distinguish owned
state, derived rows and draft buffers. Trace the callback that actually updates
state. Type assertions alone do no runtime conversion. For reuse, compare what
the consumer needs with what the adapter preserves through submission, including
identity, nested children and metadata where relevant. Check existing helpers
before calling something missing.

Answer a narrow follow-up directly and stop. Reuse the same example to repair
a missing connection. Correct mistaken assumptions explicitly. Only switch to
Socratic teaching on request. Ask one prediction at a time, wait, then explain
the result with evidence.

At the end, summarize the key tradeoff and remaining uncertainty. For a review,
name merge dependencies and only comments with a concrete consequence. Separate
coverage gaps from confirmed defects. Offer drafts if helpful and leave posting
to an explicit request.

## Optional learning detour

Explain first. Skip quizzes unless requested. When a concept keeps coming up
or unlocks an important design choice, briefly offer a deeper look and say
what it would help the user predict. Continue normally unless they opt in.

If they accept, keep track of the current step and example. Use the teaching
steps in chat only, skipping session and graph writes. Use `learn-probe`
for a new learning goal or `learn-teach` for an existing plan. If the skills
or vault are unavailable, explain in chat. Resume at the same step afterward.

For a read-only or no-save request, write nothing anywhere. Otherwise, when
the user explicitly names a learning goal for later, follow “Pending interests”
in `learn-graph` and tell them whether it was saved or already queued. If the
skill or private vault is unavailable, keep it in chat and say it was unsaved.
Questions, recurring concepts and accepting a detour alone never trigger capture.
Never infer gaps or mastery or log a walkthrough as lesson evidence.
