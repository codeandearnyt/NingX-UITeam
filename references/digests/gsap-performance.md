# GSAP Performance

**Skill:** `gsap-performance` · **Layer:** gsap · **Full file:** `skills/gsap-performance/SKILL.md`

**Focus:** Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS, or smooth 60fps.

## Non-negotiables (digest)
- ✅ Prefer: x, y, scale, rotation, opacity.
- ❌ Avoid when possible: width, height, top, left, margin, padding (they trigger layout and can cause jank).
- Use stagger instead of many separate tweens with manual delays when the animation is the same; it’s more efficient.
- For long lists, consider virtualization or animating only visible items; avoid creating hundreds of simultaneous tweens if it causes jank.
- Reuse timelines where possible; avoid creating new timelines every frame.
- pin: true promotes the pinned element; pin only what’s needed.
- scrub with a small value (e.g. scrub: 1) can reduce work during scroll; test on low-end devices.
- Call ScrollTrigger.refresh() only when layout actually changes (e.g. after content load), not on every resize; debounce when possible.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
