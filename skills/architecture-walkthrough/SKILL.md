---
name: architecture-walkthrough
description: Explain how an existing feature works through component relationships, state ownership, data flow, and the roles of its types. Use for architecture walkthroughs and follow-up questions about how data enters, changes, or leaves a feature, including evaluating reuse for a new input.
---

# Architecture walkthrough

Help the user predict where data lives, how an edit reaches it, and where a change belongs. Explain the relationship they are missing, not every component you discover.

## Find the answer before choosing the explanation

Trace the relevant caller, input adapter, state owner, derived representation, edit callback, and output adapter. Inspect only the portion needed for the question. A contract or mock proves a shape, not an implemented service. Identify which checkout or implementation you are describing when multiple versions matter.

Keep verified behavior, inference, proposed changes, and product decisions distinct. Do not turn a presentation preference into a domain rule: a label is not identity, and deletion protection is not editability.

## Match the question's scale

For a broad walkthrough, start with the named component in context. Explain what opens or contains it, what it renders, and which visible part of the experience each component provides. Make delegation explicit: the modal renders an editor, the editor calls a callback, and the parent performs the save. Resolve confusing or similar component names before introducing data types. For non-UI systems, explain the equivalent caller, orchestrator, and delegated responsibilities.

Use a small component tree when it clarifies containment and ownership. Then trace one concrete user action or record through those boundaries. A component tree explains where work happens; a data-flow diagram explains what moves between those components. Use both when needed rather than expecting one to explain the other.

Introduce identifiers after their roles. Explain why each representation exists rather than listing its fields. Connect the explanation to where a change would belong, without proposing an unrequested change.

For a narrow follow-up, answer it in the first sentence, add the missing relationship or one example, and stop. Do not repeat the whole walkthrough. Reuse established names and examples so the user can build on their understanding.

If the user asks “so X?”, confirm the accurate part and correct any consequential simplification. Do not agree first and quietly contradict it later.

## Make representations concrete

For unfamiliar types, clarify what one instance represents and whether a collection or hierarchy wraps it. Explain misleading names directly.

Distinguish:
- Owned application state from derived display rows and temporary edit buffers.
- A runtime transformation from a TypeScript constraint or assertion.
- An input type compatible with a parser from fields the parser actually preserves.

Follow the actual edit callback back to owned state. Do not imply that mutating a display row automatically changes the original tree. Do not draw a runtime conversion arrow solely because the code uses a different type name.

Use only the fields that explain the relationship. Add a parent and child when hierarchy is material; do not expand every example into an edge-case tour.

## Discuss reuse after establishing the baseline

Identify what the existing consumer needs, which adapter already supplies it, and what the new source lacks. Reuse claims must account for metadata preservation, nested children, identity, and the submission contract when those affect the requested behavior.

State the smallest change supported by evidence. Do not redesign APIs or collapse concepts just to make types look alike. If the user is choosing an architecture, explain the relevant tradeoff without turning the answer into an unsolicited implementation task.

Before calling something missing, inspect the existing helper and coverage. Separate a confirmed defect from an untested scenario, and an adapter defect from a limitation of the shared UI.

## Revise when the explanation does not land

Repeated clarification questions are evidence of a missing relationship, not a request for more terminology. Return to the same concrete example and explain that relationship. If the earlier explanation was incorrect, name the correction.

Prefer short connected prose, one small flow when it helps, and focused source links. Tables are useful for genuine comparisons, not mandatory type inventories. Do not impose headings or a fixed answer template on every response.

Before sending, ask: can the user now explain the relationship they asked about? Remove details that do not help them do that. Preserve material uncertainty instead of making the story artificially tidy.
