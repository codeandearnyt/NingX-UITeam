# Accessibility — WCAG 2.2 AA

**Made by Nitin Sharma** · Always loaded. Hard gate.

## Structure and names
- Landmarks: header, nav, main, footer; skip link first focusable; one main.
- One H1 per page/view; sequential headings; DOM order matches visual order.
- Use native button/a/input/select; no `div onclick`.
- Accessible name for every control; labels for every input; alt for every image (`alt=""` if decorative).
- ARIA only when native HTML can't express it; never `aria-hidden` around focusable content.

## Keyboard and focus
- Tab reaches every control; Enter/Space activate; no traps; natural order (no positive tabindex).
- Visible `:focus-visible` on all backgrounds; `outline: none` alone is banned.
- Dialogs: focus in, trap, Escape closes where safe, return focus to trigger; background inert.
- Menus/tabs/accordions follow expected keys (arrows, Home/End, Escape).
- SPA route changes move focus purposefully and update title.

## Forms and feedback
- Label above input, never placeholder-as-label; helper in markup; error below.
- Validate on blur/submit; error text says what happened and how to fix; `aria-invalid` + `aria-describedby`.
- Preserve input after error; error summary moves focus to first error/summary.
- Async status via live regions; toasts are not the only confirmation for important actions.

## Visual and zoom
- Body >=4.5:1; large/UI >=3:1; non-color cues for state/error.
- Targets >=24px (44px preferred); 200% zoom and 320px reflow without loss.
- Never disable pinch zoom (`user-scalable=no`, `maximum-scale=1`).
- Reduced motion, reduced transparency, forced colors, increased contrast supported.

## Checks
- [ ] Automated smoke: alt, labels, names, duplicate IDs, overflow, console.
- [ ] Manual keyboard-only primary flow; focus visible and returned.
- [ ] Dialog/menu focus trap + Escape + return.
- [ ] Screen-reader smoke on landmarks, names, errors, live updates.
- [ ] Contrast every state; glass/overlays included.
- [ ] 200% zoom, 320px reflow, forced-colors verified.
