---
name: pipeline-motion
description: Stage 3 of the frontend pipeline. Adds micro-interactions and transitions that explain change, using emil-design-eng on the web or animate-expo on React Native and Expo, within the motion rules in the project's DESIGN.md. Use when the pipeline-lead agent reaches motion, or when someone wants Emil Kowalski's motion skills applied without breaking an existing design system.
---

# Pipeline: motion

**Outcome:** every animation has a purpose, matches the `DESIGN.md` motion
tokens, can be interrupted and has a reduced-motion path. Every change is
listed in a Before/After/Why table.

## 1. Check the slot

If the `DESIGN.md` **Pipeline slots** table names a skill for *Motion*, load
it first. Its values win; this helper adds only the decision framework.

## 2. Pick the borrowed skill

| Platform | Skill | Narrower helpers when the case fits |
|---|---|---|
| Web | **emil-design-eng** | `animate` (one animation from scratch), `choreograph` (several elements), `gestures` (drag, swipe, sheets), `animation-performance` (jank) |
| React Native / Expo | **animate-expo** | `gestures` for the interaction model |

Skip emil-design-eng's greeting ("I'm ready to help…") and go straight to
the work. If neither is installed, use the `DESIGN.md` motion section and the
rules below.

## 3. Decide, then build

For each candidate animation, in this order:

1. **Should it animate at all?** Anything triggered from the keyboard or many
   times a minute, or that only decorates, doesn't. `remove-animations` helps
   cut.
2. **What does it explain?** Entering, leaving, a state change, the cause of
   something, or feedback. If you can't say, cut it.
3. **Values:** use `DESIGN.md` motion tokens first. Without tokens, use
   Emil's defaults: ease-out for entering, a press scale of 0.95–0.98,
   200–300 ms for UI, never `ease-in` on UI and never `scale(0)`.
4. **Springs vs curves:** if `DESIGN.md` prefers springs, use them for state
   changes and presses, and curves only for plain CSS transitions.
5. **Properties:** transform and opacity. Anything else needs a reason.
6. **Interruptible:** a tap mid-animation must retarget, not queue.
7. **Reduced motion:** a gentler fade, never no feedback at all.
8. **Native:** run on the UI thread (Reanimated worklets), and add a light
   haptic on presses that commit something, if `DESIGN.md` allows haptics.

## 4. Gate (optional)

If the motion changes how the product feels (new springs, a hero entrance,
choreography), return `GATE 3: keep these?` with the table. Small press and
hover states don't need a gate.

## Report

A single table:

| Before | After | Why |
|---|---|---|

Then the reduced-motion handling and any animation you removed.
