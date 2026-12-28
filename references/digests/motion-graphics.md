# Motion Graphics

**Skill:** `motion-graphics` · **Layer:** motion · **Full file:** `skills/motion-graphics/SKILL.md`

**Focus:** Motion graphics direction and production for UI, web and video-adjacent work — concept, storyboard, kinetic typography, timing, easing, transitions, 2D/3D/WebGL, motion identity, sound sync, export and reduced-motion fallback. Activate on motion graphics, motion design, animated graphics, kinetic type, explainer mot...

## Non-negotiables (digest)
- Message / emotion: one sentence the viewer should remember.
- Format: web hero / component / title sequence / social clip / product film / interactive scene; aspect ratios and durations.
- Audience and context: muted or sound-on; bright or dark; mobile-first?
- Deliverable: HTML/CSS/JS component, MP4/WebM, GIF, Lottie or canvas scene; sizes and frame caps.
- Constraints: brand assets, fonts, palette, motion identity, accessibility, performance.
- Timing: micro 120–220ms, UI transition 220–400ms, hero/graphic beat 600–1000ms; never animate everything at once.
- Easing: enter ease-out/quart-out; exit ease-in; overshoot/spring only where physical; avoid linear except constant loops/progress.
- Hierarchy: one hero move per beat; supporting elements move less; quiet holds make motion feel intentional.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
