#!/usr/bin/env python3
"""Install the skills4u skills (and agents) in one go.

Why this exists: installing each skill by hand means one command per folder
per tool. This script installs all of them, or just the ones you name, for
Claude Code, Codex or Gemini CLI.

    python3 install.py --list                     # what's available
    python3 install.py                            # everything, Claude Code, all projects
    python3 install.py ui-ux wiki-health          # only these (plugin or skill names)
    python3 install.py --agent codex              # everything, for Codex
    python3 install.py --agent claude --agent codex --scope project
    python3 install.py --dry-run                  # show the plan, change nothing

Without a clone:

    curl -fsSL https://raw.githubusercontent.com/Wilch-Kelvin/skills4u/main/install.py | python3 - --agent codex

Existing folders with the same name are skipped; pass --force to replace them
(a symlink is removed, never the folder it points to). Standard library only,
Python 3.9+.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

REPO_URL = "https://github.com/Wilch-Kelvin/skills4u.git"
AGENTS = ("claude", "codex", "gemini")
IGNORED = shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc")


@dataclass(frozen=True)
class Plugin:
    name: str
    description: str
    skills: tuple[Path, ...]  # skill folders (each holds a SKILL.md)
    agents: tuple[Path, ...] = ()  # Claude Code subagent files


@dataclass(frozen=True)
class Step:
    """One thing to put in place: copy `source` to `target`."""

    source: Path
    target: Path
    action: str  # "install", "replace" or "skip"


@dataclass
class Selection:
    skills: list[Path] = field(default_factory=list)
    agents: list[Path] = field(default_factory=list)


def discover(repo: Path) -> list[Plugin]:
    """Read the marketplace manifest and find each plugin's skills and agents."""
    manifest = json.loads((repo / ".claude-plugin" / "marketplace.json").read_text())
    plugins = []
    for entry in manifest["plugins"]:
        root = (repo / entry["source"]).resolve()
        skills = tuple(sorted(p.parent for p in root.glob("skills/*/SKILL.md")))
        agents = tuple(sorted(root.glob("agents/*.md")))
        plugins.append(Plugin(entry["name"], entry.get("description", ""), skills, agents))
    return plugins


def select(plugins: list[Plugin], names: list[str]) -> Selection:
    """Turn plugin or skill names into folders; no names means everything."""
    chosen = Selection()

    def add(skills: tuple[Path, ...], agents: tuple[Path, ...]) -> None:
        chosen.skills.extend(s for s in skills if s not in chosen.skills)
        chosen.agents.extend(a for a in agents if a not in chosen.agents)

    if not names:
        for plugin in plugins:
            add(plugin.skills, plugin.agents)
        return chosen
    by_plugin = {p.name: p for p in plugins}
    by_skill = {s.name: s for p in plugins for s in p.skills}
    unknown = [n for n in names if n not in by_plugin and n not in by_skill]
    if unknown:
        known = ", ".join(sorted(set(by_plugin) | set(by_skill)))
        raise ValueError(f"unknown name(s): {', '.join(unknown)}. Choose from: {known}")
    for name in names:
        if name in by_plugin:  # a plugin name brings its agents too
            add(by_plugin[name].skills, by_plugin[name].agents)
        else:
            add((by_skill[name],), ())
    return chosen


def destinations(agent: str, scope: str, home: Path, cwd: Path) -> tuple[Path, Path | None]:
    """Where an agent reads skills (and subagents) from, for user or project scope."""
    base = home if scope == "user" else cwd
    if agent == "claude":
        return base / ".claude" / "skills", base / ".claude" / "agents"
    if agent == "codex":
        # Codex reads ~/.agents/skills (user) and <repo>/.agents/skills (project).
        # It has no Claude-style subagent files, so agents are not copied.
        return base / ".agents" / "skills", None
    raise ValueError(f"no copy destination for {agent}")


def plan(selection: Selection, skills_dir: Path, agents_dir: Path | None, force: bool) -> list[Step]:
    """Decide what to copy where, without touching the disk."""
    pairs = [(s, skills_dir / s.name) for s in selection.skills]
    if agents_dir is not None:
        pairs += [(a, agents_dir / a.name) for a in selection.agents]
    steps = []
    for source, target in pairs:
        exists = target.exists() or target.is_symlink()
        action = "install" if not exists else ("replace" if force else "skip")
        steps.append(Step(source, target, action))
    return steps


def apply(steps: list[Step]) -> None:
    """Carry out a plan. Replacing a symlink removes the link, not its target."""
    for step in steps:
        if step.action == "skip":
            continue
        if step.action == "replace":
            if step.target.is_symlink() or step.target.is_file():
                step.target.unlink()
            else:
                shutil.rmtree(step.target)
        step.target.parent.mkdir(parents=True, exist_ok=True)
        if step.source.is_dir():
            shutil.copytree(step.source, step.target, ignore=IGNORED)
        else:
            shutil.copy2(step.source, step.target)


def gemini_commands(repo: Path, selection: Selection, scope: str) -> list[list[str]]:
    """Gemini CLI installs skills itself, from the public repo."""
    gemini_scope = "user" if scope == "user" else "workspace"
    return [
        ["gemini", "skills", "install", REPO_URL,
         "--path", skill.relative_to(repo).as_posix(), "--scope", gemini_scope]
        for skill in selection.skills
    ]


def locate_repo(tmp: Path) -> Path:
    """Use the folder this script sits in, or clone the repo when run from a pipe."""
    here = Path(globals().get("__file__", "")).resolve().parent
    if (here / ".claude-plugin" / "marketplace.json").is_file():
        return here
    target = tmp / "skills4u"
    subprocess.run(["git", "clone", "--depth", "1", "--quiet", REPO_URL, str(target)], check=True)
    return target


def describe(plugins: list[Plugin]) -> str:
    lines = []
    for p in plugins:
        lines.append(f"{p.name}: {p.description}")
        lines.extend(f"  skill  {s.name}" for s in p.skills)
        lines.extend(f"  agent  {a.stem} (Claude Code only)" for a in p.agents)
    return "\n".join(lines)


def parse(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Install skills4u skills and agents.")
    parser.add_argument("names", nargs="*", help="plugin or skill names; none means all")
    parser.add_argument("--agent", action="append", choices=AGENTS,
                        help="tool to install for (repeat for several; default: claude)")
    parser.add_argument("--scope", choices=("user", "project"), default="user",
                        help="user = every project (default); project = this folder only")
    parser.add_argument("--force", action="store_true", help="replace folders that already exist")
    parser.add_argument("--dry-run", action="store_true", help="print the plan and change nothing")
    parser.add_argument("--list", action="store_true", help="list plugins, skills and agents")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse(argv)
    with tempfile.TemporaryDirectory() as tmp:
        repo = locate_repo(Path(tmp))
        plugins = discover(repo)
        if args.list:
            print(describe(plugins))
            return 0
        try:
            selection = select(plugins, args.names)
        except ValueError as error:
            print(error, file=sys.stderr)
            return 2
        skipped = 0
        for agent in args.agent or ["claude"]:
            print(f"== {agent} ({args.scope})")
            if agent == "gemini":
                for command in gemini_commands(repo, selection, args.scope):
                    print("  run", " ".join(command))
                    if not args.dry_run:
                        subprocess.run(command, check=True)
                continue
            skills_dir, agents_dir = destinations(agent, args.scope, Path.home(), Path.cwd())
            steps = plan(selection, skills_dir, agents_dir, args.force)
            for step in steps:
                print(f"  {step.action:<7} {step.target}")
            skipped += sum(s.action == "skip" for s in steps)
            if not args.dry_run:
                apply(steps)
        if skipped:
            print(f"{skipped} already installed and skipped; add --force to replace them.")
        print("Dry run: nothing changed." if args.dry_run else
              "Done. Start a new session so the agent loads the new skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
