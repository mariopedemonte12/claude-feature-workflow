"""The two agent definitions, the role table that names them, and the installer."""
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WINDOWS = {"feature-deep": 300000, "feature-implementer": 200000}


def frontmatter(name):
    text = (REPO / "agents" / f"{name}.md").read_text()
    return dict(line.split(": ", 1) for line in text.split("---\n")[1].splitlines())


class AgentDefinitions(unittest.TestCase):
    def test_only_the_two_agents_ship(self):
        self.assertEqual(sorted(p.stem for p in (REPO / "agents").glob("*.md")), sorted(WINDOWS))

    def test_each_has_its_window_and_inherits_tools_and_model(self):
        for name, window in WINDOWS.items():
            with self.subTest(agent=name):
                fields = frontmatter(name)
                self.assertEqual(fields["name"], name)
                self.assertEqual(int(fields["autoCompactWindow"]), window)
                self.assertNotIn("tools", fields)
                self.assertNotIn("model", fields)

    def test_the_role_table_names_the_agent_of_each_role(self):
        skill = (REPO / "skills/feature/SKILL.md").read_text()
        types = dict(re.findall(r"^\| ([^|]+?) \| ([^|]*`[^|]*) \| [^|]*`(?:haiku|sonnet|opus)`", skill, re.M))
        for role in ("Specification Writer", "Architecture & Planning", "Clean Code Critic"):
            self.assertIn("`feature-deep`", types[role])
        for role in ("Test Designer", "Implementation", "Testing", "Finding Verifier", "Phase runner (phased mode only)"):
            self.assertIn("`feature-implementer`", types[role])
        self.assertIn("`Explore`", types["Repository Analyst"])


class Installer(unittest.TestCase):
    def install(self, home, *arguments):
        return subprocess.run(["bash", str(REPO / "install.sh"), *arguments], cwd=home,
                              env={**os.environ, "HOME": str(home)}, capture_output=True, text=True)

    def test_installs_agents_next_to_the_skills(self):
        for arguments in ((), ("--project",)):
            with self.subTest(arguments=arguments), tempfile.TemporaryDirectory() as home:
                result = self.install(Path(home), *arguments)
                self.assertEqual(result.returncode, 0, result.stderr)
                for name in WINDOWS:
                    self.assertTrue((Path(home) / ".claude/agents" / f"{name}.md").is_file())

    def test_keeps_an_existing_agent_without_force_and_leaves_others(self):
        with tempfile.TemporaryDirectory() as home:
            agents = Path(home) / ".claude/agents"
            agents.mkdir(parents=True)
            (agents / "feature-deep.md").write_text("mine")
            (agents / "other.md").write_text("other")
            self.assertEqual(self.install(Path(home)).returncode, 1)
            self.assertEqual((agents / "feature-deep.md").read_text(), "mine")
            self.assertFalse((Path(home) / ".claude/skills").exists())
            self.assertEqual(self.install(Path(home), "--force").returncode, 0)
            self.assertNotEqual((agents / "feature-deep.md").read_text(), "mine")
            self.assertEqual((agents / "other.md").read_text(), "other")


if __name__ == "__main__":
    unittest.main()
