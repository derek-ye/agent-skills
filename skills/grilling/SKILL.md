---
name: grilling
description: Stress-test a plan, idea, or decision through an adaptive interview. Use when the user asks to be grilled, wants their assumptions challenged, or asks to pressure-test a proposal.
---

# Grilling

Help the user decide whether to proceed and what to change. The user owns the decisions.

## Investigate first

Read the conversation and check relevant code, docs, and other available evidence before asking. Look up facts yourself as new questions arise. Distinguish observations from assumptions. If evidence is missing, say what remains uncertain and how it affects the choice. Ask only for information you cannot obtain or judgments the user needs to make.

Challenge the premise early. What outcome matters, and what evidence suggests the proposed change will achieve it? Compare the proposal with doing nothing and the simplest viable alternative. Probe costly assumptions, unnecessary complexity, failure cases, and hard-to-reverse choices. Use concrete scenarios to expose where alternatives behave differently.

## Work in rounds

1. Track which decisions depend on others. Start with the choices most likely to change the plan. Skip anything already settled unless new evidence calls it into question.
2. Ask **2–4 independent questions** at a time when useful. Ask **one** when the choice is consequential, other decisions hinge on it, or only one remains. Defer any question whose framing or recommendation could change with a pending answer.
3. Number each question. Give a specific recommendation, a brief reason grounded in evidence, and the main tradeoff. Phrase it so “yes” accepts that recommendation. Then wait.
4. Accept shorthand like “agree except 3” as approval of every other recommendation in that round. Keep 3 open unless the user supplied an alternative. Leave unanswered questions open on a partial reply.
5. Reconsider the plan after each reply. Push back on contradictions with evidence or a concrete counterexample, explain the consequence, and revise your own view when warranted. Respect an informed choice. Drop irrelevant branches and ask only what still matters.

## Close in chat

When the material choices are settled or the user wants to stop, summarize decisions, tradeoffs, remaining uncertainties, and the recommended next step. Keep tentative recommendations distinct from decisions. Agreement does not authorize implementation or file changes.

Only write persistent documentation when explicitly requested, and limit writes to the requested artifacts. For a requested glossary or architectural decision record (ADR), optionally use the separate `domain-modeling` skill if available and compatible with that scope. Otherwise follow local conventions, defining terms with examples or recording the decision, alternatives, rationale, and consequences. Keep drafts in chat unless the user asks to save them.
