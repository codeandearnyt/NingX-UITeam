# Color and Materiality

Color is hierarchy and meaning, not decoration. Pick a deliberate family, lock it, then check contrast.

## 1. Build the palette

Start with 4-6 named values:

- 2-3 neutrals for background/surfaces
- 1 text color (not pure black/white unless justified)
- 1 primary accent
- semantic success/warning/danger/info (can reuse hues but keep meaning clear)

Pick a family from the brief rather than defaulting. For premium consumer, rotate away from warm beige + brass + oxblood + espresso. Prefer cold luxury, forest, black + tan, cobalt + cream, terracotta + slate, olive + brick + paper or monochrome + single pop when the brand leaves it open.

Use `oklch()` for perceptually even ramps when supported, with hex fallbacks:

```css
:root {
  --bg: #05070d;
  --surface-1: #0a0e18;
  --surface-2: #101522;
  --text: #f2f4fb;
  --text-muted: #a7acc0;
  --accent: #0a84ff;             /* accent text/icons on dark */
  --accent-fill: #0071e3;        /* button fill with white text: 4.7:1 */
  --accent-fill-hover: #0066cc;  /* hover fill with white text: 5.57:1 */
  --accent-hover: #64d2ff;       /* non-text hover/glow */
  --accent-contrast: #ffffff;
  --success: #30d158;
  --warning: #ffd60a;
  --danger: #ff453a;
}
```

Use semantic tokens (`--surface-1`, `--text-muted`, `--border`) in components, not raw palette values. That is what makes dark/light and brand swaps possible.

## 2. Contrast and accessibility

| Content | Minimum |
|---|---:|
| Body text | 4.5:1 |
| Large text (>=24px regular / >=18.66px bold) | 3:1 |
| UI boundaries, icons, focus indicators | 3:1 |
| Disabled text | Exempt from WCAG but still must be readable; do not hide essential info |

Check normal and hover/active states, placeholders, error text, focus rings, borders on glass and text over images. Use `scripts/contrast.py` or a browser contrast audit.

Never rely on color alone: pair error, success, active and chart states with icon, label, shape or text.

## 3. Accent lock

- One accent color across the page; same accent for links/primary buttons/selected states.
- Filled controls must use a shade that passes 4.5:1 with the label; keep a separate brighter shade for text/icons on dark if needed.
- 60-30-10: neutral base ~60%, secondary surface ~30%, accent <=10%.
- Saturated accent on large surfaces is tiring; reserve it for actions, focus, data highlights.
- Avoid rainbow gradients and generic purple/cyan "AI glow" unless the brand explicitly owns it.
- If brand accent is purple/violet, use it intentionally with harmonized neutrals, not as random glow.

## 4. Dark and light themes

- Design both from semantic tokens; dark mode is not an inverted light theme.
- Dark surfaces: avoid pure black; use near-black with subtle blue/neutral tint; borders carry structure.
- Light surfaces: use off-white/grey layering rather than stark white + heavy black.
- Text on dark should not be pure white for long reading; test visual comfort and contrast.
- One theme per page by default; do not flip theme mid-page unless the concept is explicit.
- Check images, shadows, glass, charts and focus rings in both themes.

## 5. Surfaces, elevation and shape

- Use spacing/grouping before cards. Cards must express real hierarchy.
- Tinted shadows: shadow color derives from background/foreground hue, not pure black on light.
- Elevation levels 0-3 max; document what each means.
- Radius system: one documented rule. Example: controls 12-16px, cards 18-28px, pills full round; avoid random mixing.
- Borders: 1px subtle on dark, slightly stronger on light; use highlight/inset line for glass edges.
- Gradients: purposeful (depth, surface lighting, brand mood) and restrained; check banding and contrast.
- Noisy textures stay subtle and must not hurt text legibility or performance.

## 6. Glassmorphism / liquid-glass honest approximation

There is no official web CSS package for Apple Liquid Glass; it is an Apple-platform material. On the web, call it a glass approximation built from translucent fill, layered borders, highlights and optional backdrop blur.

```css
.glass {
  position: relative;
  isolation: isolate;
  border-radius: var(--radius-lg, 28px);
  border: 1px solid rgba(255, 255, 255, .18);
  background: linear-gradient(180deg, rgba(24, 30, 48, .88), rgba(10, 13, 24, .94));
  box-shadow: inset 0 1px 0 rgba(255,255,255,.22), 0 24px 60px -28px rgba(0,0,0,.8);
}
/* Optional blur only where performance allows; never on scrolling cards. */
@media (prefers-reduced-transparency: no-preference) {
  .glass--blur {
    background: linear-gradient(180deg, rgba(24,30,48,.62), rgba(10,13,24,.72));
    -webkit-backdrop-filter: blur(18px) saturate(160%);
    backdrop-filter: blur(18px) saturate(160%);
  }
}
@media (prefers-reduced-transparency: reduce) {
  .glass, .glass--blur { -webkit-backdrop-filter: none; backdrop-filter: none; background: var(--surface-1); }
}
```

Rules:
- Always keep a solid/opaque fallback and readable contrast without blur.
- Use blur sparingly, not on scroll-critical surfaces, large lists or every card.
- Do not animate blur radius or backdrop-filter per frame.
- Avoid low-contrast grey text on translucent glass; add a darker scrim or raise opacity.

## 7. Neumorphism

- Soft shadows alone are low-contrast and fail UI boundaries; add borders, text contrast and strong focus rings.
- Define shadows as inset/raised states with a clear tested contrast ratio.
- Test both light and dark, and forced-colors mode. Avoid using neumorphism for tiny text controls.

## 8. Imagery, iconography and texture

- Use real product imagery with alpha transparency; never fake screenshots with divs or ship black-background cutouts.
- Provide alt text for informative images; decorative images use `alt=""`.
- Icons: one library/family per project, consistent stroke width and sizing; icon-only buttons need accessible names.
- Product cutouts scale with width/height set; use `loading="lazy"` below fold and preload the LCP image.
- Empty states, illustrations, noise and gradients must serve comprehension, not fill space.

## 9. Audit checklist

- [ ] 4-6 named base colors; accent locked across all sections.
- [ ] Semantic tokens used in components; no scattered raw hex.
- [ ] Body text >=4.5:1; large/UI >=3:1 in default + hover/focus states.
- [ ] Color is never the only state cue.
- [ ] Dark/light themes both designed and tested.
- [ ] Shape/elevation system documented and consistent.
- [ ] Glass has solid fallback + reduced-transparency support; blur not on scroll path.
- [ ] Neumorphism has borders/focus rings and passes contrast.
- [ ] Real images with alpha; icons consistent; alt text present.
- [ ] No default AI-purple, warm-beige+brass or generic gradient glow unless brand-justified.
