# GSAP Timeline - Universal Agent Adapter

**Skill:** `gsap-timeline` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap timeline, timeline animation, sequence animation, position parameter, gsap stagger.

**Full skill:** `skills/gsap-timeline/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about animation sequencing, timelines, or animation order (in GSAP or when recommending a library that supports timelines). TRIGGER ON - gsap timeline, timeline animation, sequence animation, position parameter, gsap stagger.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Absolute: 1 — start at 1 second.
- Relative (default): "+=0.5" — 0.5s after end; "-=0.2" — 0.2s before end.
- Label: "labelName" — at that label; "labelName+=0.3" — 0.3s after label.
- Placement: "<" — start when recently-added animation starts; ">" — start when recently-added animation ends (default); "<0.2" — 0.2s after recently-added animation start.
- paused: true — create paused; call .play() to start.
- repeat, yoyo — same as tweens; apply to whole timeline.

## Install

Copy this whole skill folder into your agent's skills directory (for example `.agents/skills/gsap-timeline/`, `.claude/skills/gsap-timeline/`, `.cursor/skills/gsap-timeline/`, or `.github/skills/gsap-timeline/`), or use the root `AGENTS.md` / adapter files.

