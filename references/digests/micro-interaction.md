# Micro-interactions (UI Motion)

**Skill:** `micro-interaction` · **Layer:** motion · **Full file:** `skills/micro-interaction/SKILL.md`

**Focus:** This skill should be used when the user asks to "add a hover/press effect", "animate a toggle or switch", "build an animated like button", "make a toast/snackbar slide in", "animate a drawer or modal", "animate list reordering or add/remove", "do a shared-element layout transition", or "polish UI feedback". Covers U...

## Non-negotiables (digest)
- Hover/press/focus feedback; toggles, checkboxes, like/heart buttons
- Toasts/snackbars, drawers, modals, tooltips, accordions (enter/exit)
- List add/remove/reorder; shared-element ("magic move") layout transitions
- Loading → success → error state transitions
- Duration: UI micro-interactions live in 100–250ms. Anything over ~400ms feels laggy for a click response.
- Animate transform and opacity only — they are GPU-composited (no layout/paint). Avoid animating width/height/top/left; use scale or layout animation instead.
- Give instant press feedback: scale: 0.96 on tap with a fast spring.
- Asymmetric timing: enter slightly slower (ease-out), exit faster (ease-in). Things should arrive gracefully and leave promptly.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
