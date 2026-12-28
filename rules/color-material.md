# Color and Material

**Made by Nitin Sharma** · Always loaded.

## Palette and tokens
- 4-6 base colors with semantic tokens (`bg`, `surface-1`, `surface-2`, `text`, `text-muted`, `accent`, status).
- Components consume semantic tokens; no raw hex in component code.
- One accent hue per page; status hues are functional. 60-30-10 neutral/surface/accent balance.
- One theme per page by default; dark/light both designed, never `filter: invert()`.

## Contrast
- Body text >=4.5:1; large text and meaningful UI >=3:1.
- Check default, hover, focus, active, disabled, error, placeholder, overlay/glass.
- Color is never the only cue for state, required fields or errors.

## Surfaces
- Shadows tinted to background hue; elevation levels 0-3 documented.
- Radius system documented; no arbitrary mixing.
- Borders/surfaces carry structure in dark mode; avoid pure black backgrounds.
- Avoid default warm beige+brass luxury palettes and generic purple AI glow unless brand-specific.

## Glass (honest web approximation)
- Use translucent layered fill + border/highlight over a background with depth.
- Provide solid fallback and `prefers-reduced-transparency` override.
- No blur/backdrop-filter on scrolling cards or large lists; small fixed overlays only if needed.
- Never call it official Apple Liquid Glass; label as web glass approximation.

## Neumorphism
- Soft shadows alone fail UI boundaries. Add borders, focus rings and contrast validation.
- Do not use for tiny text controls or low-vision-critical actions.

## Imagery and icons
- Real images with alpha transparency; no black-box cutouts or fake div screenshots.
- One icon family per project, consistent stroke; icon-only buttons need accessible names.
- Use `width`/`height`, lazy below fold, preload hero; no base64 bloat.

## Checks
- [ ] Semantic tokens everywhere; accent locked.
- [ ] Contrast AA across states, glass and overlays.
- [ ] Theme designed, elevation/radius documented.
- [ ] Glass/neumorphism fallbacks and performance guard.
- [ ] Real imagery, consistent icons, alt text present.
