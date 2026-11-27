# frontend-pipeline

Part of [skills4u](../README.md). Install with
`/plugin install frontend-pipeline@kelvin-skills`.

Chains popular third-party design skills into one run, **without letting them
overrule your design system**. The `pipeline-lead` agent works in four
stages, one helper skill each, and stops at every decision for you:

| Stage | Helper | Borrows | You decide |
|---|---|---|---|
| 1 Identity | `pipeline-identity` | `brandkit` (new brand) or `extract-design` (your existing site) | Pick one of three token sets, contrast-checked |
| 2 Build | `pipeline-build` | `image-to-code` (how to read a reference) | Approve screenshots: small phone and desktop, light and dark |
| 3 Motion | `pipeline-motion` | `emil-design-eng` (web) or `animate-expo` (Expo) | Keep or drop the Before/After changes |
| 4 Review | `pipeline-review` | `web-design-guidelines` (web) | Accept any findings left after the second run |

Who wins a conflict: your project's `CLAUDE.md`, then its `DESIGN.md`, then
these helpers, then the borrowed skills. Each helper lists the borrowed
rules it overrides. For example, image-to-code's random theme engine gives way
to your direction, its laptop-first hero gives way to mobile first, and no
image is ever claimed when no image generator is connected.

**Bring your own skills.** `DESIGN.md` (template in
[`skills/pipeline-identity/assets/`](skills/pipeline-identity/assets/DESIGN.template.md)) ends with a blank **Pipeline slots** table.
Name your own brand, UI, motion, review or test skill for a stage, and the
pipeline uses it there instead of the default.

The borrowed skills aren't bundled. Install the ones you want; any that are
missing get a named fallback:

```bash
npx skills add Leonxlnx/imagegen-skills -s brandkit
npx skills add Leonxlnx/imagegen-skills -s image-to-code
npx skills add manavarya09/design-extract -s extract-design
npx skills add emilkowalski/skills
npx skills add vercel-labs/agent-skills -s web-design-guidelines
```

Includes a WCAG contrast checker (`skills/pipeline-identity/scripts/contrast.py`)
with unit tests:

```bash
python3 -m unittest discover -s skills/pipeline-identity/scripts
```

## Credits

Created by Kelvin Wilch. Orchestrates, but doesn't include, skills by Emil
Kowalski (`emilkowalski/skills`), Vercel (`vercel-labs/agent-skills`), Leonxlnx
(`imagegen-skills`) and manavarya09 (`design-extract`). Install them from their
own repositories under their own licences. MIT, like the rest of
[skills4u](../LICENSE).
