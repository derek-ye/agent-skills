# Agent skills

Canonical repository: https://github.com/derek-ye/agent-skills

Edit reusable skills in `skills/` here. Local installations should link to this
checkout instead of maintaining independent copies. Pull/push synchronizes Git;
symlinks do not fetch remote changes.

## Development workflow

- [ship](skills/ship/SKILL.md) owns delivery from discovery and planning through
  verification, authorized publication, checks and feedback to personal review.
  It respects narrower requests and stops before merge or ongoing monitoring.
- [review](skills/review/SKILL.md) prepares, verifies and reviews a change
  read-only by default. Say “review and fix” or use
  [review-and-fix](skills/review-and-fix/SKILL.md) to apply and reverify
  substantiated local fixes. Neither entry point grants publication permission.
  In Codex use `$review` or `$review-and-fix`. The built-in `/review` is separate.
  In Claude Code ask for the local review skill by name or use `/review-and-fix`.
- [babysit-pr](skills/babysit-pr/SKILL.md) handles separately requested monitoring.
- [walkthrough](skills/walkthrough/SKILL.md) teaches a system, concept or change
  interactively, from architecture through behavior to implementation. Use
  `$walkthrough` in Codex or `/walkthrough` in Claude Code. Ask for Socratic
  questions or a [written packet](skills/walkthrough/references/packet.md) if useful.
  For an independent assessment, use review. Deeper lessons are opt-in.
  Explicit goals for later can go in the [private learning queue](learning/README.md#pending-interests).
- [retrospective](skills/retrospective/SKILL.md) audits private delivery evidence.
- Use verify-atoms for Atoms or create-project-verification for another project.

See [workflow design](docs/review-design.md) for roles and evaluation.

## Installation

Link every skill directory under `~/.agents/skills` (Codex) and
`~/.claude/skills` (Claude Code). From this repo; rerun after adding a skill:

```sh
for dir in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$dir"
  for skill in "$PWD"/skills/*/ "$PWD"/learning/*/; do
    [ -e "$dir/$(basename "$skill")" ] || ln -s "${skill%/}" "$dir/$(basename "$skill")"
  done
done
```

Inspect existing destinations first and preserve independent edits. Keep built-in
and unrelated skills in place. Link the referenced sibling skills too, including
`derek-code-pass`, `derek-design-preferences`, and `pr-description-style`. A linked
skill's relative resources resolve from its real directory. Installed clients may
need a new session to discover new skills. The Claude plugin manifest also exposes
this repository's skill collection to clients supporting that plugin format.

## Other skills

- `before-after`: explain all material changes in a PR through baseline/candidate
  behavior, impact, edge cases and unintended effects; also supports event walkthroughs.

- `create-skill`: interview and codify technical workflows with evidence and review.
- `derek-code-principles`: choose simple designs and evaluate review suggestions.
- `test-guidance`: write and review behavioral tests, choose coverage, and prune
  redundant cases with before-and-after evidence.
- `agent-orchestration`: delegation, ownership, checkpoints, verification, and follow-through.
- `derek-code-pass`: scoped structure, comment, and behavioral-test preferences.
- `derek-design-preferences`: UI copy and typography preferences.
- `pr-description-style`: concise user context, matched screenshots, and evidence.
- `work-priority-summary`: work inventory, dependencies, and attention recommendations.
- `update-weekly-todos`: maintain concise Obsidian action lists.
- `learn-probe`, `learn-teach`, `learn-graph`: a tutor that probes the edge of understanding, teaches in single
  reasoning steps, and keeps a private knowledge graph. They live together in [`learning/`](learning/README.md).
- [grilling](skills/grilling/SKILL.md) stress-tests a plan in small rounds and
  summarizes decisions in chat. Use `$grilling` in Codex or `/grilling` in Claude Code.
  Ask explicitly to save docs, ADRs, or a glossary. The separate `domain-modeling`
  skill is optional. See [provenance](skills/grilling/UPSTREAM.md).
- `full-send`: upstream Theo Browne (tstack) skill that takes a change to a merged PR
  unattended. It calls `sol-loop`, `file-pr`, and `babysit-pr`, which use
  `leaving-pr-comments`; the babysitting workflow is locally adapted.
  `sol-loop` needs a harness that can run GPT Sol (T3 Code's `delegate_task`).
- `sync-skills`: pull every skill repo up to date, merge locally diverged skills,
  and link every skill for Claude Code and Codex (`scripts/sync.sh`).

## Checks

```sh
python3 -m unittest discover -s tests -v
python3 skills/review/scripts/review_scope.py --repo . --base main
```

The tests exercise git scope and evidence identity, including committed deletions,
tracked/untracked changes, renames, and an advancing base. They do not establish
that a language-model reviewer finds every bug. See the design's behavioral cases
and recorded validation for the distinction.
