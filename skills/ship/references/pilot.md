# Delivery pilot v1

Adapted from [Theo's Full Stop](https://github.com/t3dotgg/tstack/blob/main/skills/full-stop/SKILL.md). Use the
[handoff criteria](handoff.md) for hosted readiness. Keep measurements private.

## Measurement

Use one private JSON file per outcome under ~/.codex/pr-to-review/reviews/ with a stable, filesystem-safe task key. Preserve other records. Record the first verified ready handoff once, even if Derek later requests fixes. Append new heads and evidence as revisions, preserving the first. Use the source T3 message timestamps with UTC offset, or current clock at a live event. Never reconstruct elapsed work from a guess. For an early review before readiness leave the formal timing fields empty and note the exception. For a blocked task retain a separate observation for the weekly audit.

Required keys are task (stable string), version ("pilot-v1"), source (T3 link), heads (PR URL to SHA map), ready (timestamp). Include optional fields as events occur. For each non-null label include the supporting message position or event in an evidence map. Do not copy transcript text.

- start = first explicit personal walkthrough turn after ready. end = explicit review completion or decision. Mark interrupted true for known breaks, asynchronous review, or a gap over 15 minutes between turns. Explicitly record interrupted=false only when verified continuous. Missing interruption status excludes the duration. Elapsed walkthrough time includes agent responses. Never call this active human time.
- first_pass = true on explicit acceptance without implementation corrections, false on a requested correction before acceptance. A question or merge alone is inconclusive.
- avoidable_rework = correction from evidence available before handoff. missed_defect = confirmed defect discovered after readiness. unsupported_claim = consequential factual assertion shown to lack supporting evidence. Use booleans only for adjudicated events, otherwise null. Record direct counterevidence separately. Recheck after seven days.

A handoff closes delivery, not the evaluation. The weekly reviewer reconciles these records from original evidence. Keep all pilot data outside the skills repo.
