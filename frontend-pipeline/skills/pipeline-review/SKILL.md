---
name: pipeline-review
description: Stage 4 of the frontend pipeline. A pre-ship UX and accessibility pass, using web-design-guidelines on web UI files plus the DESIGN.md checklist, with a native fallback for React Native, SwiftUI or Compose. It fixes findings and runs the review again until it's clean. Use when the pipeline-lead agent reaches review, or before shipping UI the pipeline built.
---

# Pipeline: review

**Outcome:** a second review with no findings left, or a short list the user
has accepted with a reason for each.

## 1. Check the slot

If the `DESIGN.md` **Pipeline slots** table names a skill for *Review*, run
it as well as (not instead of) the accessibility checks below.

## 2. Run the right review

| Platform | Review |
|---|---|
| Web | **web-design-guidelines** on every UI file changed in this run. Its rules are bundled with it, so fetch nothing. Report in its `file:line` format |
| Native | web-design-guidelines doesn't apply. Check the same areas by hand: labels on icon buttons, focus and reading order, Dynamic Type or font scaling, 44 pt touch targets, safe areas, reduced motion, contrast |

Then, on every platform:

- **The `DESIGN.md` checklist:** tokens only (no raw hex in changed files),
  radii and spacing on the scale, the signature details present, light and
  dark both correct.
- **Contrast:** run `pipeline-identity`'s `scripts/contrast.py` on any text
  pair added since stage 1.
- **States:** loading, empty, error and success exist for every screen
  built.
- **Optional:** run `break-ui` with worst-case data on anything that shows
  user content (long names, empty lists, huge numbers, non-Latin text).

Fallback if web-design-guidelines isn't installed: run the native checklist
above on web too, adding keyboard focus states and visible focus rings.

## 3. Fix and repeat

Fix each finding, or give a one-line reason for leaving it. Run the review
again on the same files. Stop after the second run: if anything is left,
return `GATE 4: accept these leftovers?` with the list.

## Report

| Finding | File:line | Fixed? | Note |
|---|---|---|---|

Then the counts for the first and second runs, and anything you couldn't
check (no browser, no simulator).
