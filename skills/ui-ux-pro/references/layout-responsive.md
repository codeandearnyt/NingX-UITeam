# Layout and Responsive

Layout is hierarchy made visible. Decide composition and rhythm before adding surface decoration.

## 1. Spacing and rhythm

- Use a 4/8pt scale: `4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128`.
- Section vertical padding via `clamp()`, e.g. `clamp(3.5rem, 8vw, 7rem)`.
- Consistent gaps within a group; larger gaps between groups; largest gaps between sections.
- Align to a shared grid; check optical alignment for icons, italic text and round shapes.
- Avoid arbitrary margins on one-off elements. Add tokens or components instead.

## 2. Grid and containers

- Define container widths: narrow (`~46rem`), content (`~72rem`), wide (`~90rem`), fluid full-bleed.
- Use CSS Grid for 2D layouts; don't use percentage flex math (`calc(33% - 1rem)`).
- Standard breakpoints: 640 / 768 / 1024 / 1280 / 1536. Add breakpoints only from content pressure.
- Use `grid-template-columns: repeat(auto-fit, minmax(min(18rem, 100%), 1fr))` for simple card sets.
- Content max-width for prose; full-bleed only for visuals or deliberate moments.
- Container queries can adapt components to their slot; use them for reusable cards/sidebar widgets.

## 3. Hierarchy and composition

- One dominant element per section; everything else supports it.
- Alternate layout families: split hero, editorial stack, bento, full-bleed media, index/list, comparison, quote, CTA. Do not repeat the same image-left/text-right row endlessly.
- Use whitespace to group; avoid wrapping everything in cards. Cards only when elevation/interaction communicates hierarchy.
- Alignment is intentional: left-aligned reading content is default; centered only for short, symmetrical moments.
- Avoid decorative numbers/eyebrows unless content is a real sequence or index.
- Every section should be understandable in a quick scan: heading, supporting line, one clear block/visual.

## 4. Hero rules

- Fits the initial viewport on common desktop and mobile sizes; primary CTA visible without scroll.
- Max 4 text elements: eyebrow OR brand strip (optional), headline (<=2 lines desktop), subtext (<=20 words, <=4 lines), CTAs (1 primary + max 1 secondary).
- No tiny tagline below CTAs, no trust logo row inside hero, no feature bullet list in hero.
- Top padding capped (~6rem desktop max; do not float content mid-viewport).
- Plan type scale with the hero asset; long headlines reduce size, not cause 4-line wrap.
- Hero visual must have meaningful alt/role and an LCP strategy.

## 5. Navigation

- Single line on desktop; height <=80px (default 56-72px).
- Brand at start; primary links center/left; actions end. Keep 4-7 primary links.
- Current page marked with `aria-current` + visual state.
- Mobile: hamburger/compact menu; no hover-only dropdowns; close on route change/Escape/outside click.
- Sticky nav must not obscure anchor targets: use `scroll-padding-top`.
- At narrower desktop widths, collapse secondary links before letting wrap.

## 6. Bento grids

- Exact cell count equals content count; no empty cells at the end or middle.
- Vary cell sizes and visual weight; anchor with one large cell and supporting smaller ones.
- Each tile has one idea; avoid repeating identical text-card tile rhythm.
- Give 2-3 tiles real visual variation: imagery, product cutout, data, gradient, interactive demo.
- Define explicit mobile stack order; do not rely on grid auto-placement surprises.

## 7. Responsive mechanics

- Mobile-first CSS; use `min-width` media queries or fluid layouts.
- Use `min-height: 100dvh` not `100vh` for full-height sections (mobile browser chrome).
- Respect safe areas: `env(safe-area-inset-*)` for fixed bottom bars and notches.
- Touch targets: >=24px minimum, 44px preferred; spacing between targets.
- Pointer media: `@media (hover: hover) and (pointer: fine)` for hover effects; never hide essential actions behind hover.
- Typography uses `clamp()`; avoid fixed pixel headings that overflow at 320px.
- Images: `max-width: 100%; height: auto`; use `object-fit` with explicit aspect ratio.
- Tables: responsive strategy (horizontal scroll wrapper, priority columns, or card stack); never clip content.
- Mobile scroll: cut duplicate pitch sections or collapse detail if page exceeds ~4-5 screens of marketing before the CTA.
- Test 320px reflow and 200% zoom; content must not require two-dimensional scrolling.

## 8. RTL, localization, print

- Prefer logical properties: `margin-inline`, `padding-block`, `inset-inline-start`.
- Set `dir="rtl"` on html/nav; mirror directional icons; do not mirror media.
- Allow 1.5x label expansion; test long German/Spanish strings.
- Print: hide chrome/nav/backgrounds, show readable text and links; avoid page-break inside cards.

## 9. Responsive QA matrix

Test at least:

| Viewport | Focus |
|---|---|
| 1440 x 900 | Composition, max-widths, nav single line |
| 1280 x 800 | Hero fold, grid breakpoints |
| 768 x 1024 | Tablet: 2-col vs 1-col transitions, nav collapse |
| 390 x 844 | Mobile: touch targets, wrap, menu, no overflow |
| 320 x 640 | Reflow, long labels, scroll width |
| 200% zoom | Text/controls remain usable; no clipped content |

Check: `document.documentElement.scrollWidth <= window.innerWidth`, no clipped focus rings, no accidental horizontal scroll from transforms/negative margins, no fixed-height text containers.

## 10. Common layout bugs

- `100vh` hero jumping on mobile; use `100dvh`.
- Sticky/fixed header covering anchors; add scroll padding.
- Grid children with `min-width: auto` causing overflow; use `min-width: 0`.
- Huge display text on long headlines; 4-line hero.
- Nav wrapping to two lines at 1024px.
- Card soup: every block is a rounded shadowed card.
- Empty bento hole or one-sided repetition.
- Absolute-positioned elements overlapping content at other widths.
- Touch target cramped under 24px, or hover-only dropdown on touch.
- Text over hero image without scrim/contrast check.
