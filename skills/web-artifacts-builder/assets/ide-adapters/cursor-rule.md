---
description: MANDATORY TRIGGER - activate whenever the prompt contains: web artifact, html artifact, claude artifact, multi-component artifact, artifact builder, interactive artifact. Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or s...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Web Artifacts Builder - Cursor Rule

**Skill:** `web-artifacts-builder` · **Layer:** product · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: web artifact, html artifact, claude artifact, multi-component artifact, artifact builder, interactive artifact.

**Full skill:** `skills/web-artifacts-builder/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state management, routing, or shadcn/ui components - not for simple single-file HTML/JSX artifacts. TRIGGER ON - web artifact, html artifact, claude artifact, multi-component artifact, artifact builder, interactive artifact.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Initialize the frontend repo using scripts/init-artifact.sh
- Develop your artifact by editing the generated code
- Bundle all code into a single HTML file using scripts/bundle-artifact.sh
- Display artifact to user
- (Optional) Test the artifact
- ✅ React + TypeScript (via Vite)

## Install

Copy this file to `.cursor/rules/web-artifacts-builder.mdc`, or place this skill folder in `~/.cursor/skills/web-artifacts-builder/`.

