import unittest
from skills.retrospective.scripts.score import score


class ReviewMetrics(unittest.TestCase):
    def test_pacific_boundary_and_duplicates(self):
        row = dict(url="a", created="2026-12-12T07:00:00Z", merged="2026-12-14T07:59:00Z")
        b = dict(row, url="b", merged="2026-12-14T08:00:00Z")
        self.assertEqual(score([row, row, b], "2026-12-07", 2)["weekly_merges"], [1, 1])
        with self.assertRaises(ValueError):
            score([row, dict(row, ticket="x")], "2026-12-07", 2)

    def test_interruption_and_missing_outcome(self):
        task = dict(task="a", source="link", heads={"a":"1", "b":"2"},
                    ready="2026-12-10T08:00Z", start="2026-12-10T09:00Z",
                    end="2026-12-10T09:10Z", first_pass=False, interrupted=False)
        other = dict(task, task="b", interrupted=True, first_pass=None, end="2026-12-10T20:00Z")
        result = score([], "2026-12-07", 1, [task, other])
        self.assertEqual(result["handoffs"], 2)
        self.assertEqual(result["queue"], dict(n=2, median_minutes=60))
        self.assertEqual(result["walkthrough"], dict(n=1, median_minutes=10))
        self.assertEqual(result["first_pass"], dict(yes=0, known=1, unknown=1))
        self.assertIsNone(result["median_open_to_merge_hours"])
        with self.assertRaises(ValueError):
            score([], "2026-12-07", 1, [task, task])

    def test_unverified_interruption_status_excludes_only_walkthrough_time(self):
        task = dict(task="a", source="link", heads={"a": "1"},
                    ready="2026-12-10T08:00Z", start="2026-12-10T09:00Z",
                    end="2026-12-10T20:00Z")
        result = score([], "2026-12-07", 1, [task])
        self.assertEqual(result["queue"], dict(n=1, median_minutes=60))
        self.assertEqual(result["walkthrough"], dict(n=0, median_minutes=None))
