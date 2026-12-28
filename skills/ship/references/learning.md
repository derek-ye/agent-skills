# Learn from interventions

Use a private local record outside the product checkout. Use ~/.codex/pr-to-review/observations.md by default. Create if needed. Keep only durable summaries, T3 source links and revision references. Never copy whole chats, customer data or secrets.

On an audit, list top-level T3 threads for the requested scope including settled work. Page messages forward from afterPosition=-1 using nextPosition. Include older imported conversations when relevant. Inspect local user messages and surrounding responses. Exclude agent relays, inherited turns, quoted prompts and approval UI text as independent signals. Deduplicate by root decision across threads. Revisit updated threads since the last audit. Report coverage and gaps.

Append one observation per material intervention or update a duplicate. Record date, source and decision, what the agent did, what Derek changed, what was knowable, and the smallest earlier check. Distinguish initial instruction, clarification, new fact, subjective choice, preventable rework and agent failure. Only count preventable rework as friction. Look for a counterexample.

Route the fix to one owner. If guidance existed, repair its trigger or verification. Put deterministic checks in tooling where appropriate, project facts in project notes and durable judgment in the narrowest skill. Keep conflicting or one-off choices local. An explicit standing preference or the same rationale in two independent tasks warrants a candidate. Propose a scoped edit with an exception and a replay case. Respect authorization for persistent edits. Never infer permission from repetition.

Use [retrospective](../../retrospective/SKILL.md) for the weekly audit and approval gate. Never let an inference change a standing skill without Derek approving the specific change.
