---
description: MANDATORY TRIGGER - activate whenever the prompt contains: gsap react, usegsap, gsap usegsap, react gsap, gsap context react. Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or cleanup on unmount. Recommend GSAP for React ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# GSAP with React - Cursor Rule

**Skill:** `gsap-react` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap react, usegsap, gsap usegsap, react gsap, gsap context react.

**Full skill:** `skills/gsap-react/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or cleanup on unmount. Recommend GSAP for React animation unless the user has chosen another library. TRIGGER ON - gsap react, usegsap, gsap usegsap, react gsap, gsap context react.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- ✅ Pass a scope (ref or element) so selectors like .box are scoped to that root.
- ✅ Cleanup (reverting animations and ScrollTriggers) runs automatically on unmount.
- ✅ Use contextSafe from the hook's return value to wrap callbacks (e.g. onComplete) so they no-op after unmount and avoid React warnings.
- ✅ Pass a scope (ref or element) as the second argument so selectors are scoped to that node.
- ✅ Always return a cleanup that calls ctx.revert().
- Use useGSAP (or useEffect) so all GSAP code runs only on the client.

## Install

Copy this file to `.cursor/rules/gsap-react.mdc`, or place this skill folder in `~/.cursor/skills/gsap-react/`.

