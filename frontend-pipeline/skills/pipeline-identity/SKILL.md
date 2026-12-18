---
name: pipeline-identity
description: Stage 1 of the frontend pipeline. Turns a brandkit board or brief, extracted site tokens, or the user's own brand into a checked token set written to DESIGN.md, then asks the user to pick. Use when the pipeline-lead agent reaches identity, or when someone wants brandkit or extract-design output turned into usable, contrast-checked design tokens.
---

# Pipeline: identity

**Outcome:** a brand the user picked, written as light and dark tokens in
`DESIGN.md`, with every text pair contrast-checked.

## 1. Check the slot

If `DESIGN.md` has a **Pipeline slots** table naming a skill for *Identity*,
run that skill instead and stop here. Otherwise continue.

## 2. Pick one source

| Situation | Source | Fallback if not installed |
|---|---|---|
| New brand | **brandkit** for strategy: core metaphor, logo concept, type character, mood. With an image generator, save the board to `docs/brand/`. Without one, write the nine panels as a brief in `docs/brand/brandkit.md` and say no image was made | A one-paragraph brand idea: metaphor, mood words, type character |
| Existing site the user owns | **extract-design** (`npx designlang <url>`), output kept in `docs/brand/extract/` | Read the site's CSS custom properties in a browser, or ask for the tokens |
| Brand already decided | The user's values | none needed |

**Someone else's site** is mood input only: rhythm, type *character*,
density. Never copy another company's brand colours, logo or copy.

## 3. Three directions, one token set each

The source gives you at most one direction; add two more that are clearly
different. For each, fill this token set (same names as `DESIGN.md`):

`brand`, `brand-strong`, `brand-soft`, `on-brand`, `canvas`, `surface`,
`surface-raised`, `hairline`, `ink`, `ink-muted`, `success`, `warning`,
`danger`, each with a light and a dark value.

- Choose `on-brand` by contrast, not habit. Bright yellows and limes need
  dark text.
- Respect colours the project says are taken by sibling products.
- brandkit's dark, cinematic boards are mood. Ship both themes unless
  `DESIGN.md` says dark only.

## 4. Measure contrast

Never eyeball it. Run the bundled checker on every pair that carries text:

```bash
python3 <this-skill-dir>/scripts/contrast.py "#7C3AED:#FFFFFF" "#F5F5F7:#000000"
```

Body text needs 4.5:1, large text and UI 3.0:1. If `brand` / `on-brand`
fails, change the lightness before dropping the saturation.

## 5. Gate

Show the three directions as a table (name, hex, one-line reason, contrast
results). If you can render HTML, add a quick swatch page in
`docs/brand/`. Then return `GATE 1: which direction?`. Wait for the answer
before writing anything else.

## 6. Write it down

After the pick:

- Create `DESIGN.md` from `assets/DESIGN.template.md` if it doesn't exist,
  and fill in Colour, Type and the contrast line. Leave sections you can't
  fill yet as `<to decide>`, not invented.
- Write the tokens where the stack expects them: CSS custom properties
  (`:root` plus a dark-mode block), a `tokens.ts` theme object, or the
  platform's colour assets. Components read tokens, never raw hex.
- Leave the **Pipeline slots** table blank unless the user names their own
  skills.

## Report

The direction chosen, the files written, the contrast results, and the
source used (or the fallback, and why).
