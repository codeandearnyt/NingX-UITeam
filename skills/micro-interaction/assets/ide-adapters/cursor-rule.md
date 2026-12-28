---
description: MANDATORY TRIGGER - activate whenever the prompt contains: micro-interaction, microinteraction, micro interaction, hover effect, press effect, toggle animation, like button, toast animation, drawer animation, modal animation, shared element transition, tactile feedback. This skill should be used when the user asks to "add a hover/press effect", "animate a toggle or switch", "build an animated like button", "make a toast/snackbar slide in", "animate a drawer or modal", "animate list reor...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Micro-interactions (UI Motion) - Cursor Rule

**Skill:** `micro-interaction` · **Layer:** motion · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: micro-interaction, microinteraction, micro interaction, hover effect, press effect, toggle animation, like button, toast animation, drawer animation, modal animation, shared element transition, tactile feedback.

**Full skill:** `skills/micro-interaction/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "add a hover/press effect", "animate a toggle or switch", "build an animated like button", "make a toast/snackbar slide in", "animate a drawer or modal", "animate list reordering or add/remove", "do a shared-element layout transition", or "polish UI feedback". Covers UI motion with Framer Motion (motion/react) and modern CSS. TRIGGER ON - micro-interaction, microinteraction, micro interaction, hover effect, press effect, toggle animation, like button, toast animation, drawer animation, modal animation, shared element transition, tactile feedback.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Hover/press/focus feedback; toggles, checkboxes, like/heart buttons
- Toasts/snackbars, drawers, modals, tooltips, accordions (enter/exit)
- List add/remove/reorder; shared-element ("magic move") layout transitions
- Loading → success → error state transitions
- Duration: UI micro-interactions live in 100–250ms. Anything over ~400ms feels laggy for a click response.
- Animate transform and opacity only — they are GPU-composited (no layout/paint). Avoid animating width/height/top/left; use scale or layout animation instead.

## Install

Copy this file to `.cursor/rules/micro-interaction.mdc`, or place this skill folder in `~/.cursor/skills/micro-interaction/`.

