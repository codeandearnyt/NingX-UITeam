# Design Quality

**Made by Nitin Sharma** · Always loaded.

## The sequence

1. **Design Read:** page kind, audience, vibe, primary job. Set `DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`.
2. **Direction:** choose one structural style + at most one surface treatment from `DESIGN-LAW.md`; name the rejected alternatives.
3. **Tokens before components:** color, type, space, radius, elevation, focus ring, motion, breakpoints.
4. **Structure before decoration:** semantic HTML, real content, hierarchy first.
5. **States before polish:** default, hover, focus-visible, active, disabled, loading, error, success, empty.
6. **Verify before done:** widths, keyboard, contrast, reduced motion, console, performance.

## Quality floor

- One dominant element per section; one primary CTA intent; labels name the outcome.
- Hero fits the viewport; nav fits one line desktop.
- Section composition varies; bento cells equal content count; cards only when elevation means hierarchy.
- All interactive states are visible and tested.
- Empty, loading and error states exist for every async/collections surface.
- Real content only: names, prices, limits, demo disclaimers.
- Evidence reported with `Changed / Verified / Left`.

## Mechanical rules (enforced by `hooks/ui-guard.py`)

- `D-01` No hex literals in component CSS/JSX/HTML outside token files.
- `D-02` No more than two style-direction declarations in one file.
- `D-03` No `outline: none` without a visible focus replacement in the same file.
- `D-04` No `transition: all` / `transition-all`.
- `D-05` No animation/transition without a `prefers-reduced-motion` path in the same file.
- `D-06` No `<img>` without `alt`.
- `D-07` No `<input>`/select/textarea without a label/aria-label.
- `D-08` No `<div onclick>` as a button.
- `D-09` No hardcoded secret patterns in client code.
- `D-10` No placeholder/banned copy (`lorem ipsum`, `Acme`, `Elevate your workflow`, `href="#"`).

Some checks only run in non-token code files. A README or reference file may mention a banned phrase; code may not ship it.
