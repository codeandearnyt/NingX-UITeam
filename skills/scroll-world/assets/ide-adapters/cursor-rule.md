---
description: MANDATORY TRIGGER - activate whenever the prompt contains: scroll world, scroll-scrubbed, scroll scrubbed, scroll flythrough, camera fly, scroll experience, immersive scroll. Build an immersive scroll-scrubbed "fly through the world" landing page for any industry or brand using Higgsfield. As the visitor scrolls, a pre-rendered camera flies from outside each scene into its interior, then flow...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# scroll-world - Cursor Rule

**Skill:** `scroll-world` · **Layer:** visual · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: scroll world, scroll-scrubbed, scroll scrubbed, scroll flythrough, camera fly, scroll experience, immersive scroll.

**Full skill:** `skills/scroll-world/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Build an immersive scroll-scrubbed "fly through the world" landing page for any industry or brand using Higgsfield. As the visitor scrolls, a pre-rendered camera flies from outside each scene into its interior, then flows on to the next scene with NO cuts — one continuous connected flight (Emons-style isometric diorama world, or any art direction you pick). The skill interviews the user for the topic, the story beats/sections, and brand kit, then generates cohesive scenes + seamless camera clips with Higgsfield and wires a portable, framework-agnostic scroll-scrub engine. The video chain renders through Monid by default (Seedance 2.0, pay-per-clip USD — capability re-checked each build, see ...

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Monid CLI — the default video-chain backend. Check monid --version,
- Higgsfield CLI — still required even on the Monid path: it renders the
- ffmpeg / ffprobe on $PATH (frame extraction + encoding).
- An image tool for background knockout if you want floating scenes: PIL
- (Optional) Codex CLI — if codex is on $PATH (≥ 0.125) and
- Caveats: macOS ships bash 3.2 (no declare -A); don't use associative arrays in

## Install

Copy this file to `.cursor/rules/scroll-world.mdc`, or place this skill folder in `~/.cursor/skills/scroll-world/`.

