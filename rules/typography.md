# Typography

**Made by Nitin Sharma** · Always loaded.

## Roles
- At most **3 families**: display, body, optional mono/serif accent. Each has a reason.
- Prefer variable fonts. Self-host WOFF2, subset, `font-display: swap`.
- Preload only 2-3 critical faces; keep licenses in the repo.

## Scale and readability
- Fluid scale with `clamp()`; 7-9 active sizes maximum, driven by tokens.
- Body usually 16-20px, line-height 1.4-1.7; measure 45-75ch.
- Display line-height 1.0-1.15; tracking negative at large sizes (-0.02 to -0.04em).
- Labels/small caps tracking positive (+0.06 to +0.12em); no all-caps paragraphs.
- `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs where supported.
- No text below 12px; no text below 14px in touch controls.

## Display discipline
- Hero headline <=2 lines desktop; long headlines reduce size, do not wrap to four lines.
- Italic display words with descenders (`y g j p q`) get line-height >=1.1 and bottom clearance.
- Avoid single-word italic/serif accent in a sans headline unless the brief owns that editorial voice.
- Do not mix families for emphasis; use weight/italic/color consistently.

## Loading and fallbacks
- Fallback stack includes system UI fonts; tune `size-adjust`, `ascent-override`, `descent-override` against the webfont.
- Critical text must remain readable while webfont loads.
- Do not fake bold/italic; load real weights or choose another family.

## Checks
- [ ] <=3 families; every role justified.
- [ ] Sizes come from tokens; no ad-hoc sizes.
- [ ] Measure 45-75ch; body leading 1.4-1.7.
- [ ] Headlines wrap intentionally at 320/390/768/1440.
- [ ] Italic descenders not clipped; no widows.
- [ ] Numeric data uses `tabular-nums`; punctuation renders in fallback.
- [ ] Self-hosted subset fonts, critical preload only, license included.
- [ ] Text contrast AA on every surface including glass.
