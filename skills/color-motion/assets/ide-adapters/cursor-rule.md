---
description: MANDATORY TRIGGER - activate whenever the prompt contains: color palette, colour palette, oklch, gradient, color grading, color interpolation, muddy gradient, gamma, palette design, color transition. This skill should be used when the user asks to "build a color palette for a motion piece", "make a gradient background", "animate a color transition", "interpolate colors smoothly", "fix muddy/gray gradients", "convert ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Color in Motion - Cursor Rule

**Skill:** `color-motion` · **Layer:** visual · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: color palette, colour palette, oklch, gradient, color grading, color interpolation, muddy gradient, gamma, palette design, color transition.

**Full skill:** `skills/color-motion/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "build a color palette for a motion piece", "make a gradient background", "animate a color transition", "interpolate colors smoothly", "fix muddy/gray gradients", "convert colors to OKLCH", "color-grade a video for mood", "fix washed-out After Effects renders", "gamma shift", "Rec.709 vs sRGB", "colors shifted after rendering", or "match preview to final video". Covers palette construction, gradients, perceptual interpolation (OKLCH/Lab), grading order, and video/render color management. TRIGGER ON - color palette, colour palette, oklch, gradient, color grading, color interpolation, muddy gradient, gamma, palette design, color transition.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Picking or pairing a palette for a motion or video piece.
- Building gradient backgrounds (mesh, noise, animated drift).
- Animating color transitions (button states, theme switch, loaders).
- Grading a video for mood, or fixing dull/gray gradient interpolation.
- Fixing washed-out, gamma-shifted, or platform-inconsistent After Effects renders, and choosing correct per-platform export/color tags.
- Mesh / multi-radial: stack several radial-gradients at different positions over a base color. Soft, organic, expensive-looking.

## Install

Copy this file to `.cursor/rules/color-motion.mdc`, or place this skill folder in `~/.cursor/skills/color-motion/`.

