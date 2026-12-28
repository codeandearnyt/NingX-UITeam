---
description: MANDATORY TRIGGER - activate whenever the prompt contains: gsap plugin, scrolltoplugin, scroll smoother, flip plugin, draggable, inertiaplugin, observer plugin, splittext, drawsvg, morphsvg. Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce,...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# GSAP Plugins - Cursor Rule

**Skill:** `gsap-plugins` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap plugin, scrolltoplugin, scroll smoother, flip plugin, draggable, inertiaplugin, observer plugin, splittext, drawsvg, morphsvg.

**Full skill:** `skills/gsap-plugins/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce, GSDevTools. Use when the user asks about a GSAP plugin, scroll-to, flip animations, draggable, SVG drawing, or plugin registration. TRIGGER ON - gsap plugin, scrolltoplugin, scroll smoother, flip plugin, draggable, inertiaplugin, observer plugin, splittext, drawsvg, morphsvg.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- ✅ Install everything from the public gsap npm package: npm install gsap. All plugins are included — import them as gsap/SplitText, gsap/MorphSVGPlugin, etc.
- ✅ Register before using the plugin in any tween or API call.
- ✅ Register every plugin used with gsap.registerPlugin() before first use.
- ✅ Use Flip.getState() → DOM change → Flip.from() for layout transitions; use Draggable + InertiaPlugin for drag with momentum.
- ✅ Revert plugin instances (e.g. SplitTextInstance.revert()) when components unmount or elements are removed.
- ❌ Use a plugin in a tween or API without registering it first (gsap.registerPlugin()).

## Install

Copy this file to `.cursor/rules/gsap-plugins.mdc`, or place this skill folder in `~/.cursor/skills/gsap-plugins/`.

