---
description: MANDATORY TRIGGER - activate whenever the prompt contains: animated background, mesh gradient, aurora background, gradient background, shader background, particle background, constellation background, animated gradient. This skill should be used when the user asks to "add an animated background", "build a mesh/gradient background", "make an aurora/shader background", "add constellation/particle background", "animated hero background", o...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Motion Background - Cursor Rule

**Skill:** `motion-background` · **Layer:** motion · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: animated background, mesh gradient, aurora background, gradient background, shader background, particle background, constellation background, animated gradient.

**Full skill:** `skills/motion-background/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "add an animated background", "build a mesh/gradient background", "make an aurora/shader background", "add constellation/particle background", "animated hero background", or "a subtle looping background behind content". Covers CSS mesh gradients, GLSL shader gradients (Three.js), canvas particle constellations, seamless loops, and reduced-motion/performance handling — fully self-contained. TRIGGER ON - animated background, mesh gradient, aurora background, gradient background, shader background, particle background, constellation background, animated gradient.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Hero/landing background that subtly moves; section ambience.
- Login/splash/empty-state living backdrops.
- A gradient, mesh, aurora, shader, or particle/constellation field behind text or UI.
- Subtle: low contrast versus content, slow motion (long periods, 8–30s loops), nothing that competes with text.
- Readable: keep contrast for foreground text; add a scrim (linear-gradient overlay or backdrop) if needed.
- Seamless loop: drive motion with periodic functions so time wraps with no visible jump (see below).

## Install

Copy this file to `.cursor/rules/motion-background.mdc`, or place this skill folder in `~/.cursor/skills/motion-background/`.

