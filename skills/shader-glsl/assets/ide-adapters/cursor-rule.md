---
description: MANDATORY TRIGGER - activate whenever the prompt contains: glsl, shader background, shader hero, fragment shader, vertex shader, shadertoy, raymarch, raymarching, noise shader, sdf, shader material, post-processing, chromatic aberration, shader. This skill should be used when the user asks to "write a fragment shader", "make a GLSL gradient/noise/plasma background", "create an image transition (dissolve, displacement, glitch)", "add distortion or chromatic aberr...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Shader / GLSL - Cursor Rule

**Skill:** `shader-glsl` · **Layer:** 3d · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: glsl, shader background, shader hero, fragment shader, vertex shader, shadertoy, raymarch, raymarching, noise shader, sdf, shader material, post-processing, chromatic aberration, shader.

**Full skill:** `skills/shader-glsl/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "write a fragment shader", "make a GLSL gradient/noise/plasma background", "create an image transition (dissolve, displacement, glitch)", "add distortion or chromatic aberration", "build an SDF shape shader", "wire up a Three.js ShaderMaterial with uniforms", or "do GPU post-processing". Covers GLSL fragment shaders, noise/fbm, SDFs, domain warping, transitions, and Three.js integration. TRIGGER ON - glsl, shader background, shader hero, fragment shader, vertex shader, shadertoy, raymarch, raymarching, noise shader, sdf, shader material, post-processing, chromatic aberration, shader, shader effect, shader animation.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Animated gradient, noise, plasma, or aurora backgrounds.
- Image transitions: dissolve, displacement, glitch, ripple, wipe.
- Distortion, chromatic aberration, generative patterns, SDF shapes.
- Post-processing passes over a rendered scene.
- Declare precision mediump float; on mobile when highp is not needed; some effects (large coordinates, deep fbm) require highp.
- Cap pixel ratio: renderer.setPixelRatio(Math.min(devicePixelRatio, 2)). Render to a lower-res target and upscale for heavy shaders.

## Install

Copy this file to `.cursor/rules/shader-glsl.mdc`, or place this skill folder in `~/.cursor/skills/shader-glsl/`.

