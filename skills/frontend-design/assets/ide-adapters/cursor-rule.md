---
description: MANDATORY TRIGGER - activate whenever the prompt contains: frontend design, art direction, visual identity, aesthetic direction, distinctive design, creative direction, design composition, page design, ui, design, frontend, website design, visual design. Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults. TRIGGER ON - fr...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Frontend Design - Cursor Rule

**Skill:** `frontend-design` · **Layer:** core · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: frontend design, art direction, visual identity, aesthetic direction, distinctive design, creative direction, design composition, page design, ui, design, frontend, website design, visual design.

**Full skill:** `skills/frontend-design/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults. TRIGGER ON - frontend design, art direction, visual identity, aesthetic direction, distinctive design, creative direction, design composition, page design, ui, design, frontend, website design, visual design.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Accenting just a single word or phrase in a headline, like putting one word in italic/bold or a different color.
- Using all caps for labels.
- Adding unnecessary typographic labels above content.
- a near-black background with a single bright acid-green or vermilion accent;
- a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns;
- Color: describe the core base palette as 4–6 named hex values.

## Install

Copy this file to `.cursor/rules/frontend-design.mdc`, or place this skill folder in `~/.cursor/skills/frontend-design/`.

