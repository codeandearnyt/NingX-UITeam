# Performant Web Animation

**Skill:** `60fps-animation` · **Layer:** motion · **Full file:** `skills/60fps-animation/SKILL.md`

**Focus:** This skill should be used when the user asks to "fix janky CSS animation", "make animation 60fps", "stop layout thrashing", "animate width/height/top/left smoothly", "convert animation to transform", "animate box-shadow performantly", "animate height auto", "FLIP animation", or "why is my scroll/hover animation chop...

## Non-negotiables (digest)
- One .html, deps via CDN if any, animation driven by CSS transitions/@keyframes or the Web Animations API.
- A freeze mechanism so a screenshot lands on a deterministic frame:
- CSS @keyframes → ?t=N sets el.style.animationDelay = (-N)+'s'; el.style.animationPlayState = 'paused'.
- WAAPI / JS → keep the animation object and anim.pause(); anim.currentTime = N1000.
- Open headless at start / mid / end (?t=0, mid, end), screenshot each; confirm the motion is visually correct (no clipped/stretched text from scaleX, FLIP lands on the real layout, shadow/height transitions look
- Confirm it's compositor-only — the whole point of this skill. Either:
- DevTools → Performance: record the animation, check there is no purple "Layout" or green "Paint" band per frame (only "Composite Layers").
- Or headless trace: npx playwright screenshot for the visual, plus a CDP/tracing capture, and assert no Layout/Paint events fire during the animation window.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
