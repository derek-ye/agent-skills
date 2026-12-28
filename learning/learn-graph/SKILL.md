---
name: learn-graph
description: Read and maintain Derek's learning knowledge graph, a folder of linked markdown notes holding one idea per note, the reasoning that connects ideas, and dated evidence of what he has shown he understands. Use when a learning session needs to know what has been covered, when a lesson ends or pauses and what was taught must be saved, or when asked to save or list pending learning goals, or to look something up in, import notes into, check, or clean up the learning graph. Not for teaching or quizzing (use learn-probe or learn-teach), and not for his other notes or todos.
---

# Learning graph

The graph is the memory shared by every learning session. It lives in `~/Documents/Learning Vault`:

| Path | Holds |
| --- | --- |
| `Pending.md` | Optional list of explicit interests for later, separate from the graph. |
| `Index.md` | One line per topic map. Start here. |
| `Maps/<Topic>.md` | Links to the ideas in a topic, foundations first, and to its sessions. |
| `Graph/<Name>.md` | One idea: its statement, what it follows from, and evidence. |
| `Sessions/<date> <Goal>.md` | One sitting: goal, assessment, plan, log, summary. |

Read [formats](references/formats.md) before writing any note. The helper is `scripts/graph.py` in this skill's folder; run it with `python3`. It only reads.

For read-only, no-save or chat-only work, skip all writes, including setup and repairs.

## Pending interests

Use `graph.py pending` to list open goals on request. Listing never changes them.
Only capture a goal the user explicitly wants to learn later or asks to queue.
Use the existing private Learning Vault only. If unavailable or `Pending.md`
redirects outside it, skip capture and say it was unsaved.

Read [the queue format](references/formats.md#pending-interests) and re-read
`Pending.md` immediately before editing. Skip equivalent open goals even if
worded differently. Append just one unchecked line for each new goal, creating
the file only on first capture. Preserve other text. Never record conversation
context, inferred gaps, mastery or evidence. Never create ideas, maps or sessions
from capture. To start a lesson from this list, use `learn-probe`.

## What the graph means

- An idea note states one claim that is true about the world. It does not describe the learner.
- A link under "Follows from" means the linked ideas together entail this one. Nothing looser earns a link: not "related to", not "taught just before".
- A note existing means the idea was taught or demonstrated once. It does not mean the learner holds it now. Only the dated Evidence lines say anything about that, and they are observations from that day, not a current grade.
- An idea with no note is untested, not unknown.

## Reading

1. Read `Index.md`, then the map for the topic. No fitting map means the topic is new.
2. Run `graph.py outline "<Topic>"` to get every idea in the map with its statement and what it rests on.
3. To walk from one idea, run `graph.py neighbours "<Name>" -d 2`. It prints what the idea rests on, what it supports, and its recent evidence. By hand: the links under "Follows from" lead down to what it rests on, and a grep of `Graph/` for `[[<Name>` finds the notes it supports.
4. For a topic with no map, run `graph.py find <words>` for each idea the goal depends on. Ideas taught under another topic still count.
5. Open the session notes linked from an Evidence line when you need the detail behind it.

Done when you can say which ideas near the goal exist, what each rests on, and what the latest evidence shows for each.

## Saving a lesson

Do this when a plan landmark is finished and when a session ends or pauses. Work from what was actually taught and demonstrated, not from the plan. The calling skill writes the session note's Summary and status; when saving on your own, write them too.

1. **List candidate ideas.** Take each claim the lesson established and that later reasoning could build on. Also take ideas the learner demonstrated with sound reasoning at any point in the session. If the lesson reached its goal, the goal's conclusion is an idea too, linked to what it rests on, even when those ideas belong to another topic.
   - One claim per idea. If it needs "and", it is probably two.
   - Write it so it stands alone: no "as we saw", no reference to the lesson's example.
   - Store a misconception as its correction. The misconception itself goes in an Evidence line.
   - Skip asides, analogies and anything a reference would not bother to state.
2. **Search before creating.** For each candidate run `graph.py find <distinctive words>` and read the closest hits.
   - Same claim in different words: do not create a note. Add the new wording to that note's `aliases` and the session to its `sources`.
   - Existing statement is wrong or vague: correct it in place.
   - Otherwise create the note.
3. **Add the reasoning.** Under "Follows from", write one bullet per argument the lesson actually gave, as links only.
   - Link only when the premises make the claim follow. A worked example that merely illustrates the claim is not a link.
   - A premise with no note: create its note if later lessons could build on it. Otherwise leave it out, and if nothing is left, the idea is a foundation.
   - Do not invent a derivation the lesson did not make.
4. **Add evidence.** Copy every Log line below the `- saved` marker into the Evidence of the idea or ideas named in its brackets, one Evidence line per Log line. A probe line names a strand; put it on the idea it demonstrated, or leave it in the session note if no idea fits. Then move `- saved` to the end of the Log.
5. **Update the map.** Add every idea the lesson used, new or existing, to the topic's map, creating the map and its `Index.md` line if needed. Add the session under "Sessions", and to `sources` on each idea it used.
6. **Check.** Run `graph.py lint` and fix every ERROR and WARN. "Keeping notes small" covers the size warnings.

Done when lint reports no errors and every new idea is reachable from a map.

## Importing notes

When asked to bring existing notes or a document into the graph, follow "Saving a lesson" with two changes: record only what the source states, and add no Evidence lines, because reading a source shows nothing about the learner.

## Keeping notes small

Notes stay small because each holds one idea. Three things still grow, and lint flags each:

- **Evidence over 12 lines:** replace the oldest lines with one summary line (`2026-12 summary: 3 correct, 2 misses, both on the independence condition`) and keep the latest six.
- **Map over 150 ideas:** split it into narrower maps and list each in `Index.md`.
- **Session note over 300 lines:** write its Summary, set `status: paused`, and start a new session note with `continues` pointing back.

A statement over 80 words usually hides a second idea; split it.

## Boundaries

- Never delete an idea note or rewrite Evidence lines unasked, apart from the roll-up above. Merging two notes that state the same claim is fine: keep one, move aliases, sources and evidence across, and repoint links.
- Read a note immediately before editing it, and keep any edits the learner made by hand.
- The vault is private. Do not copy its contents into a repository or an outside service.
