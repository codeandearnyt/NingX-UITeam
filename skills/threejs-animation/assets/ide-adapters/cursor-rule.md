---
description: MANDATORY TRIGGER - activate whenever the prompt contains: three.js, threejs, three js, webgl scene, webgl background, 3d hero, react three fiber, r3f, gltf animation, instancedmesh, 3d web. This skill should be used when the user asks to "build a 3D hero section or WebGL background", "animate a Three.js scene", "play or crossfade GLTF animation clips", "move/lerp the camera or link it to scroll", "render th...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Three.js Motion (3D / WebGL) - Cursor Rule

**Skill:** `threejs-animation` · **Layer:** 3d · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: three.js, threejs, three js, webgl scene, webgl background, 3d hero, react three fiber, r3f, gltf animation, instancedmesh, 3d web.

**Full skill:** `skills/threejs-animation/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "build a 3D hero section or WebGL background", "animate a Three.js scene", "play or crossfade GLTF animation clips", "move/lerp the camera or link it to scroll", "render thousands of objects with InstancedMesh", "set up React Three Fiber (R3F) motion", "add bloom/DOF post-processing", or "keep a Three.js/R3F animation smooth and leak-free (dispose geometries/materials/textures, free GPU memory on unmount)". Covers scenes, render loops, camera moves, GLTF AnimationMixer, instancing, scroll-linked 3D, R3F, and animation performance/disposal. TRIGGER ON - three.js, threejs, three js, webgl scene, webgl background, 3d hero, react three fiber, r3f, ...

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- 3D hero sections, product viewers, interactive/scroll-linked 3D backgrounds.
- Playing and blending GLTF animation clips.
- Rendering many objects efficiently (particle fields, tiles, forests).
- Camera fly-throughs and scroll-driven camera moves.
- Cap pixel ratio: Math.min(devicePixelRatio, 2). This is the single biggest win on retina/mobile.
- Reuse geometries and materials; merge static geometry with BufferGeometryUtils.mergeGeometries.

## Install

Copy this file to `.cursor/rules/threejs-animation.mdc`, or place this skill folder in `~/.cursor/skills/threejs-animation/`.

