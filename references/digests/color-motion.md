# Color in Motion

**Skill:** `color-motion` · **Layer:** visual · **Full file:** `skills/color-motion/SKILL.md`

**Focus:** This skill should be used when the user asks to "build a color palette for a motion piece", "make a gradient background", "animate a color transition", "interpolate colors smoothly", "fix muddy/gray gradients", "convert colors to OKLCH", "color-grade a video for mood", "fix washed-out After Effects renders", "gamma ...

## Non-negotiables (digest)
- Picking or pairing a palette for a motion or video piece.
- Building gradient backgrounds (mesh, noise, animated drift).
- Animating color transitions (button states, theme switch, loaders).
- Grading a video for mood, or fixing dull/gray gradient interpolation.
- Fixing washed-out, gamma-shifted, or platform-inconsistent After Effects renders, and choosing correct per-platform export/color tags.
- Mesh / multi-radial: stack several radial-gradients at different positions over a base color. Soft, organic, expensive-looking.
- Add grain: a faint noise overlay (SVG feTurbulence or a tiled PNG at ~3-5% opacity) kills banding and adds texture.
- Animate slowly: drift gradient positions over 8-20s with ease-in-out alternate. Slow is premium; fast gradient motion looks like a screensaver.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
