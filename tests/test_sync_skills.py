import os
from pathlib import Path
import subprocess
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/sync-skills/scripts/sync.sh"


class SyncSkillsTest(unittest.TestCase):
    def test_link_preserves_codex_root_and_skips_retired_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            repo = home / "agent-skills"
            legacy = home / "derek-claude-config"
            shared = home / ".agents/skills"
            codex = home / ".codex/skills"
            claude = home / ".claude/skills"
            for root in (repo, legacy):
                subprocess.run(["git", "init", "-q", root], check=True)

            def skill(root, name, command=None):
                folder = root / "skills" / name
                folder.mkdir(parents=True)
                (folder / "SKILL.md").write_text(f"---\nname: '{command or name}'\n---\n")
                return folder

            for name in ("grill-with-docs", "model-picking", "caveman", "grilling"):
                skill(legacy, name)
            skill(legacy, "alias", "simplify-loop")
            shared.mkdir(parents=True)
            codex.mkdir(parents=True)
            (shared / "pr-description-style").symlink_to(skill(repo, "pr-description-style"))
            (codex / "derek-code-pass").symlink_to(skill(repo, "derek-code-pass"))
            skill(repo, "grilling")

            def sync(*args):
                return subprocess.run(
                    ["bash", SCRIPT, *args, legacy, repo],
                    env={"PATH": os.environ["PATH"], "HOME": str(home),
                         "SKILL_DESTS": f"{shared} {codex} {claude}"},
                    check=True, capture_output=True, text=True,
                ).stdout

            self.assertNotIn("LINKED", sync())
            self.assertFalse(claude.exists())
            self.assertEqual(sync("--link").count("RETIRED "), 4)
            expected = {"grilling", "pr-description-style", "derek-code-pass"}
            self.assertEqual({p.name for p in claude.iterdir()}, expected)
            self.assertEqual({p.name for p in codex.iterdir()}, {"derek-code-pass"})
            self.assertEqual({p.name for p in shared.iterdir()}, expected - {"derek-code-pass"})
            for dest in (shared, codex, claude):
                for link in dest.iterdir():
                    self.assertEqual(link.resolve(), repo / "skills" / link.name)
            self.assertNotIn("LINKED", sync("--link"))
