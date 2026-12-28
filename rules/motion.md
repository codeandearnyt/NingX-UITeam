# Motion

**Made by Nitin Sharma** · Always loaded.

## Purpose
- Every animation names its job: hierarchy, feedback, storytelling or state change.
- One or two orchestrated moments per page; avoid reveal-on-every-section sameness.
- No `transition: all`. No fake FPS counters or meaningless infinite loops.

## Timing/easing tokens
- Micro feedback 120-220ms; component transitions 220-400ms; hero/page 600-1000ms total.
- Exits faster than entrances; stagger 40-60ms with a cap.
- Standard/out/in/spring easing tokens; avoid accidental linear except continuous progress.

## Performance rules
- Animate only `transform` and `opacity` per frame.
- Do not animate layout properties (`width`, `height`, `top`, `left`, `margin`, `padding`) or blur/box-shadow/backdrop-filter on scroll.
- Use FLIP/View Transitions/IntersectionObserver instead of layout reads in loops.
- Batch DOM reads before writes; no `getBoundingClientRect()` inside scroll/pointer move loops.
- Pause rAF/loops when hidden or offscreen; `will-change` only on elements about to animate, remove after.

## Reduced motion (tiered)
- Required: `@media (prefers-reduced-motion: reduce)` removes big motion, softens to <=200ms fade, keeps focus/feedback.
- JS-driven motion checks `matchMedia('(prefers-reduced-motion: reduce)')` and listens for changes; don't start Lenis/GSAP loops under reduce.
- Auto-moving content >5s needs pause/stop; no scroll hijack without escape.
- Glass respects `prefers-reduced-transparency: reduce`.

## Checks
- [ ] Every animation has a purpose; at most one hero moment.
- [ ] Only transform/opacity per frame; no scroll-loop layout reads.
- [ ] Durations/easings from tokens; exits faster.
- [ ] Reduced motion + transparency honored (CSS and JS).
- [ ] Loops pause hidden/offscreen; 4x CPU test smooth.
- [ ] No layout shift from loading/press states.
