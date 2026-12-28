# Motion and Interaction

Motion is feedback and hierarchy, not decoration. Every animation must pass a one-sentence purpose test.

## 1. Purpose test

Before adding motion, complete:

> "This animates to show `<what changed / what matters / where it came from>`."

Valid reasons: hierarchy, feedback, state change, spatial continuity, storytelling, loading progress. If the only answer is "it looks cool", cut it or reduce it.

- One or two orchestrated moments beat motion on every section.
- Motion intensity must match the brief's `MOTION_INTENSITY` dial.
- Do not repeat fade-and-slide-up on every element; vary rhythm or reveal only what matters.

## 2. Compositor-only defaults

| Animate | Not per-frame |
|---|---|
| `transform` (translate3d, scale) | width, height, top, left, margin, padding |
| `opacity` | box-shadow, filter blur, background-position |
| color/background/border (CSS transition) | backdrop-filter radius changes |
| Clip-path only on small/limited surfaces | scroll-jacking / layout reads |

- Batch layout reads before writes; never interleave `getBoundingClientRect()` and style writes in pointer loops.
- Use `transform: translate3d()`/`translate` and `scale` for movement; use FLIP for true layout moves.
- `will-change` only on elements about to animate; remove when idle. Never on many nodes.

## 3. Timing and easing tokens

```css
:root {
  --duration-instant: 80ms;
  --duration-fast: 160ms;
  --duration-normal: 280ms;
  --duration-slow: 420ms;
  --duration-hero: 800ms;
  --ease-standard: cubic-bezier(.2, 0, 0, 1);
  --ease-out: cubic-bezier(.16, 1, .3, 1);
  --ease-in: cubic-bezier(.55, .06, .68, .19);
  --ease-spring: cubic-bezier(.22, 1.12, .36, 1);
}
```

- Micro feedback: 120-220ms.
- Component transitions: 220-400ms.
- Hero/page orchestration: 600-1000ms total, not per element.
- Exits usually faster than entrances.
- Stagger 40-60ms per item; cap list stagger so it stays under ~500ms.
- Avoid linear except continuous loops/progress.

## 4. Interaction patterns

- **Press:** small scale (`0.98`) or translate-y 1px; no layout shift.
- **Hover:** luminance/transform enhancement only where pointer is fine; never the only cue.
- **Open/close:** opacity + small translate/scale; keep origin anchored to trigger for popovers.
- **Reveal:** opacity and small translate; don't hide content until JS decides to reveal if it risks blank pages; use IntersectionObserver and initial visible fallback.
- **Exit:** fade + slight move toward exit direction; allow reverse scrolling to re-enter.
- **Page/route transitions:** crossfade or shared-element transform; manage focus and scroll restoration.
- **Shared element:** FLIP or View Transitions API; keep content crisp; no scale distortion on text.
- **Loading:** skeleton or spinner; avoid fake progress. Slow tasks show status text.
- **Success:** check icon/fade confirmation; toast auto-dismiss but not the only confirmation.

## 5. Scroll and scroll-linked motion

- Prefer IntersectionObserver + CSS transitions over scroll event loops.
- If using scroll progress, update only transforms in rAF; never read layout after writing.
- No scroll hijacking; no horizontal scroll traps; keyboard/wheel must feel native.
- Scroll-linked motion must degrade gracefully and never hide content permanently.
- Add scroll-driven animations with feature detection; provide static fallback.
- Do not animate blur/backdrop-filter/shadows in scroll loops.

## 6. Reduced motion (tiered, not all-or-nothing)

```css
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .motion-big, .parallax, .hero-zoom, .auto-loop { animation: none !important; transform: none !important; }
  .fade-in, .rise-in { animation-name: fade-in !important; animation-duration: 160ms !important; }
  .press:active { transform: none !important; }
}
```

- Tier 1 remove: parallax, large slides, zoom, spin, continuous marquee; stop auto-carousels and provide pause control where required.
- Tier 2 soften: replace small movement with <=200ms opacity fade.
- Tier 3 keep: focus rings, color/background transitions, loading indicators, essential progress feedback.
- JS-driven motion (canvas, GSAP, Motion, Lenis) must check `matchMedia('(prefers-reduced-motion: reduce)')` and listen for changes; don't instantiate heavy smooth-scroll libraries when reduce is set.
- Respect `prefers-reduced-transparency` for glass/backdrop effects.

## 7. Loops and performance

- Pause rAF/loops when tab hidden; IntersectionObserver can stop offscreen loops.
- Keep animation frame work tiny; batch reads before writes.
- Measure real FPS; never display fake telemetry or floor values.
- Use `contain`/`content-visibility` where safe; don't apply `will-change` globally.
- Test on 4x CPU throttle and mobile viewport; avoid animation libraries fighting each other.

## 8. Common anti-patterns

- Animated `width`/`height`/`top`/`left`/`margin` every frame.
- Animating `blur()`, `backdrop-filter`, or large `box-shadow` on scroll.
- Scroll hijacking, mandatory smooth-scroll libraries, autoplay carousels without pause.
- Infinite bouncing arrows, shimmering everything, attention-seeking loops.
- Fade-in every section identically with long delays.
- Motion that ignores reduced-motion or only hides under OS setting after load.
- Multiple animation libraries in one component tree.
- Fake FPS counters, fake progress bars, layout shifts during loading.

## 9. Motion QA checklist

- [ ] Every animation has a stated purpose.
- [ ] Only transform/opacity animates during interaction/scroll.
- [ ] Duration/easing come from tokens.
- [ ] Loops pause when hidden/offscreen; no `will-change` leaks.
- [ ] Reduced motion: motion tiers implemented; JS-gated; content remains visible.
- [ ] Reduced transparency: glass has solid fallback.
- [ ] Keyboard/touch flows don't depend on motion or hover.
- [ ] No jank at 4x CPU throttle; scroll remains native.
- [ ] Hero/page has at most one orchestrated moment.
