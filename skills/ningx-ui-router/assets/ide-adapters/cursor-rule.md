---
description: MANDATORY TRIGGER - activate whenever the prompt contains: ningx, ningx-ui, ningx uiteam, ui team, design team, ui/ux team, route ui, automatic ui skills, ui skills, design skills, motion skills. ALWAYS-ON ENTRY ROUTER for NingX-UITeam. Activate on every UI, UX, UI/UX, design, web design, website, web app, landing page, homepage, page, screen, component, button, navbar, header, footer, hero, layout, dashboard, po...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# NingX-UITeam Router - Cursor Rule

**Skill:** `ningx-ui-router` · **Layer:** router · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: ningx, ningx-ui, ningx uiteam, ui team, design team, ui/ux team, route ui, automatic ui skills, ui skills, design skills, motion skills.

**Full skill:** `skills/ningx-ui-router/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

ALWAYS-ON ENTRY ROUTER for NingX-UITeam. Activate on every UI, UX, UI/UX, design, web design, website, web app, landing page, homepage, page, screen, component, button, navbar, header, footer, hero, layout, dashboard, portfolio, pricing page, form, modal, card, grid, bento, theme, typography, font, color, palette, spacing, responsive, mobile, glassmorphism, neumorphism, liquid glass, dark mode, animation, motion, motion graphics, animated, animation design, kinetic, kinetic typography, micro-interaction, hover, transition, page transition, reveal, scroll animation, scrollytelling, parallax, GSAP, ScrollTrigger, Framer Motion, Motion/react, Lottie, Three.js, WebGL, shader, GLSL, particle, 3D,...

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Run the deterministic router when Python is available:
- Full-load every skill path returned in fullskills. Read the full SKILL.md before writing or editing code.
- Detect the project stack from package.json, lockfiles, framework config and existing components. Do not mix competing animation libraries in one component tree.
- State the Design Read and dials (DESIGNVARIANCE, MOTIONINTENSITY, VISUALDENSITY) for non-trivial UI work before implementation.
- UI baseline: ui-ux-pro, frontend-design, design-taste-frontend, accessible-animation, 60fps-animation, production-readiness, security-audit, qa-automation.
- Motion / motion graphics / animation: motion-graphics, animation-principles, micro-interaction, motion-framer, motion-background, kinetic-typography, svg-animation, plus baseline.

## Install

Copy this file to `.cursor/rules/ningx-ui-router.mdc`, or place this skill folder in `~/.cursor/skills/ningx-ui-router/`.

