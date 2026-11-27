---
name: pipeline-build
description: Stage 2 of the frontend pipeline. Builds screens from visual references (mockups, Figma, a brandkit board or generated section images) using image-to-code's reading and extraction rules, but snaps every value to the project's DESIGN.md tokens and builds mobile first with every state. Use when the pipeline-lead agent reaches the build stage, or when someone wants image-to-code output kept inside an existing design system.
---

# Pipeline: build

**Outcome:** screens that match the reference's layout and hierarchy, built
only from the project's tokens and components, in every state, mobile first.

## 1. Check the slot

If the `DESIGN.md` **Pipeline slots** table names a skill for *Build* (a
house UI skill, say), load it. It owns tokens, components and states, and
this helper only adds the reference reading in step 3.

## 2. Choose the reference

Best first. Say which one you used:

1. The user's own mockups or Figma frames.
2. The brandkit board from stage 1.
3. Section images generated the image-to-code way (one large, readable image
   per section), **only if an image generator is available**.
4. A quick HTML or text outline of the screen's hierarchy.

## 3. Read the reference with image-to-code

Load **image-to-code** and use its analysis and extraction rules: text,
typography, spacing, buttons and components, colour, anti-drift, missing
details, and the anti-slop lists (nested cards, micro-UI clutter, crowded
first view).

Override these parts of it:

| image-to-code says | Do instead |
|---|---|
| Generate images first, always | Only with an image generator; otherwise use references 1, 2 or 4 |
| Pick a theme from its variation engine | Use the `DESIGN.md` direction; vary layout and imagery, not tokens |
| Design for a small laptop first view | Start at 360 px wide, then check the laptop first view |
| Match the image as closely as possible | Match the layout and hierarchy; snap every colour, size, radius and gap to the nearest token or spacing step |
| Codex-specific steps | Skip them; the reading rules work on any host |

Fallback if image-to-code isn't installed: write the screen's one job in a
line, outline the hierarchy (header → main content → primary action), and
build from that.

## 4. Build

- Reuse the project's components. If the same element comes up three times,
  make it a shared component instead of restyling it inline.
- Implement **loading, empty, error and success** states.
- Keep business logic out of UI components, in plain typed functions with
  tests.
- No raw hex in components. Check the changed files with
  `grep -nE "#[0-9a-fA-F]{3,8}\b"`.
- Touch targets at least 44 px; the primary action within thumb reach on
  mobile.

## 5. Gate

Take screenshots at about 360 px and desktop width, in light and dark, if a
browser, simulator or emulator is available (say so if not). Return
`GATE 2: do these screens look right?` with the paths.

## Report

The reference used, the screens and components built, the states covered,
and any value you couldn't snap to a token (and the token you added for it).
