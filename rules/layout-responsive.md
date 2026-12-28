# Layout and Responsive

**Made by Nitin Sharma** · Always loaded.

## Grid and rhythm
- 4/8pt spacing scale; document containers and breakpoints (640/768/1024/1280/1536 start).
- CSS Grid first; no flex percentage math. `min-width: 0` on grid/flex children that can shrink.
- Section padding via spacing tokens; consistent vertical rhythm.
- Vary layout families; avoid repeating the same split row.
- Bento grids: exact cell count = content count; one dominant tile, varied visual weight.

## Hero and navigation
- Hero fits initial viewport; max 4 text elements; headline <=2 lines desktop; subtext <=20 words; CTA visible.
- Top padding capped; no trust strip/tagline stuffing in hero.
- Nav single line desktop <=80px; current route marked; mobile menu closes on route change/Escape/outside click.
- Anchor targets use `scroll-padding-top` so sticky nav doesn't cover them.

## Responsive mechanics
- Mobile-first; fluid type with `clamp()`.
- `min-height: 100dvh` not `100vh`; respect safe-area insets.
- Touch targets >=24px (44px preferred); hover enhancements only under `(hover:hover) and (pointer:fine)`.
- Prefer logical properties (`margin-inline`, `padding-block`, `inset-inline-start`); support RTL.
- Tables use scroll wrappers or priority columns; never clip.

## Width ladder
- Test 320, 390, 768, 1280, 1440 and 200% zoom.
- `scrollWidth <= innerWidth`; no clipped focus rings; no fixed-height text boxes.
- Mobile marketing pages stay focused; collapse secondary detail before the primary CTA gets buried.

## Checks
- [ ] No horizontal overflow at 320/390/768/1280/1440.
- [ ] Hero fits viewport; CTA visible; nav single line <=80px.
- [ ] Touch targets >=24px; no hover-only actions.
- [ ] Grid/containers documented; breakpoints limited.
- [ ] Bento exact cells, section composition varied.
- [ ] RTL/reflow/200% zoom intact.
