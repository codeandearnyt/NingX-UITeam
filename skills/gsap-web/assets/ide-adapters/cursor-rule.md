---
description: MANDATORY TRIGGER - activate whenever the prompt contains: gsap web, scroll animation, scrolltrigger, lenis, smooth scroll, horizontal scroll, scroll pin, scroll scrubbing, gsap scrolltrigger, scroll scrub, scroll timeline, page scroll animation. This skill should be used when the user asks to "build a scroll animation", "add ScrollTrigger", "pin a section while scrolling", "scrub an animation to scroll", "create a hero timeline", "do a horizontal scroll section"...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# GSAP for the Web - Cursor Rule

**Skill:** `gsap-web` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap web, scroll animation, scrolltrigger, lenis, smooth scroll, horizontal scroll, scroll pin, scroll scrubbing, gsap scrolltrigger, scroll scrub, scroll timeline, page scroll animation.

**Full skill:** `skills/gsap-web/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "build a scroll animation", "add ScrollTrigger", "pin a section while scrolling", "scrub an animation to scroll", "create a hero timeline", "do a horizontal scroll section", "split text and animate words", "animate a layout change with GSAP Flip", "sync ScrollTrigger with Lenis", "Lenis smooth scroll jittery", "ScrollTrigger markers drift", "ScrollTrigger pins break with Lenis/Locomotive", or "set up smooth scroll with GSAP pinning". Covers GSAP timelines, ScrollTrigger, SplitText, Flip, and Lenis/Locomotive smooth-scroll sync for code-driven web motion. TRIGGER ON - gsap web, scroll animation, scrolltrigger, lenis, smooth scroll, horizontal sc...

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Scroll-driven storytelling: pinned sections, parallax, progress scrubbing, horizontal scroll
- Sequenced hero animations and complex multi-element timelines with precise overlap control
- Text reveals split into chars/words/lines (SplitText)
- Layout transitions where an element changes position/size/parent (Flip)
- Any motion needing fine timing control, easing precision, or imperative orchestration
- "+=0.5" / "-=0.3" — relative to the end of the timeline (gap / overlap)

## Install

Copy this file to `.cursor/rules/gsap-web.mdc`, or place this skill folder in `~/.cursor/skills/gsap-web/`.

