# UI Ship Checklist

**Made by Nitin Sharma** · Use with `skills/ui-ux-pro/references/` references and `rules/`.

## Direction
- [ ] Design Read + dials + direction block written.
- [ ] One structural style + at most one surface style.
- [ ] Rejected alternatives named.

## Structure and content
- [ ] Semantic HTML; one H1; landmarks; skip link.
- [ ] Hero fits viewport; CTA visible; <=4 text elements.
- [ ] Real copy, pricing, demo disclaimers; no placeholders/lorem.
- [ ] States: empty, loading, error, success, partial/disabled where relevant.

## Visual and type
- [ ] 320/390/768/1280/1440 widths without overflow.
- [ ] 4/8pt spacing; documented containers/radius/elevation.
- [ ] <=3 font families; scale tokens; measure 45-75ch; no clipped descenders.
- [ ] One accent; semantic tokens; contrast AA on every state including glass/overlays.
- [ ] Glass/neumorphism fallbacks; no blur on scroll-critical cards.

## Interaction and a11y
- [ ] Keyboard-only primary flow works; focus visible; dialogs trap/return focus.
- [ ] Labels above inputs; errors linked; input preserved after error.
- [ ] Touch targets >=24px (44px preferred); no hover-only actions.
- [ ] 200% zoom + 320px reflow; reduced motion + transparency + forced colors.

## Motion and performance
- [ ] Every animation motivated; transform/opacity only; timing tokens.
- [ ] Reduced-motion tiers for CSS and JS; loops pause hidden/offscreen.
- [ ] Hero image preload; lazy images with dimensions; no base64 bloat.
- [ ] Fonts self-hosted/subset/preload critical only; fallback metrics.
- [ ] LCP <2.5s / INP <200ms / CLS <0.1 target; 4x CPU test; zero console errors.

## Security and release
- [ ] No secrets in client/git; dynamic HTML escaped; forms server-validated.
- [ ] Security headers live; `.env`/tokens/config return 404/403.
- [ ] Evidence saved: screenshots, scripts, before/after, known limits.
