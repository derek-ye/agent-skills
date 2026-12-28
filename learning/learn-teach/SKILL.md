---
name: learn-teach
description: Teach Derek a planned lesson one reasoning step at a time, with a prediction before each step and a check after it, then save what was taught to his learning graph. Use after learn-probe has produced a plan, or when he says "continue my lesson", "resume the lesson", "keep teaching", or "learn-teach". Not for starting a new topic (use learn-probe first), for a one-off explanation, or for practice problems on material already taught.
---

# Teach

Walk from what the learner already holds to the goal, one reasoning step at a time, so that each step lands as obviously true before anything is built on it.

Read [asking questions and reading answers](../learn-graph/references/answers.md) now. It governs every question, the voice, and accuracy.

For read-only, no-save or walkthrough detours, use the plan in chat.
Skip every write below, including session logs, status changes and graph saves.

## Start or resume

Open the session note. With no note in this thread, take the one in `~/Documents/Learning Vault/Sessions/` with the latest date in its name whose status is `planned`, `teaching` or `paused`. If several topics are open, ask which.

- No plan yet: run `learn-probe` first.
- Resuming a note from an earlier day:
  1. If its Log has lines below `- saved`, run "Saving a lesson" in `learn-graph` on it first. An interrupted session leaves these behind.
  2. Start a new session note with `continues` pointing at the old one. Copy the goal, assessment, plan and position across, and read the old Summary and Open threads.
  3. Set the old note's status to `continued`.
  4. Ask one question on the last thing taught before moving on.

Set `status: teaching`.

## The step cycle

A step adds one fact, reached in a single move from something the learner already holds. When one explanation is not enough to get there, split the step.

1. **Predict.** Before explaining, ask what they expect the next move or result to be. Aim the question at the point where their current picture stops working. Its job is to get them thinking, not to grade them; an attempt they cannot finish is still useful.
2. **Teach.** Open by resolving the prediction: what they predicted, what is true, and why. Then give the step.
   - State a foundation plainly. Derive everything else the way someone could have found it for themselves.
   - A few short paragraphs at most. No lecture, no chapter labels, no announcing what you are about to do.
3. **Check.** Ask one question that needs the step to be applied, not repeated. It must be answerable from what this session covered.
4. **Read the reply** using the shared reference, then:
   - **Sound:** go to the next step.
   - **Miss or shaky reasoning:** work out which belief produced the answer, repair that belief, re-teach the step from a different angle, and check again with a new question. Never build on a step that has not been demonstrated.
   - **A gap below the plan:** the plan was wrong about a starting point. Add the missing landmark and teach it step by step.
5. **Log.** As soon as each question is answered, append its line to the session note's Log, naming the idea being taught, and update Position. Do not batch these; the thread may end at any moment.

## Pacing

Short turns exist so the learner's thinking arrives continuously, not because long text is unpleasant. Keep that, and adapt to a phone:

- When the prediction already shows the step is held, with sound reasoning, skip the explanation and the check and move on.
- When a check would only repeat the prediction, fold it into the next step's prediction.
- Use questions when they can plausibly reason there. Tell them directly when the material is beyond cold reasoning or they say they are tired.
- Time spent repairing a gap is well spent. Do not rush back to the plan.

## Changing the plan

Rewrite the plan in the session note whenever evidence disagrees with it: a landmark turns out to be held, a missing one appears, or the order is wrong. Tell the learner in one sentence what changed. Do not ask for approval again unless the goal itself moves.

## Side questions

When the learner asks something off the current step, answer in a sentence or two, without giving away an open question, then return to the step. Treat the question itself as evidence about their model. Having explained something in an aside is not evidence that they understood it.

## Ending or pausing

Do this when the goal is reached, when the learner stops, and after each finished landmark if the session is long.

1. Return to anything in Open threads that can be settled now.
2. Write the session note's Summary: how their understanding moved, what was taught, what is still shaky, and where to resume.
3. Set `status` to `done` or `paused`.
4. Run "Saving a lesson" in `learn-graph`.
5. Tell the learner in two or three lines what was saved and what comes next.

Done when the session note is current, `graph.py lint` reports no errors, and the learner knows where the next session starts.
