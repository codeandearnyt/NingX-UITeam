---
description: MANDATORY TRIGGER - activate whenever the prompt contains: gsap utils, gsap clamp, maprange, gsap wrap, gsap quickto, gsap random, gsap snap. Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random, snap, toArray, wrap, or helper utilities ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# gsap.utils - Cursor Rule

**Skill:** `gsap-utils` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap utils, gsap clamp, maprange, gsap wrap, gsap quickto, gsap random, gsap snap.

**Full skill:** `skills/gsap-utils/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random, snap, toArray, wrap, or helper utilities in GSAP. TRIGGER ON - gsap utils, gsap clamp, maprange, gsap wrap, gsap quickto, gsap random, gsap snap.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- ✅ Use snap for grid-aligned or step-based values; use toArray when GSAP or your code needs a real array from a selector or NodeList.
- ✅ Use gsap.utils.selector(scope) in components so selectors are scoped to a container or ref.
- ❌ Assume mapRange / normalize handle units; they work on numbers. Use getUnit / unitize when units matter.
- ❌ Override or rely on undocumented behavior; stick to the documented API.

## Install

Copy this file to `.cursor/rules/gsap-utils.mdc`, or place this skill folder in `~/.cursor/skills/gsap-utils/`.

