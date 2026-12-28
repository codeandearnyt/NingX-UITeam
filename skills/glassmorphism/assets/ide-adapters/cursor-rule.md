---
description: MANDATORY TRIGGER - activate whenever the prompt contains: glassmorphism, glassmorphic, glass ui, glass-ui, glass card, glass panel, glass effect, frosted glass, liquid glass, apple glass, translucent ui, backdrop blur, backdrop-filter, glassmorphism website. This skill should be used when the user asks to "add a glassmorphism effect", "frosted glass UI", "Apple liquid glass style", "frosted blur card", "translucent glass panel animation", "make a frosted nav bar", "build a g...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Glassmorphism (Frosted & Liquid Glass) - Cursor Rule

**Skill:** `glassmorphism` · **Layer:** core · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: glassmorphism, glassmorphic, glass ui, glass-ui, glass card, glass panel, glass effect, frosted glass, liquid glass, apple glass, translucent ui, backdrop blur, backdrop-filter, glassmorphism website.

**Full skill:** `skills/glassmorphism/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "add a glassmorphism effect", "frosted glass UI", "Apple liquid glass style", "frosted blur card", "translucent glass panel animation", "make a frosted nav bar", "build a glass modal/dialog", "animate a glass card on hover", or "add a refracting liquid-glass hero". Covers frosted translucent panels with backdrop-filter blur, edge/specular highlights, SVG liquid-glass refraction, motion on hover/scroll/enter, and accessible reduced-transparency fallbacks. TRIGGER ON - glassmorphism, glassmorphic, glass ui, glass-ui, glass card, glass panel, glass effect, frosted glass, liquid glass, apple glass, translucent ui, backdrop blur, backdrop-filter, gl...

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Frosted cards, nav bars, sidebars, modals/dialogs, and toolbars over busy/photo backgrounds
- Login/hero panels and overlays that should feel layered above the page
- Apple-style "liquid glass" heroes: refracting, slowly churning surfaces with a specular sweep
- Hover/scroll/enter motion on glass — frost deepening, highlight brightening, the panel lifting
- Any place where content needs to read as floating glass while staying legible
- Frost — backdrop-filter: blur() plus saturate() to keep backdrop color vivid through the blur.

## Install

Copy this file to `.cursor/rules/glassmorphism.mdc`, or place this skill folder in `~/.cursor/skills/glassmorphism/`.

