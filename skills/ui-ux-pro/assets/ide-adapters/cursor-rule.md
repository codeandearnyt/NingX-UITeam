---
description: MANDATORY TRIGGER - activate whenever the prompt contains: ui/ux, ui ux, design system, redesign, ui audit, ux audit, design audit, typography, font pairing, component states, ui review, ux review, design plan, design tokens. Use when the user asks for UI/UX design, a landing page, web app interface, redesign, design system, typography/font pairing, color system, component states, responsive fixes, accessibility audit, motion polish, or a UI ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# UI/UX Pro - Cursor Rule

**Skill:** `ui-ux-pro` · **Layer:** core · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: ui/ux, ui ux, design system, redesign, ui audit, ux audit, design audit, typography, font pairing, component states, ui review, ux review, design plan, design tokens.

**Full skill:** `skills/ui-ux-pro/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Use when the user asks for UI/UX design, a landing page, web app interface, redesign, design system, typography/font pairing, color system, component states, responsive fixes, accessibility audit, motion polish, or a UI quality review. Turns a brief into a distinctive, accessible, responsive, fast interface through audit, art direction, tokens, build and QA. TRIGGER ON - ui/ux, ui ux, design system, redesign, ui audit, ux audit, design audit, typography, font pairing, component states, ui review, ux review, design plan, design tokens, wcag, responsive design.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- landing pages, marketing sites, portfolios, editorial pages, product pages
- web app UI, dashboards, admin screens, settings, onboarding and checkout flows
- redesigns (preserve or overhaul), UI audits and design-debt cleanup
- typography, font pairing, color, spacing, layout, component states and motion systems
- accessibility, responsive and UI-performance reviews
- glassmorphism, liquid-glass approximations, neumorphism, bento grids and premium-consumer aesthetics

## Install

Copy this file to `.cursor/rules/ui-ux-pro.mdc`, or place this skill folder in `~/.cursor/skills/ui-ux-pro/`.

