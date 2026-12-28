---
description: MANDATORY TRIGGER - activate whenever the prompt contains: motion graphics, motion graphic, motion design, motion identity, animated graphics, kinetic graphics, title sequence, title card, explainer animation, brand film, motion system, storyboard, storyboard animation, 2d animation. Motion graphics direction and production for UI, web and video-adjacent work — concept, storyboard, kinetic typography, timing, easing, transitions, 2D/3D/WebGL, motion identity, sound sync, export and reduced-motion fal...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Motion Graphics - Cursor Rule

**Skill:** `motion-graphics` · **Layer:** motion · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: motion graphics, motion graphic, motion design, motion identity, animated graphics, kinetic graphics, title sequence, title card, explainer animation, brand film, motion system, storyboard, storyboard animation, 2d animation.

**Full skill:** `skills/motion-graphics/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Motion graphics direction and production for UI, web and video-adjacent work — concept, storyboard, kinetic typography, timing, easing, transitions, 2D/3D/WebGL, motion identity, sound sync, export and reduced-motion fallback. Activate on motion graphics, motion design, animated graphics, kinetic type, explainer motion, title cards, brand motion, logo reveal, transitions, animated hero and any prompt that says motion or animation without naming a specific library. TRIGGER ON - motion graphics, motion graphic, motion design, motion identity, animated graphics, kinetic graphics, title sequence, title card, explainer animation, brand film, motion system, storyboard, storyboard animation, 2d ani...

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Message / emotion: one sentence the viewer should remember.
- Format: web hero / component / title sequence / social clip / product film / interactive scene; aspect ratios and durations.
- Audience and context: muted or sound-on; bright or dark; mobile-first?
- Deliverable: HTML/CSS/JS component, MP4/WebM, GIF, Lottie or canvas scene; sizes and frame caps.
- Constraints: brand assets, fonts, palette, motion identity, accessibility, performance.
- Timing: micro 120–220ms, UI transition 220–400ms, hero/graphic beat 600–1000ms; never animate everything at once.

## Install

Copy this file to `.cursor/rules/motion-graphics.mdc`, or place this skill folder in `~/.cursor/skills/motion-graphics/`.

