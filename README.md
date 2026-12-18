# skills4u

Claude Code skills and agents for jobs that usually get rushed:
**documenting a project properly**, **designing UI that doesn't look like a
template**, **front ends from brand to ship**, and **keeping your docs and agent setup healthy** as they grow.
They're general-purpose: drop them into any project, web or mobile.

| Plugin | What you get | Use it for |
|---|---|---|
| [`project-documentation`](project-documentation/) | Skill: `project-documentation` | "Document this project", "write a README", "a Word doc about the app for my lecturer or client" |
| [`ui-ux`](ui-ux/) | Skill: `ui-ux-design`. Agents: `ui-ux-designer`, `ui-ux-reviewer` | "Design the onboarding", "this looks generic", "pick our colours", "review this screen" |
| [`wiki-health`](wiki-health/) | Skill: `wiki-health` | "Audit my vault", "which notes are too long?", "find broken links", "is my CLAUDE.md too big?" |
| [`frontend-pipeline`](frontend-pipeline/) | Agent: `pipeline-lead`. Skills: four `pipeline-*` stages | "Run the full frontend pipeline", "brand to build", "redesign everything" |
| [`inventory-auditor`](inventory-auditor/) | Skill: `inventory-auditor` | "Audit my skills", "which skills overlap?", "what am I never using?", "should I merge these two?" |

## Install

### Everything at once, or just what you need

**Ask your agent.** Paste this into Claude Code, Codex or Gemini CLI. It lists
what's available, asks what you want, shows the plan and installs it:

```text
Install skills from https://github.com/Wilch-Kelvin/skills4u for me.
1. Run: curl -fsSL https://raw.githubusercontent.com/Wilch-Kelvin/skills4u/main/install.py | python3 - --list
2. Show me the list. Ask whether I want all of it or only some (plugin or skill
   names), and whether it's for every project (--scope user) or only this one
   (--scope project).
3. Run the same command without --list, adding my names (none means all),
   --agent set to the tool you are (claude, codex or gemini), and my --scope.
   Run it with --dry-run first, show me the plan, then run it for real.
4. Tell me what was installed or skipped, and to start a new session.
```

**Or run the installer yourself** (Python 3.9+, nothing else to install):

```bash
curl -fsSL https://raw.githubusercontent.com/Wilch-Kelvin/skills4u/main/install.py | python3 -                    # everything, Claude Code
curl -fsSL https://raw.githubusercontent.com/Wilch-Kelvin/skills4u/main/install.py | python3 - --agent codex      # everything, Codex
curl -fsSL https://raw.githubusercontent.com/Wilch-Kelvin/skills4u/main/install.py | python3 - ui-ux wiki-health  # only these
```

From a clone it's `python3 install.py`, with the same options. Names can be
plugins (`ui-ux` also brings its agents) or single skills (`pipeline-motion`).
Repeat `--agent` to install for several tools, add `--scope project` for the
current folder only, `--dry-run` to preview and `--list` to see every name.
Folders that already exist are skipped unless you pass `--force`.

**Or every plugin through Claude Code's CLI:**

```bash
claude plugin marketplace add Wilch-Kelvin/skills4u
for p in project-documentation ui-ux wiki-health inventory-auditor frontend-pipeline; do claude plugin install "$p@kelvin-skills"; done
```

### As a Claude Code plugin (recommended)

In Claude Code, add this repo as a plugin marketplace, then install what you
want:

```text
/plugin marketplace add Wilch-Kelvin/skills4u
```

```text
/plugin install project-documentation@kelvin-skills
```

```text
/plugin install ui-ux@kelvin-skills
```

```text
/plugin install wiki-health@kelvin-skills
```

```text
/plugin install inventory-auditor@kelvin-skills
```

```text
/plugin install frontend-pipeline@kelvin-skills
```

Plugin skills are namespaced, so they may appear as
`project-documentation:project-documentation` and `ui-ux:ui-ux-design`.

### By hand

Clone the repo, then copy the folders you want into your user folder (all
projects) or a project's `.claude/` folder (that project only):

```bash
git clone https://github.com/Wilch-Kelvin/skills4u.git
```

```bash
cp -R skills4u/project-documentation/skills/project-documentation ~/.claude/skills/
```

```bash
cp -R skills4u/ui-ux/skills/ui-ux-design ~/.claude/skills/ && cp skills4u/ui-ux/agents/*.md ~/.claude/agents/
```

```bash
cp -R skills4u/wiki-health/skills/wiki-health skills4u/inventory-auditor/skills/inventory-auditor ~/.claude/skills/
```

```bash
cp -R skills4u/frontend-pipeline/skills/* ~/.claude/skills/ && cp skills4u/frontend-pipeline/agents/*.md ~/.claude/agents/
```

The skills use the open `SKILL.md` format, so other tools that read Agent
Skills can load them too. The three agents are Claude Code subagent files.

### Codex

Copy the complete skill folders into the shared user skills directory. To
install them for one project instead, use that project's `.agents/skills/`
directory. Start a new Codex session after installing.

```bash
mkdir -p ~/.agents/skills
cp -R skills4u/project-documentation/skills/project-documentation ~/.agents/skills/
cp -R skills4u/ui-ux/skills/ui-ux-design ~/.agents/skills/
cp -R skills4u/wiki-health/skills/wiki-health ~/.agents/skills/
cp -R skills4u/inventory-auditor/skills/inventory-auditor ~/.agents/skills/
cp -R skills4u/frontend-pipeline/skills/* ~/.agents/skills/
```

Each skill folder includes `agents/openai.yaml`, so Codex shows it with a
display name, a short description and a starter prompt (`$skill-name`).
Claude Code and Gemini CLI ignore that file, so one `SKILL.md` serves all three.

`inventory-auditor` can inventory Codex skills, but its usage counts come from
Claude Code transcripts and do not measure Codex usage.

### Gemini CLI

Install each skill from this repository. Use `--scope user` for all projects,
or change it to `--scope workspace` to install in the current project.

```bash
gemini skills install https://github.com/Wilch-Kelvin/skills4u.git --path project-documentation/skills/project-documentation --scope user
gemini skills install https://github.com/Wilch-Kelvin/skills4u.git --path ui-ux/skills/ui-ux-design --scope user
gemini skills install https://github.com/Wilch-Kelvin/skills4u.git --path wiki-health/skills/wiki-health --scope user
gemini skills install https://github.com/Wilch-Kelvin/skills4u.git --path inventory-auditor/skills/inventory-auditor --scope user
for s in identity build motion review; do gemini skills install https://github.com/Wilch-Kelvin/skills4u.git --path frontend-pipeline/skills/pipeline-$s --scope user; done
```

Gemini CLI can use `inventory-auditor` to inventory skills, but its usage
counts come from Claude Code transcripts and do not measure Gemini usage. The
`ui-ux-designer`, `ui-ux-reviewer` and `pipeline-lead` files are Claude Code
agents, so these commands install the skills only.

## What each one does

### project-documentation

Writes two files into the project's `docs/` folder:

- `<Project>-Documentation.docx`: a full, professionally styled Word document
  (cover, contents, architecture, data, key flows, security, setup, testing,
  release, design, decisions, roadmap), with diagrams where they help.
- `README.md`: a GitHub-ready summary that links to the Word document.

It reads the repo first and never invents commands, env vars, features or
authors. It runs safe setup and test commands, renders every page of the Word
file to check the layout, and reports what it verified and what it couldn't.

Works best with a `.docx` skill installed (such as Anthropic's `docx` skill);
otherwise it falls back to `python-docx` or the `docx` npm package.

### ui-ux-design (skill)

A design rulebook the agent follows on every UI task:

1. **Find the project's design system first** (`DESIGN.md`,
   `design-system/MASTER.md`, token files, existing screens) and follow it.
2. **No system yet?** Propose three distinct directions (style family, brand
   colour, type pairing, signature detail), let you pick, and write
   `DESIGN.md` so every later session stays consistent.
3. **Build with tokens**, in light and dark, with every state (loading,
   empty, error, success).
4. **Check** with a priority-ranked checklist: accessibility, touch, layout,
   navigation, forms, type and colour, motion, performance, consistency,
   charts.
5. **Anti-generic pass:** name the template smells and give each screen at
   least one signature detail.

Includes a WCAG contrast checker (`scripts/contrast.py`), a palette preview
page, a `DESIGN.md` template, and notes for Next.js, React Native, SwiftUI and
Jetpack Compose.

### ui-ux-designer and ui-ux-reviewer (agents)

- **`ui-ux-designer`** plans the flow and mocks up screens (HTML, Figma when
  connected, or code), mobile first, light and dark.
- **`ui-ux-reviewer`** independently tests a running app, URL, mockup or
  screenshots. It can't edit your code, and it returns a scored report (Flow,
  Accessibility, Design-system fit, Distinctiveness) with findings ranked
  Blocker → Major → Minor → Polish, each with a concrete fix.

They work well as a loop: design, review, apply the top fixes, review again.

Optional extras the agents use when present: the Figma MCP server, a browser
tool for screenshots, and the iOS Simulator or Android emulator tools.

### frontend-pipeline

The `pipeline-lead` agent takes a front end from brand to ship-ready:
identity (`brandkit` / `extract-design`), build (`image-to-code`), motion
(`emil-design-eng` / `animate-expo`) and review (`web-design-guidelines`),
stopping at each decision for you. Your `DESIGN.md`
wins every conflict, and its **Pipeline slots** table swaps in your own skills. Details: [its README](frontend-pipeline/README.md).

### wiki-health

Keeps a Markdown wiki, Obsidian vault or docs folder small and connected,
without reading it all into context. A bundled script does the measuring;
the agent turns its report into a plan:

1. **Measure** every Markdown file against a size budget. Agent context files
   get tighter ones because they're loaded often: `CLAUDE.md`, `AGENTS.md` and
   `GEMINI.md` 8 KB, `SKILL.md` 20 KB, subagent files 12 KB, everything else
   300 lines / 12 KB.
2. **Follow every link**: wikilinks (`[[Note]]`, `[[Note#Heading]]`),
   Markdown links and `#heading` anchors, with a close-match suggestion for
   each broken one. Finds notes nothing links to and names the hub that
   should link them.
3. **Plan the fixes** as a numbered checklist, most valuable first: archive
   long logs word for word, split big notes at their headings, trim agent
   context files, move `SKILL.md` detail into `references/`, link orphans and
   correct broken links.
4. **Wait for approval**, apply only the steps you pick, never delete a note,
   and show the before and after summary.

Add a `.wiki-health.json` to the folder to set your own budgets by path or by
frontmatter `type:` (for example `hub`, `log`), and to name your inbox,
template and ignored folders. The format is in
[`references/config.md`](wiki-health/skills/wiki-health/references/config.md).

Includes `scripts/audit_wiki.py` (standard-library Python 3.9+, JSON or
`--text` output, `--strict` for CI) and its unit tests.

### inventory-auditor

Audits the skills, subagents and hooks your agent loads, because every
description costs context on every turn and overlapping ones send requests to
the wrong place. Read first, propose second:

1. **Measure** with a bundled script: every skill and agent in `.claude/`,
   `.agents/skills` and `~/.claude/`, plus any plugin folder you pass with
   `--extra`. For each one it reports the description bytes loaded every turn,
   the body size against a budget (`SKILL.md` 20 KB, agents 12 KB), and real
   use counts from Claude Code session transcripts, with their date range.
2. **Flag** duplicate names (the same skill twice for one agent, so either may
   load), copies for different agents that have drifted, missing or overlong
   descriptions, and hook events in use.
3. **Test overlap** by writing should-route and near-miss phrases for each
   similar pair. Similar wording alone never counts as a duplicate.
4. **Propose** one verdict per item (keep, refactor, merge, defer or retire),
   each backed by a number or a trigger result, plus the bytes each change
   saves. It never retires something just for zero uses, and it changes
   nothing until you approve.

Outputs `inventory.json` (schema in
[`references/schema.md`](inventory-auditor/skills/inventory-auditor/references/schema.md))
and `inventory-report.md`. Includes `scripts/inventory.py` (standard-library
Python 3.9+) and its unit tests. Usage counts need Claude Code transcripts;
without them it says usage is unknown rather than zero.

## Repo layout

```text
.claude-plugin/marketplace.json     lists every plugin
install.py                          installs all or some skills (tests in tests/)
project-documentation/
  .claude-plugin/plugin.json
  skills/project-documentation/     SKILL.md, agents/openai.yaml, references/, evals/
ui-ux/
  .claude-plugin/plugin.json
  skills/ui-ux-design/              SKILL.md, references/, scripts/, assets/, evals/
  agents/                           ui-ux-designer.md, ui-ux-reviewer.md
wiki-health/
  .claude-plugin/plugin.json
  skills/wiki-health/               SKILL.md, scripts/ (audit + tests), references/, evals/
inventory-auditor/
  .claude-plugin/plugin.json
  skills/inventory-auditor/         SKILL.md, scripts/ (inventory + tests), references/, evals/
frontend-pipeline/
  .claude-plugin/plugin.json, README.md, agents/pipeline-lead.md
  skills/pipeline-{identity,build,motion,review}/  SKILL.md, evals/ (identity: scripts/, assets/)
```

Every skill also has `agents/openai.yaml`, its Codex app metadata. Each skill
has an `evals/evals.json` with example prompts and the expected behaviour, so
you can test it after changing it. The two audit scripts are
standard-library Python 3.9+ with unit tests:

```bash
python3 -m unittest discover -s wiki-health/skills/wiki-health/scripts
```

```bash
python3 -m unittest discover -s inventory-auditor/skills/inventory-auditor/scripts
```

The installer has its own tests:

```bash
python3 -m unittest discover -s tests
```

## Contributing

Issues and pull requests are welcome. Keep each `SKILL.md` short and put
detail in `references/`; when you change a skill's behaviour, update its evals.

## Credits

Created by Kelvin Wilch. The design checklist draws on WCAG 2.2, Apple's Human
Interface Guidelines and Material Design 3. Its priority-ranked structure and
the `DESIGN.md` / `design-system/` pattern were inspired by the open-source
UI UX Pro Max skill. Third-party skills that `frontend-pipeline` uses are
credited in [its README](frontend-pipeline/README.md#credits).

## Licence

[MIT](LICENSE)
