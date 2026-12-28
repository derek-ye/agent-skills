# Note formats

Three kinds of note. Copy the shapes exactly; `scripts/graph.py` parses them.

## Pending interests

Outside the three note types, optional `Pending.md` at the vault root holds
plain one-line goals in the learner’s words. Use no links or metadata.

```markdown
- [ ] Predict when backpressure slows a producer
```

Change only the selected box to `[x]` once a confirmed lesson has a saved
session for that goal. Checked means picked up, with no claim about ability.

## Idea note: `Graph/<Name>.md`

```markdown
---
aliases:
  - Softmax normalises scores
created: 2026-12-21
sources: ["[[2026-12-21 Transformer attention]]"]
---
Applying softmax to a row of scores gives non-negative weights that sum to one, so each row can be read as a distribution over positions.

## Follows from
- [[Exponential is always positive]] + [[Dividing by the total makes parts sum to one]]

## Evidence
- 2026-12-21 check: correct, 70%. Derived it from the definition without help. [[2026-12-21 Transformer attention]]
- 2026-12-28 predict: miss, 90%. Assumed columns sum to one, not rows. [[2026-12-28 Transformer attention 2]]
```

- **Name:** a short headword, the way a glossary would list it. Unique across the whole vault, so it must differ from every map name too. Letters, digits, spaces and hyphens only.
- **aliases:** other wordings of the same claim, one per line. **created:** the day the note was made. **sources:** every session that taught or re-used the idea.
- **Statement:** everything before the first heading. One claim that is true about the world and makes sense with no lesson around it. Use LaTeX for maths.
- **Follows from:** one bullet per argument, on one line, containing links only. Links joined by `+` are needed together. A second bullet is a separate, independent argument for the same claim. Omit the section for a foundation.
- **Evidence:** newest last, one line per question answered. Each line is `date kind: outcome, confidence. What the reasoning showed. [[Session]]`.
  - Kind is `probe`, `predict`, `check`, or `practice`.
  - Outcome is `correct`, `partial`, `miss`, or `don't know`.
  - Leave confidence out when none was given.

## Map note: `Maps/<Topic>.md`

```markdown
# Transformer attention

Scope: how attention scores are computed, normalised and used inside one layer.

## Ideas
- [[Exponential is always positive]]
- [[Softmax rows sum to one]]

## Sessions
- [[2026-12-21 Transformer attention]]
```

Links only, foundations first. Do not copy statements into a map; `graph.py outline` prints them from the idea notes. An idea may sit in more than one map. Add each new map to `Index.md` as `- [[Topic]]: scope`.

## Session note: `Sessions/<YYYY-MM-DD> <Goal>.md`

```markdown
---
goal: Understand why attention divides by the square root of the key dimension
status: teaching
continues: "[[2026-12-14 Transformer attention]]"
---
## Goal
What the learner wants to be able to do or see, in their words, and why.

## Assessment
- **Dot products:** reasons reliably about them as projections. Could not say how the variance of a sum of products grows. Untested: behaviour in high dimensions.
- **Softmax:** ...

## Plan
1. Variance of a sum of independent terms
2. Dot product of random vectors grows with dimension
3. Large scores push softmax toward one-hot
4. Scaling keeps the variance at one

Position: 2

## Log
- probe [dot products]: correct, 90%. Read the dot product as a projection without prompting.
- probe [softmax]: don't know. Had not met the term "temperature".
- saved
- predict [Variances of independent terms add]: partial, 50%. Knew variances add, unsure about the independence condition.
- check [Variances of independent terms add]: correct, 90%.

## Open threads
- Unsure whether keys are really independent in a trained model. Revisit at the end.

## Summary
Written when the session ends or pauses: how the learner's understanding moved, what was taught, where to resume.
```

- **Name:** the date, then a short topic. Letters, digits, spaces and hyphens only.
- **status:** `probing`, `planned`, `teaching`, `paused`, `done`, or `continued` (a later session note took over).
- **continues:** only when this session picks up an earlier one.
- **Log:** one line per question, written as soon as it is answered. The square brackets hold the strand during probing and the name of the idea being taught during teaching, so the line still makes sense after the plan changes. When a line showed something about two ideas, name both: `[Idea A; Idea B]`. The line `- saved` marks how far the Log has been copied into Evidence; move it to the end after each save.
- **Plan:** landmarks in teaching order. When one landmark needs two others that are independent of each other, say so in its line: `4. Scaling keeps the variance at one (needs 1 and 3)`.
- **Position:** the landmark the latest question was about. It marks where the lesson is. It does not mean earlier landmarks are mastered.
