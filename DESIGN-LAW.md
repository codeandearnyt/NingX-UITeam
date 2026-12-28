# Design Law — NingX-UITeam

**Made by Nitin Sharma**

Style is a decision. This file names the available directions, the laws every build must satisfy, and the mixing budget. Detailed craft lives in `skills/` and `rules/`.

---

## 1. Style Directions

Choose **one structural direction** and optionally **one surface treatment**. Name both in the Design Read and in a comment or brief.

| Direction | Best for | Surface example | Load skill |
|---|---|---|---|
| **Editorial** | Stories, magazines, portfolios, type-led brands | Serif accent, asymmetric grid, strong captions | `design-taste-frontend`, `ui-ux-pro` |
| **Swiss / Minimal** | Trust-first products, premium services, clarity | Restrained accent, generous whitespace, tight grid | `design-taste-frontend`, `frontend-design` |
| **Bento** | Feature groups with unequal weight, product overviews | One atmospheric tile, product cutouts | `ui-ux-pro`, `frontend-design` |
| **Layered Dark** | Developer tools, premium software, dashboards | Subtle glow, glass nav only, crisp borders | `ui-ux-pro`, `glassmorphism` |
| **Glass / Liquid-Glass approximation** | Media, OS-like overlays, depth-led hero | Layered highlight edges, translucent panels + solid fallback | `glassmorphism`, `ui-ux-pro` |
| **Neumorphic / Soft** | Playful utilities, tactile controls, audio surfaces | Soft inset/raised, strict contrast guard | `ui-ux-pro`, `color-motion` |
| **Neo-brutalist / Brutalist** | Indie products, events, opinionated portfolios | Offset shadows, hard borders, raw type | `design-taste-frontend` |
| **Aurora / Mesh** | Launch pages, creative tools, night-mode brands | Static radial/aurora layers, low motion | `motion-background`, `color-motion` |
| **Kinetic / Scrollytelling** | Campaigns, data stories, product narratives | Scroll-linked chapters, word/type reveals | `scroll-world`, `kinetic-typography`, `60fps-animation` |
| **3D / WebGL** | Hardware, games, immersive product heroes | Real-time canvas, shader background | `threejs-animation`, `shader-glsl` |
| **Isometric / Illustrative** | Explainers, dev tools, playful SaaS | Isometric scene, line art, diagram motion | `isometric-animation`, `svg-animation` |
| **Product-led / Apple-clean** | Consumer hardware, premium apps | Large product imagery, one accent, generous space | `design-taste-frontend`, `ui-ux-pro` |
| **Flat / Material-inspired** | Utility apps, accessible public services | Elevation from layout first, semantic color | `ui-ux-pro`, `frontend-design` |
| **Playful / Y2K / Retro** | Music, games, creator tools, youth brands | Chrome, saturated accents, expressive display type | `design-taste-frontend`, `logo-animation` |

Rules:
- A direction is chosen for the **content and audience**, not because it is trending.
- "Make it look nice" is not a brief. Name a direction or ask one focused question.
- Do not combine opposing material models (e.g. neumorphism + glass, brutalist + soft clay) unless there is a deliberate, documented reason.

---

## 2. Design Read (required before non-trivial work)

```text
Reading this as: <page kind> for <audience>, with a <vibe> language,
leaning toward <structural direction> + <surface treatment>.

DESIGN_VARIANCE: <1-10>  MOTION_INTENSITY: <1-10>  VISUAL_DENSITY: <1-10>

Direction block:
  Style: <structural> + <surface or none>
  Palette: <4-6 named values with roles>
  Type: <display / body / mono roles, scale, measure>
  Layout: <largest element, grid, alignment>
  Motion: <one or two motivated moments>
  Rejected: <alternatives and why>
```

---

## 3. Color and Material

- Every component color maps to a semantic token; hex lives only in the token layer.
- Body text >= 4.5:1; large text and meaningful UI >= 3:1. Check hover, focus, error, disabled, placeholder, text over images and glass surfaces.
- One accent hue. Status hues are functional. No default AI-purple glow unless the brand owns it.
- Dark mode is designed, not inverted. Light mode gets separate surface/elevation tuning.
- Glass: translucent panel over a background with depth, layered border/highlight, **solid fallback**, `prefers-reduced-transparency` support. No blur on scrolling cards/large lists. Honest web approximation; never call it official Apple Liquid Glass.
- Neumorphism: add borders/contrast guards/focus rings; never rely on soft shadows alone.
- Shadows tinted to background hue; elevation levels limited to 0-3.
- Radius system documented (e.g. controls 12-16px, cards 18-28px, pills fully round).

---

## 4. Typography

- Max 3 families: display, body, optional mono. Every role has a reason.
- Fluid scale via `clamp()`; token sizes only. Body 16-20px typically, measure 45-75ch, line-height 1.4-1.7.
- Display line-height 1.0-1.15; italic descenders need clearance.
- No random mixed-family emphasis; no single-word italic cliché; avoid all-caps labels everywhere.
- Use `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs where supported.
- Numeric data: `font-variant-numeric: tabular-nums`.
- Self-host WOFF2; subset; preload only critical faces; `font-display: swap`; fallback metrics; keep licenses.
- Avoid automatic Inter/Fraunces/Instrument Serif defaults unless brief justifies them.

---

## 5. Space and Layout

- 4/8pt spacing rhythm. Documented container widths and breakpoints (640/768/1024/1280/1536 start).
- Hero fits viewport; max 4 text elements; headline <=2 lines desktop; subtext <=20 words; CTA visible without scrolling; top padding capped.
- Navigation single line desktop, <=80px tall; current page marked.
- Prefer CSS Grid; no flex percentage math. All widths tested 320-1440px with no horizontal overflow.
- `min-height: 100dvh` not `100vh`; respect safe-area insets.
- Touch targets >=24px, preferably 44px; no hover-only actions.
- Vary section layout families; bento grids have exact cell counts; cards only for real hierarchy.
- Mobile page length should stay focused; collapse secondary detail.

---

## 6. Motion and Interaction

- Every animation passes a purpose test: hierarchy, feedback, storytelling or state change.
- Animate transform/opacity only. No per-frame width/height/top/left/box-shadow/blur.
- Duration bands: micro 120-220ms, component 220-400ms, page/hero 600-1000ms.
- Easing tokens; stagger 40-60ms with a cap; exits usually faster than entrances.
- Reduced motion: remove big motion; soften to <=200ms fade; keep focus/feedback. JS motion checks `matchMedia` and listens for changes.
- Pause rAF/loops when hidden/offscreen. No scroll hijacking. No fake FPS claims.
- Every interactive element needs full states (default, hover, focus-visible, active, disabled, loading, error, success, empty as applicable).
- Dialogs trap focus, close on Escape where safe, return focus to trigger; forms label above, helper/error below.

---

## 7. Accessibility

- WCAG 2.2 AA is the floor: semantics, one H1/view, landmarks, skip link, labels, alt text, keyboard, visible focus, target sizes, zoom/reflow, contrast.
- 200% zoom and 320px reflow without loss.
- Reduced motion, reduced transparency, forced colors, increased contrast supported where relevant.
- Color is never the only cue for state/error/required.
- No ARIA where native semantics suffice; no `aria-hidden` wrapping focusable content.

---

## 8. Performance

- Mobile budgets: LCP < 2.5s, INP < 200ms, CLS < 0.1.
- Hero image preloaded/eager with priority; below-fold images lazy with width/height; WebP/AVIF with alpha; no base64 bloat.
- Fonts self-hosted/subset; only critical preload; fallback metrics reduce CLS.
- Animation compositor-only; blur/backdrop-filter not on scroll-critical surfaces; pause loops hidden/offscreen.
- Test 4x CPU throttle + mobile; zero console errors; compressed/cached production assets.

---

## 9. Content and Trust

- Real names, real prices, real specs; concept/demo data clearly labelled.
- CTA says what happens; one label per intent.
- Errors: what happened + why (if useful) + how to fix. Empty states: purpose + one action.
- No lorem ipsum, Acme/Jane Doe, fake stats/awards, "Elevate your workflow", "Scroll to explore", decorative em-dashes.
- Trust: real testimonials only; clear pricing/terms; demo orders not charged.

---

## 10. Mixing Budget

- **Maximum two style treatments per page**: one structural + one surface. Three is failure.
- Valid: `Bento + subtle aurora surface in hero`; `Swiss + single kinetic heading`; `Layered Dark + glass sticky nav`; `Editorial + SVG line illustrations`.
- Invalid: `Neumorphism + Glass`; `Brutalist + Clay`; three competing depth systems; every section in a different style.
- Name the chosen combination and rejected alternatives in the Design Read.

---

## 11. Pre-Flight (must pass)

- [ ] Design Read + dials + direction named and justified.
- [ ] Style mix <=2 (one structural, one surface).
- [ ] Screen fits viewport, CTA visible, no horizontal overflow at 320-1440.
- [ ] <=3 type families, scale tokens, measure 45-75ch, no clipped descenders.
- [ ] Semantic tokens only in components; contrast AA on every state including glass/overlays.
- [ ] All applicable interaction states implemented; keyboard + focus verified; labels + errors linked.
- [ ] Reduced motion and reduced transparency honored; no blur on scrolling cards.
- [ ] Hero/LCP image optimized; lazy images have dimensions; fonts self-hosted.
- [ ] Copy has no placeholder/banned phrases; pricing/demo disclaimers accurate.
- [ ] Tests/evidence recorded; rubric score + hard gates pass.

**Precedence:** `AGENTS.md` > `DESIGN-LAW.md` > `rules/*.md` > `skills/*/SKILL.md` > `agents/*.md`.
