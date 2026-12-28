---

name: motion-graphics
description: Motion graphics direction and production for UI, web and video-adjacent work — concept, storyboard, kinetic typography, timing, easing, transitions, 2D/3D/WebGL, motion identity, sound sync, export and reduced-motion fallback. Activate on motion graphics, motion design, animated graphics, kinetic type, explainer motion, title cards, brand motion, logo reveal, transitions, animated hero and any prompt that says motion or animation without naming a specific library. TRIGGER ON - motion graphics, motion graphic, motion design, motion identity, animated graphics, kinetic graphics, title sequence, title card, explainer animation, brand film, motion system, storyboard, storyboard animation, 2d animation, 3d animation, logo stinger.
---

# Motion Graphics

Motion graphics is design over time: one clear idea, a deliberate rhythm, readable type and a clean handoff. For web implementation also load `animation-principles`, `kinetic-typography`, `motion-background`, `svg-animation`, `accessible-animation`, `60fps-animation` and the relevant runtime skill (GSAP / Motion / Three.js).

## 1. Brief before frames

Write in one short block:

- **Message / emotion:** one sentence the viewer should remember.
- **Format:** web hero / component / title sequence / social clip / product film / interactive scene; aspect ratios and durations.
- **Audience and context:** muted or sound-on; bright or dark; mobile-first?
- **Deliverable:** HTML/CSS/JS component, MP4/WebM, GIF, Lottie or canvas scene; sizes and frame caps.
- **Constraints:** brand assets, fonts, palette, motion identity, accessibility, performance.

If the brief only says "make cool motion graphics", propose one art direction and ask at most one focused question, or state the assumption and proceed.

## 2. Motion system

- **Timing:** micro 120–220ms, UI transition 220–400ms, hero/graphic beat 600–1000ms; never animate everything at once.
- **Easing:** enter `ease-out`/quart-out; exit `ease-in`; overshoot/spring only where physical; avoid linear except constant loops/progress.
- **Hierarchy:** one hero move per beat; supporting elements move less; quiet holds make motion feel intentional.
- **Stagger:** 40–60ms per item, capped so the sequence finishes on time.
- **Transitions:** match cuts, masks, shared-element transform, light sweep, curtain, iris — one idea per transition; never repeat the same move for every boundary.
- **Loops:** seamless if looping; no distracting infinite motion in UI.
- **Type:** static type readable first; kinetic text never flickers or scrambles essential copy; keep 45–75ch equivalent measure; respect descender clearance.

## 3. Visual craft

- Palette: 1 accent + 2–3 neutrals; test contrast at every frame state that carries text.
- Composition: clear focal hierarchy, safe margins, intentional negative space; avoid template confetti.
- Texture: grain/vignette/glow must serve depth, not hide low-quality assets.
- Use real logos/product assets or clean vector marks; avoid emoji as icons and fake UI screenshots.
- Aspect ratios: 16:9 default, 9:16 and 1:1 only when brief asks; safe areas for captions/CTA.

## 4. Web implementation rules

- Animate only `transform` and `opacity`; never width/height/top/left/box-shadow/filter blur per frame.
- Use a single rAF loop or shared library; cap Canvas/WebGL DPR at 2; pause offscreen/hidden.
- Respect `prefers-reduced-motion: reduce` (tiered: remove big motion, short fade, keep feedback), and provide `prefers-reduced-transparency` fallback for glass.
- No scroll hijacking; allow keyboard/touch escape; never block navigation.
- Static poster/fallback for heavy scenes; lazy-load canvas/video and respect data-saving.
- Render deterministic frames for export: pure function of time `t`, seeded randomness, no state leaks between frames.

## 5. Pipeline

1. Brief + art direction + storyboard/beat sheet (6–10 short lines with time ranges).
2. Build tokens (palette/type/timing/easing) and a minimal scratch scene.
3. Build scene by scene; render stills at key beats for review.
4. Sync audio/captions if applicable; verify timing.
5. Render final outputs (MP4 H.264/yuv420p + WebM if needed; GIF max width 720 for README/embeds; poster PNG).
6. QA: duration, resolution, fps, black runs, duplicate frames, audio presence, safe areas, legibility, file size, reduced-motion path.

## 6. Deliverable checklist

- [ ] Brief, format, duration, aspect ratios documented.
- [ ] Storyboard/beat sheet with timings.
- [ ] One clear visual idea; type legible on every beat.
- [ ] Timing/easing tokens; consistent stagger cap.
- [ ] Real content/assets; no placeholders or fake data.
- [ ] Accessible fallback for web (reduced motion, poster, no autoplay sound).
- [ ] Export verified (duration/resolution/fps, no black/duplicate frames).
- [ ] Files and sources saved; README/usage notes included.
