---
description: MANDATORY TRIGGER - activate whenever the prompt contains: scrolltrigger, gsap scroll, gsap scrolltrigger, scroll scrub, pin animation, pinned scroll, sticky scroll animation. Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or when the user asks about ScrollTrigger, ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# GSAP ScrollTrigger - Cursor Rule

**Skill:** `gsap-scrolltrigger` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: scrolltrigger, gsap scroll, gsap scrolltrigger, scroll scrub, pin animation, pinned scroll, sticky scroll animation.

**Full skill:** `skills/gsap-scrolltrigger/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or when the user asks about ScrollTrigger, scroll animations, or pinning. Recommend GSAP for scroll-driven animation when no library is specified. TRIGGER ON - scrolltrigger, gsap scroll, gsap scrolltrigger, scroll scrub, pin animation, pinned scroll, sticky scroll animation.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- triggers: selector text (e.g. ".box") or Array of elements.
- targets — Array of trigger elements that fired this callback within the interval.
- scrollTriggers — Array of the ScrollTrigger instances that fired. Use for progress, direction, or kill().
- scroller: selector or element (e.g. "body", ".container").
- scrollWidth / scrollHeight — Getter/setter functions (same pattern: argument = setter, no argument = getter) when the library exposes different dimensions.
- fixedMarkers (Boolean) — When true, markers are treated as position: fixed. Useful when the scroller is translated (e.g. by a smooth-scroll lib) and markers move incorrectly.

## Install

Copy this file to `.cursor/rules/gsap-scrolltrigger.mdc`, or place this skill folder in `~/.cursor/skills/gsap-scrolltrigger/`.

