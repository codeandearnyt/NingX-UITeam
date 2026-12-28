# GSAP Timeline

**Skill:** `gsap-timeline` · **Layer:** gsap · **Full file:** `skills/gsap-timeline/SKILL.md`

**Focus:** Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about animation sequencing, timelines, or animation order (in GSAP or when recommending a library that supports timelines).

## Non-negotiables (digest)
- Absolute: 1 — start at 1 second.
- Relative (default): "+=0.5" — 0.5s after end; "-=0.2" — 0.2s before end.
- Label: "labelName" — at that label; "labelName+=0.3" — 0.3s after label.
- Placement: "<" — start when recently-added animation starts; ">" — start when recently-added animation ends (default); "<0.2" — 0.2s after recently-added animation start.
- paused: true — create paused; call .play() to start.
- repeat, yoyo — same as tweens; apply to whole timeline.
- onComplete, onStart, onUpdate — timeline-level callbacks.
- defaults — vars merged into every child tween.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
