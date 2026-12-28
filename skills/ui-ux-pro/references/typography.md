# Typography

Typography carries most of the personality and most of the usability. Decide roles first, then scale.

## 1. Family roles

Use at most **2-3 families**:

| Role | Purpose | Notes |
|---|---|---|
| Display | H1/H2, hero, campaign moments | Can be distinctive; use 1-2 weights |
| Body | paragraphs, UI labels, buttons | Highly legible at 15-18px; full weight range |
| Mono (optional) | code, metrics, technical labels | Use sparingly; not for normal body copy |
| Serif (optional) | editorial accent | Only when the brief justifies it |

Pair by contrast, not duplication: geometric/grotesk display + humanist body; or serif display + clean sans body. Do not mix three competing sans families.

Avoid defaults unless the brief calls for them:
- Inter as unexamined default (fine for neutral tools or accessibility-first specs)
- Instrument Serif / Fraunces as automatic "editorial" choices
- single-word italic accent inside an otherwise sans headline
- switching font family for emphasis; use weight/color/italic of the same family

## 2. Scale and rhythm

- Fluid scale with `clamp()`; body 16-20px; scale ratio roughly 1.125-1.333.
- Limit to 7-9 active sizes. Use tokens, not one-off font sizes.
- Display: line-height 1.0-1.15; body: 1.5-1.65; labels: 1.2-1.4.
- Headline tracking negative at large sizes (-0.02 to -0.04em); body normal; small uppercase labels positive (+0.06 to +0.12em).
- Measure 45-75ch for body; tighter (35-55ch) for lead/hero subtext.
- Section rhythm matters: don't set every heading to the same size.

Example token scaffold:

```css
:root {
  --text-xs: clamp(.75rem, .72rem + .15vw, .8125rem);
  --text-sm: clamp(.875rem, .84rem + .18vw, .9375rem);
  --text-base: clamp(1rem, .96rem + .2vw, 1.0625rem);
  --text-lg: clamp(1.125rem, 1.06rem + .32vw, 1.25rem);
  --text-2xl: clamp(1.5rem, 1.3rem + 1vw, 2rem);
  --text-4xl: clamp(2.25rem, 1.7rem + 2.6vw, 3.75rem);
  --text-display: clamp(2.75rem, 1.85rem + 4.2vw, 5.5rem);
}
```

## 3. Display and hero constraints

- Hero headline max 2 lines desktop, ideally 3-8 words; subtext <=20 words and <=4 lines.
- Plan font size and hero asset together; do not start at 6-8xl when the headline is long.
- Italic display words with descenders (`y g j p q`) need line-height >=1.1 and ~0.08em bottom clearance. Test at mobile widths.
- Avoid widows/orphans with `text-wrap: balance` on headings and `text-wrap: pretty` on paragraphs.
- Do not set display text in all caps unless the brand is explicitly built around it.

## 4. Emphasis and OpenType

- Emphasis uses weight, size, spacing or a single accent, chosen once for the page.
- Prefer same-family bold/italic over mixing serif into sans (or vice versa).
- Prices, tables, counters: `font-variant-numeric: tabular-nums lining-nums`.
- Enable `font-kerning: normal`; avoid disabling ligatures globally.
- Check punctuation and math symbols render in the chosen font; test fallback for `×`, `→`, `·`, curly quotes.
- Do not fake bold/italic. Load the real weight or choose another face.

## 5. Loading and fallback

- Self-host WOFF2; subset to the scripts/characters actually used. Latin subsets are typically small.
- Keep license files with redistributed fonts.
- `font-display: swap`; preload only 2-3 critical faces and only when they render above the fold.
- Variable fonts cover weight ranges in one file; verify the axis exists before declaring `font-weight: 400 800`.
- Define a readable fallback stack: `"Brand", "SF Pro Text", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`.
- Reduce CLS with fallback metrics (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`) tuned against the webfont.
- Keep preloaded font count low; each font blocks bytes and competes with the hero image.

## 6. Font pairing starting points

| Brief | Display | Body | Optional mono |
|---|---|---|---|
| Premium consumer / Apple-like | Sora / Cabinet Grotesk | Manrope | JetBrains Mono |
| Modern SaaS / technical | Geist / Satoshi | Inter / Manrope | Geist Mono / JetBrains Mono |
| Editorial / publication | Instrument Serif / Newsreader | Source Serif 4 / Manrope | IBM Plex Mono |
| Luxury / heritage | Cormorant Garamond / Canela | Source Sans 3 | IBM Plex Mono |
| Playful consumer | Outfit / Fraunces | DM Sans | Space Mono |

Choose from the brief and brand assets, not from habit. Rotate families across projects.

## 7. Audit checklist

- [ ] <=3 families; every role has a job.
- [ ] Font sizes come from a documented scale.
- [ ] Body measure 45-75ch; line-height 1.5+.
- [ ] Display line-height safe; no clipped italic descenders.
- [ ] Emphasis does not mix random families or overuse single-word italics.
- [ ] Headlines wrap intentionally at 320/390/768/1440 widths.
- [ ] No faux bold/italic; loaded weights match CSS.
- [ ] Numeric data uses tabular numbers.
- [ ] Fonts self-hosted + subset + preloaded only when critical.
- [ ] Fallback stack renders without layout breakage and minimal shift.
- [ ] Licenses present; WOFF2 optimized.
- [ ] Text contrast checked against every surface, including glass.
