# Learning skills

Three skills that turn an agent chat thread into a tutor with a memory.

- `learn-probe`: settles the goal, finds the edge of what the learner already
  understands, and plans the shortest path from there.
- `learn-teach`: teaches the plan one reasoning step at a time, with a
  prediction before each step and a check after it.
- `learn-graph`: owns the knowledge graph the other two read and write, and the
  note formats and helper script that go with it.

Start with `/learn-probe <topic>` in Claude or `$learn-probe <topic>` in Codex.
Continue with `learn-teach`. Link each skill once per client. Codex discovers
`~/.agents/skills` already, so skip a second copy in `~/.codex/skills`.

## Pending interests

During a walkthrough, “I want to learn about backpressure later” can add
one unchecked goal to `Pending.md` in the existing private vault. An ordinary
question or a read-only walkthrough saves nothing. Ask “what did I want
to learn later?” to list goals, or “start a lesson from my pending interests”
to choose one. Only a confirmed lesson moves the goal into a session.
See [the queue format](learn-graph/references/formats.md#pending-interests).

## The vault

State lives outside this repo, in `~/Documents/Learning Vault`: a folder of
linked markdown notes holding one idea per note, the reasoning between ideas,
and dated evidence of what the learner has shown. It is private and is never
committed here. Create it once:

```sh
mkdir -p ~/Documents/"Learning Vault"/{Graph,Maps,Sessions}
printf '# Index\n\n## Topics\n\n' > ~/Documents/"Learning Vault"/Index.md
```

`learn-graph/scripts/graph.py` reads the vault (`outline`, `neighbours`,
`find`, `pending`, `lint`). It needs Python 3.9 or later and no packages. Pass
`--vault PATH` to use another folder.

## Install

The skills link to each other by relative path, so keep the three folders
side by side. Follow the [installation instructions](../README.md#installation)
to include them while respecting retired skill exclusions.

## Credit

The method (probe the edge of understanding, plan a minimal path, teach in
single reasoning steps, keep a graph of propositions and the reasoning between
them) follows [LearnHarness](https://github.com/amosblomqvist/learnharness) by
Amos Blomqvist. These skills are an independent reimplementation written from
its ideas; no code or prompt text is copied from it.
