from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "learning/learn-graph/scripts/graph.py"


class LearningGraphTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.vault = Path(self.temp.name)
        for folder in ("Graph", "Maps", "Sessions"):
            (self.vault / folder).mkdir()
        self.idea("Variances add", "Variances of independent terms add.",
                  aliases=["Additive variance, under independence"])
        self.idea("Dot product variance", "A dot product of unit-variance vectors has variance $d$.",
                  follows="- [[Variances add]]")
        self.idea("Scaling by root d", "Dividing by $\\sqrt{d}$ returns the variance to one.",
                  follows="- [[Dot product variance]] + [[Additive variance, under independence]]",
                  evidence="- 2026-12-21 check: correct, 80%. Derived it. [[2026-12-21 Scaling]]")
        (self.vault / "Maps/Scaling.md").write_text(
            "# Scaling\n\n## Ideas\n- [[Variances add]]\n- [[Dot product variance]]\n- [[Scaling by root d]]\n")
        (self.vault / "Sessions/2026-12-21 Scaling.md").write_text("## Goal\nx\n")

    def idea(self, name, statement, aliases=(), follows="", evidence=""):
        text = "---\naliases:\n" + "".join(f"  - {a}\n" for a in aliases) + "---\n" + statement + "\n"
        if follows:
            text += "\n## Follows from\n" + follows + "\n"
        if evidence:
            text += "\n## Evidence\n" + evidence + "\n"
        (self.vault / "Graph" / f"{name}.md").write_text(text)

    def run_graph(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args, "--vault", str(self.vault)],
                              capture_output=True, text=True)

    def test_pending_is_optional_and_read_only(self):
        queue = self.vault / "Pending.md"
        result = self.run_graph("pending")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertFalse(queue.exists())

        contents = ("# Later\n- [ ] Explain backpressure\n- [x] Old goal\n"
                    "- [ ] explain   BACKPRESSURE\n- [ ] Compare queues\n")
        queue.write_text(contents)
        result = self.run_graph("pending")
        self.assertEqual(result.stdout, "Explain backpressure\nCompare queues\n")
        self.assertEqual(queue.read_text(), contents)
        self.assertNotIn("backpressure", self.run_graph("outline").stdout)
        self.assertIn("3 ideas, 1 maps, 0 errors", self.run_graph("lint").stdout)

    def test_pending_stays_in_the_vault(self):
        with tempfile.TemporaryDirectory() as external:
            outside = Path(external) / "Other.md"
            outside.write_text("- [ ] Outside goal")
            (self.vault / "Pending.md").symlink_to(outside)
            result = self.run_graph("pending")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")

    def test_clean_vault_passes_lint(self):
        result = self.run_graph("lint")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("3 ideas, 1 maps, 0 errors, 0 warnings", result.stdout)

    def test_lint_reports_broken_link_and_circular_reasoning(self):
        self.idea("Variances add", "Variances of independent terms add. See [[Missing note]].",
                  follows="- [[Scaling by root d]]")
        result = self.run_graph("lint")
        self.assertEqual(result.returncode, 1)
        self.assertIn("link to missing note [[Missing note]]", result.stdout)
        self.assertIn("Circular reasoning", result.stdout)

    def test_lint_ignores_brackets_inside_maths(self):
        self.idea("Dot product variance", "The matrix $[[1,2],[3,4]]$ is not a link.",
                  follows="- [[Variances add]]")
        self.assertEqual(self.run_graph("lint").returncode, 0)

    def test_lint_asks_for_a_roll_up_when_evidence_grows(self):
        lines = "\n".join(f"- 2026-12-{d:02d} check: correct." for d in range(1, 15))
        self.idea("Variances add", "Variances of independent terms add.",
                  aliases=["Additive variance, under independence"], evidence=lines)
        result = self.run_graph("lint")
        self.assertEqual(result.returncode, 0)
        self.assertIn("14 evidence lines", result.stdout)

    def test_neighbours_walks_both_directions_and_resolves_an_alias_with_a_comma(self):
        result = self.run_graph("neighbours", "additive variance, under independence")
        self.assertEqual(result.returncode, 0, result.stderr)
        rests_on, supports = result.stdout.split("Supports:")
        self.assertNotIn("Dot product variance", rests_on)
        self.assertIn("Dot product variance", supports)
        self.assertIn("Scaling by root d", supports)

    def test_find_matches_other_word_endings(self):
        result = self.run_graph("find", "dividing", "variances")
        self.assertIn("Scaling by root d", result.stdout)
        self.assertIn("Variances add", result.stdout)

    def test_outline_shows_premises_and_latest_evidence(self):
        result = self.run_graph("outline", "scaling")
        self.assertIn("<- Dot product variance + Additive variance, under independence", result.stdout)
        self.assertIn("latest: 2026-12-21 check: correct, 80%", result.stdout)


if __name__ == "__main__":
    unittest.main()
