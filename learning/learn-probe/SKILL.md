---
name: learn-probe
description: Default entry point when Derek wants to learn a topic. Clarifies what he wants to understand, finds the edge of what he already understands on everything that goal depends on, and plans the shortest path from there to the goal, building on his Learning Vault. Use for "teach me X", "I want to learn X", "I want to understand X", "start a lesson", "find my level on X", or "learn-probe". Also use when starting a lesson from a pending interest. Not for a one-off explanation, for continuing a lesson already planned (use learn-teach), or for graph upkeep (use learn-graph).
---

# Probe and plan

Find where the learner's understanding ends, then plan from there. Do not teach in this skill. A lesson is only efficient relative to what this learner already holds, so measure before explaining anything.

Read [asking questions and reading answers](../learn-graph/references/answers.md) now. It governs every question here.

## 1. Settle the goal

For read-only, no-save or walkthrough detours, keep all steps in chat, including
the handoff. Skip every write, even logging, status changes and queue updates.

When asked to start from pending interests, use `learn-graph`’s `graph.py pending`.
Ask which open goal to use unless already specified. If empty, ask for a topic.
Treat goals as preferences only. Never infer gaps, mastery or a starting level
from them. A request just to list goals ends with the list.

With a topic, look in `~/Documents/Learning Vault/Sessions/` for a note on this topic with `status: probing`. If there is one, continue it from its Log instead of starting again.

Ask what they want to understand and to what depth, one question at a time, until you could tell whether a lesson had succeeded. If they do not know the terrain well enough to say, record that the lesson starts with orientation and move on.

Once the learner agrees, create the session note (`learn-graph` formats) with
the goal and `status: probing` unless resuming. Only after confirming the session
is saved, mark a selected pending goal picked up per the queue format. Leave
it open if the user declines, the save fails or the session is chat-only.

Done when the goal is one or two sentences the learner agrees with.

## 2. Read the graph

Follow "Reading" in `learn-graph` for this topic and its neighbours. Note which ideas near the goal already exist and what their latest evidence shows. Use this to start higher and skip what recent evidence already settles. Evidence older than a few weeks is a lead to re-test with one question, not a fact.

## 3. List the strands

Reason backward from the goal to the ideas a lesson would depend on. Each is a strand. Three to six is typical. Check any fact you are unsure of before building questions on it.

Run `graph.py find <words>` for each strand. An idea taught under another topic, with its evidence, tells you where to start that strand.

## 4. Bracket each strand

For each strand find a **floor**, the hardest thing they reliably reason from, and a **ceiling**, the point where their reasoning runs out.

- Open with a hard question, pitched at the most the goal and the graph suggest they might manage. Skip easy openers.
- After a well-reasoned correct answer, jump far ahead. After a tentative one, take a smaller step. After a miss, step back to narrow the gap.
- Prefer short, concrete questions where different mental models predict different answers. One question may serve several strands. No trivia and no long calculations.
- A miss locates the edge. Do not explain or drill it; note it and move on.
- When the thinking shows a specific confusion, ask one follow-up aimed at it so the assessment can name it exactly.
- After each answer, add its line to the session note's Log before asking the next question, so an interrupted probe can be resumed.

## 5. Stop

Stop when you could choose a starting point and a path. Before each further question, ask whether its answer would change where the lesson starts, the order, how something is explained, or what gets checked. If not, do not ask it. Most probes need 5 to 10 questions; past 12, stop and plan with what you have.

## 6. Write the assessment

In the session note, one bullet per strand: what they reason from, how they connect ideas, where it ran out, and any misconception with the reasoning behind it. Mark what you did not test as untested. It shows nothing either way, so do not report it as a weakness or as a strength.

## 7. Plan

Build the smallest set of landmarks that gets from the floors to the goal.

- Leave out what they already hold and anything off the path.
- Each landmark is a destination, not a single message. Reaching it may take several steps.
- Test every starting point: would this learner accept it at face value, or is it a result that itself needs deriving? If the second, add what it rests on.
- Carry uncertain premises into the plan as things to check on the way.
- For each stretch, decide whether they can reason their way there with questions or whether it needs to be told.

Write the plan and `Position: 1` into the session note and set `status: planned`.

## 8. Present and hand off

Send a short message: two or three sentences on where they stand, then the landmarks as a numbered list. Ask whether to start or change anything. The plan is a guess about the learner, so change it freely when they object.

Once accepted, continue with `learn-teach`.

Done when the session note holds the goal, assessment and plan, and the learner has accepted the plan.
