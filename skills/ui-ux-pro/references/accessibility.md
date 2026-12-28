# Accessibility

Accessibility is a hard gate and a craft issue. Target WCAG 2.2 AA, then test manually.

## 1. Semantic structure

- Use real landmarks: `<header>`, `<nav aria-label="Primary">`, `<main id="main">`, `<footer>`.
- One `<h1>` per page/view; headings descend logically (`h1 -> h2 -> h3`) without skipping.
- Use `<button>` for actions, `<a href>` for navigation, native controls before custom widgets.
- Use lists (`<ul>/<ol>`), `<table>` for tabular data, `<fieldset>/<legend>` for groups.
- Add a skip link as the first focusable element: `<a class="skip-link" href="#main">Skip to main content</a>`.
- Set `<html lang="en">` and `dir`; mark language changes with `lang`.
- Keep DOM order matching visual order; CSS reorder can confuse keyboard/screen readers.

## 2. Keyboard and focus

- Every interactive element reachable by Tab; activation with Enter/Space; no keyboard traps.
- Visible `:focus-visible` ring on all backgrounds (check against glass/dark and light). Never `outline: none` without replacement.
- Skip link becomes visible on focus without requiring pointer hover.
- Dialog/menu focus management:
  - move focus into dialog on open, trap within modal
  - Escape closes where appropriate
  - return focus to trigger on close
- Route changes in SPAs: move focus to main heading/view or announce title; keep focus purposeful.
- Custom widgets implement expected keys (arrows, Home/End, Escape, typeahead).
- Do not use positive `tabindex`; keep natural order.
- Access keys/shortcuts must not conflict with browser/AT; document and allow remap if single-character.

## 3. Names, labels, alt text

- Every button, link, input, select, textarea and custom control has an accessible name.
- Icon-only buttons need `aria-label`; include visible tooltip where meaning is unfamiliar.
- Inputs have `<label for>`; placeholder is not a label. Group labels via fieldset/legend.
- `alt` decisions:
  - informative image: describe content/function
  - decorative image: `alt=""` (not omitted)
  - image inside link/button: alt describes destination/action; don't repeat visible text
  - complex chart: short alt + nearby data table or description
- Avoid redundant words ("image of") and keyword stuffing.
- Link text is meaningful out of context; avoid multiple "Learn more" without accessible distinction.

## 4. ARIA discipline

- First rule: don't use ARIA if native HTML works.
- Never use ARIA to patch broken semantics; use it to supplement native behavior.
- Required ARIA: accessible names, `aria-expanded`, `aria-controls`, `aria-pressed`, `aria-current`, `aria-invalid`, `aria-describedby`, `aria-live`, `role="status"` etc.
- Do not put interactive elements inside `role="button"`; do not override `<button>` semantics with `role="link"` without full keyboard behavior.
- `aria-hidden="true"` must not wrap focusable content.
- Modals: `<dialog>` or correct `role="dialog" aria-modal="true"` + `aria-labelledby`, inert background.
- Tabs/menus/accordions follow APG patterns and test with screen reader.

## 5. Color and contrast

| Element | Minimum |
|---|---:|
| Body text | 4.5:1 |
| Large text (>=24px regular / >=18.66px bold) | 3:1 |
| Icons, inputs, focus ring, UI boundaries | 3:1 |
| Non-text state changes | Must also use icon/text/shape |

- Check every state (hover, focus, disabled, error, placeholder, selected).
- Do not rely on color alone for errors, required fields, links in body text or charts.
- Text over images needs scrim/overlay or safe area with verified contrast.
- Glass surfaces need solid/opaque fallback and contrast without blur.
- Respect `prefers-contrast: more`; enhance borders/focus if supported.

## 6. Targets, zoom and reflow

- Pointer targets >=24x24 CSS px (WCAG 2.2 AA); prefer 44x44 on touch. Space adjacent targets.
- Support 200% zoom and 400% text zoom without loss; no clipped text/controls.
- Reflow at 320 CSS px width without horizontal scrolling for content.
- Do not disable pinch zoom (`user-scalable=no` / `maximum-scale=1` banned).
- Keep content readable with increased line/letter spacing (WCAG 1.4.12).
- Images of text avoided; if unavoidable, provide alt/readable equivalent.

## 7. Motion, transparency and media

- Honor `prefers-reduced-motion: reduce` with tiering (remove big motion, shorten fades, keep feedback).
- Honor `prefers-reduced-transparency: reduce` for glass/backdrop blur.
- No flashing >3 times/second; avoid rapid zoom/parallax.
- Pause/stop/hide any auto-moving content lasting >5 seconds (carousels, tickers).
- Video/audio: captions, transcripts, pause control, no autoplay sound.
- Essential animation remains understandable without motion.

## 8. Forms and dynamic feedback

- Validate on blur/submit with accessible error summary; link fields via `aria-describedby`.
- Mark invalid fields with `aria-invalid="true"`; never rely on red border alone.
- Announce async status/errors via live regions; avoid announcing every keystroke.
- Toast confirmations use `role="status"`/`aria-live="polite"`; important errors remain inline.
- Time limits: allow extension/turn off where possible; warn before expiry.
- Preserve input on error; support autofill and password managers.

## 9. Testing matrix

Automated smoke checks (Playwright/axe or `scripts/audit.mjs`):
- missing alt, unlabeled buttons/inputs, duplicate IDs, horizontal overflow, broken images, console errors.
- heading order, landmarks, lang, title.

Manual checks:
- keyboard-only full primary flow, visible focus at every step
- dialog/menu focus trap and return
- screen reader smoke (NVDA/VoiceOver): landmarks, names, form errors, dynamic updates
- 200% browser zoom + 320px reflow
- `prefers-reduced-motion`, `prefers-reduced-transparency`, forced-colors, high-contrast
- color contrast on default/hover/focus/error states including glass surfaces

## 10. Common failures

- Div/span buttons with click handlers and no keyboard path.
- Inputs labeled only by placeholder.
- `outline: none` with no replacement; invisible focus on dark backgrounds.
- Dialogs with no focus trap/return; background scroll not locked.
- Toast-only errors, vague error phrases, input erased after validation failure.
- Low-contrast grey text on glass; red-only error cues.
- `user-scalable=no`, tiny touch targets, horizontal overflow at 320px.
- `aria-hidden` wrapping focusable content; redundant/incorrect ARIA roles.
- Motion not gated by matchMedia; scroll hijack without pause.
