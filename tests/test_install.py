"""Tests for install.py. Run: python3 -m unittest discover -s tests"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

import install  # noqa: E402


class DiscoverAndSelect(unittest.TestCase):
    def setUp(self) -> None:
        self.plugins = install.discover(REPO)

    def test_finds_every_skill_and_agent(self) -> None:
        everything = install.select(self.plugins, [])
        self.assertEqual(
            sorted(s.name for s in everything.skills),
            ["inventory-auditor", "pipeline-build", "pipeline-identity", "pipeline-motion",
             "pipeline-review", "project-documentation", "ui-ux-design", "wiki-health"],
        )
        self.assertEqual(
            sorted(a.stem for a in everything.agents),
            ["pipeline-lead", "ui-ux-designer", "ui-ux-reviewer"],
        )

    def test_plugin_name_brings_its_agents(self) -> None:
        chosen = install.select(self.plugins, ["ui-ux"])
        self.assertEqual([s.name for s in chosen.skills], ["ui-ux-design"])
        self.assertEqual(len(chosen.agents), 2)

    def test_skill_name_brings_only_that_skill(self) -> None:
        chosen = install.select(self.plugins, ["pipeline-motion"])
        self.assertEqual([s.name for s in chosen.skills], ["pipeline-motion"])
        self.assertEqual(chosen.agents, [])

    def test_same_skill_named_twice_is_listed_once(self) -> None:
        chosen = install.select(self.plugins, ["wiki-health", "wiki-health"])
        self.assertEqual(len(chosen.skills), 1)

    def test_unknown_name_lists_the_choices(self) -> None:
        with self.assertRaisesRegex(ValueError, "nope.*Choose from: .*ui-ux-design"):
            install.select(self.plugins, ["nope"])


class Destinations(unittest.TestCase):
    def test_claude_user_and_project(self) -> None:
        home, cwd = Path("/h"), Path("/p")
        self.assertEqual(install.destinations("claude", "user", home, cwd),
                         (Path("/h/.claude/skills"), Path("/h/.claude/agents")))
        self.assertEqual(install.destinations("claude", "project", home, cwd)[0],
                         Path("/p/.claude/skills"))

    def test_codex_gets_skills_but_no_agents(self) -> None:
        self.assertEqual(install.destinations("codex", "user", Path("/h"), Path("/p")),
                         (Path("/h/.agents/skills"), None))

    def test_gemini_command_uses_repo_path_and_scope(self) -> None:
        skill = REPO / "wiki-health" / "skills" / "wiki-health"
        [command] = install.gemini_commands(REPO, install.Selection([skill], []), "project")
        self.assertIn("wiki-health/skills/wiki-health", command)
        self.assertEqual(command[-2:], ["--scope", "workspace"])


class PlanAndApply(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(lambda: __import__("shutil").rmtree(self.tmp))
        self.source = self.tmp / "src" / "demo"
        self.source.mkdir(parents=True)
        (self.source / "SKILL.md").write_text("new")
        (self.source / ".DS_Store").write_text("junk")
        self.skills_dir = self.tmp / "dest"

    def selection(self) -> install.Selection:
        return install.Selection([self.source], [])

    def test_installs_new_skill_without_junk_files(self) -> None:
        steps = install.plan(self.selection(), self.skills_dir, None, force=False)
        self.assertEqual([s.action for s in steps], ["install"])
        install.apply(steps)
        self.assertEqual((self.skills_dir / "demo" / "SKILL.md").read_text(), "new")
        self.assertFalse((self.skills_dir / "demo" / ".DS_Store").exists())

    def test_existing_skill_is_skipped_without_force(self) -> None:
        (self.skills_dir / "demo").mkdir(parents=True)
        (self.skills_dir / "demo" / "SKILL.md").write_text("mine")
        steps = install.plan(self.selection(), self.skills_dir, None, force=False)
        install.apply(steps)
        self.assertEqual(steps[0].action, "skip")
        self.assertEqual((self.skills_dir / "demo" / "SKILL.md").read_text(), "mine")

    def test_force_replaces_a_symlink_but_keeps_its_target(self) -> None:
        own = self.tmp / "own-copy"
        own.mkdir()
        (own / "SKILL.md").write_text("mine")
        self.skills_dir.mkdir()
        (self.skills_dir / "demo").symlink_to(own)
        steps = install.plan(self.selection(), self.skills_dir, None, force=True)
        install.apply(steps)
        self.assertEqual(steps[0].action, "replace")
        self.assertFalse((self.skills_dir / "demo").is_symlink())
        self.assertEqual((self.skills_dir / "demo" / "SKILL.md").read_text(), "new")
        self.assertEqual((own / "SKILL.md").read_text(), "mine")


if __name__ == "__main__":
    unittest.main()
