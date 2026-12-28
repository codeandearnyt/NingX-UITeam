---
description: MANDATORY TRIGGER - activate whenever the prompt contains: page transition, route transition, view transitions, view transition api, page crossfade, animate route change, navigation animation. This skill should be used when the user asks to "animate page or route transitions", "add a page transition or crossfade between views", "animate route changes in Next.js App Router", "use the View Transitions API", "Ani...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Page Transition Animation (Next.js App Router) - Cursor Rule

**Skill:** `page-transition-animation` · **Layer:** motion · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: page transition, route transition, view transitions, view transition api, page crossfade, animate route change, navigation animation.

**Full skill:** `skills/page-transition-animation/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "animate page or route transitions", "add a page transition or crossfade between views", "animate route changes in Next.js App Router", "use the View Transitions API", "AnimatePresence exit doesn't fire on navigation", or "Framer Motion exit animation not working / exit animation before unmount in Next.js". Covers enter/exit page-transition animation with the View Transitions API and Framer Motion, for Next.js App Router and general SPA routing. TRIGGER ON - page transition, route transition, view transitions, view transition api, page crossfade, animate route change, navigation animation.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- The wrapper must persist across the navigation. If AnimatePresence lives in a component that itself unmounts, there is nothing left to run the exit.
- The child's key must change per route so AnimatePresence sees "old removed, new added".
- mode="wait" makes AnimatePresence fully finish the exit before mounting the new page. (Use the default mode if enter/exit should overlap/crossfade.)
- initial={false} skips the enter animation on first load (optional).
- key={pathname} is what makes AnimatePresence treat each route as a distinct presence.
- Wrapper stays mounted. AnimatePresence must live in something persistent — ideally template.tsx, or a layout-level client component — not inside the page that's unmounting.

## Install

Copy this file to `.cursor/rules/page-transition-animation.mdc`, or place this skill folder in `~/.cursor/skills/page-transition-animation/`.

