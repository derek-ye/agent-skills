---
name: sync-skills
description: Audit, update or repair personal skill installations across Claude Code and Codex. Preserve curated selections, retired skill exclusions and local edits.
---

# Sync skills

Use the installer’s active skill set. Check Claude Code in `~/.claude/skills`
and Codex in both `~/.agents/skills` and `~/.codex/skills`. Keep one copy per
client. Preserve intentional omissions, built-ins and unrelated work. Leave
retired names and superseded versions out of discovery, even if an older
checkout still contains them.

## 1. Survey

Run `scripts/sync.sh` to fetch remote refs without changing installed links.
It discovers repos through existing links. Pass other repo paths as arguments.
Check each branch, its distance from origin/main, local edits and link state.
Treat `RETIRED` as an exclusion. Check any `DUPLICATE` across both Codex roots
before choosing the copy to keep.

For an audit, report discrepancies and stop. For a link repair, skip repository
updates unless requested. Never infer permission to publish local work from
a request to inspect or repair an installation.

## 2. Update repositories when requested

For a clean checkout behind its upstream, use a fast-forward update.
Preserve local commits and uncommitted work. If copies differ, back them up
and compare the behavior of the active and upstream versions. Retain local
preferences and avoid reintroducing retired instructions. Ask about conflicting
requirements that the available evidence cannot resolve.

Keep the backup path for the report. Only commit and push reconciled changes
when requested. Keep unrelated local work out of the publication.

## 3. Link

Use `scripts/sync.sh --link` only for a full installation across the reported
repositories. For a targeted repair, fix just the approved links. Check the
installer exclusions before making any manual link. Then handle its report:

- `POINTS-ELSEWHERE`: a link to an old path or another repo. Repoint it only if
  the old target is gone or identical; otherwise report it.
- `PLAIN-DIR`: a real folder shadows the repo skill. Don't delete it; diff it
  against the repo and report.
- `BROKEN`: remove the link if its skill was deleted on purpose (check git
  log); otherwise report it.
- `NAME-MISMATCH`: the frontmatter `name` must equal the folder name or the
  skill won't load under that name. Report it; fix only if asked.

## 4. Verify

Run the survey again and verify the requested links resolve to the intended
sources. Check both Codex roots for duplicates. Distinguish optional omissions
from broken dependencies. Verify discovery in a fresh session where possible.

## Report

Summarize repairs, remaining conflicts, backups and any unverified runtime
behavior. Distinguish local changes from published updates.
