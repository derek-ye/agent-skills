"""Aggregate one verified merge window and optional handoff records. No network."""
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median
from zoneinfo import ZoneInfo

LOCAL = ZoneInfo("America/Los_Angeles")


def stamp(value):
    t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError("Missing timezone")
    return t


def score(rows, start, weeks, reviews=()):
    day = datetime.fromisoformat(start).replace(tzinfo=LOCAL)
    bins = [0] * weeks
    seen, tickets, hours = {}, set(), []
    for row in rows:
        url = row["url"]
        if url in seen:
            if seen[url] != row:
                raise ValueError("Conflicting PR records")
            continue
        seen[url] = row
        merged = stamp(row["merged"])
        elapsed = (merged - stamp(row["created"])).total_seconds()
        week = (merged.astimezone(LOCAL).date() - day.date()).days // 7
        if elapsed < 0 or not 0 <= week < weeks:
            raise ValueError("Check merge timestamp or date range")
        bins[week] += 1
        hours.append(elapsed / 3600)
        if row.get("ticket"):
            tickets.add(row["ticket"])
    result = dict(weekly_merges=bins, merged=len(hours),
                  distinct_ticket_labels=len(tickets),
                  untagged=sum(not r.get("ticket") for r in seen.values()),
                  median_open_to_merge_hours=round(median(hours), 2) if hours else None)
    cohort = {}
    for r in reviews:
        ready = stamp(r["ready"])
        if not day <= ready < day + timedelta(weeks=weeks):
            continue
        if r["task"] in cohort or not r["source"] or not r["heads"]:
            raise ValueError("Duplicate task or missing evidence")
        cohort[r["task"]] = r
    result["handoffs"] = len(cohort)
    for key in ("first_pass", "avoidable_rework", "missed_defect", "unsupported_claim"):
        known = [r[key] for r in cohort.values() if type(r.get(key)) is bool]
        result[key] = dict(yes=sum(known), known=len(known), unknown=len(cohort)-len(known))
    for key, a, b in (("queue", "ready", "start"), ("walkthrough", "start", "end")):
        times = [(stamp(r[b])-stamp(r[a])).total_seconds()/60 for r in cohort.values()
                 if r.get(a) and r.get(b) and (key != "walkthrough" or r.get("interrupted") is False)]
        if any(t < 0 for t in times):
            raise ValueError("Out-of-order review timestamps")
        result[key] = dict(n=len(times), median_minutes=round(median(times), 1) if times else None)
    return result


if __name__ == "__main__":
    src, start, weeks, *files = sys.argv[1:]
    print(json.dumps(score(json.loads(Path(src).read_text()), start, int(weeks),
                           [json.loads(Path(f).read_text()) for f in files]), indent=2))
