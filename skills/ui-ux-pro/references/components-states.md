# Components and States

A component is not finished until every state it can enter is designed and implemented.

## 1. State matrix

| State | Visual/interaction requirement | Accessibility |
|---|---|---|
| Default | Clear affordance, readable label, consistent tokens | Accessible name, correct role |
| Hover | Subtle enhancement; not the only cue | Pointer-only; no essential info |
| Focus-visible | High-contrast ring with offset, never clipped | Keyboard reachable, logical order |
| Active/pressed | Tactile feedback (scale/translate <=2%), no layout shift | `aria-pressed` only if toggle |
| Disabled | Muted but readable; cursor not-allowed optional | Use real `disabled`; explain if non-obvious |
| Loading | Spinner/skeleton matching layout; block duplicate submit | `aria-busy`, live status |
| Error | Red/icon + text; field border + message | `aria-invalid`, `aria-describedby` |
| Success | Confirmation icon/text; consistent vocabulary | Live region where async |
| Empty | Explanation + one action; preserved layout | Accessible heading + action |

If a component doesn't support a state (e.g. static badge), don't fake it. But do not omit loading/error/empty for data-driven components.

## 2. Buttons and links

- One primary CTA per screen; secondary as ghost/outline/text.
- Label says outcome, max ~4 words; must fit one line desktop.
- Button = action; link = navigation. Do not style a button as a link or vice versa.
- Icon-only buttons need `aria-label` + tooltip if meaning is not universal.
- Minimum target 24px (44px preferred); keep spacing between adjacent actions.
- Destructive actions use danger styling + confirmation/undo, never icon-only without label.
- Loading: preserve button width; show spinner + text ("Saving..."); disable duplicates.
- No duplicate CTA intent labels across the page.

## 3. Forms

- Label visible above input; placeholder is example only; `for`/`id` connected.
- Field order: label → input → helper/error. Keep helper in markup and reserve space.
- Validate on blur/submit; don't scream while user is typing first character.
- Error text: specific fix; `aria-invalid="true"` + `aria-describedby` pointing to message id.
- Required vs optional: mark optional if most fields optional; never use color alone.
- Use correct `type`, `inputmode`, `autocomplete`, `name`.
- Group related controls with `<fieldset>`/`<legend>` or proper roles.
- On submit error, move focus to summary/first error; preserve user input.
- Success confirms outcome; don't reset without explanation.

## 4. Selects, checkboxes, radios, toggles

- Native controls first; custom widgets must implement keyboard + ARIA fully.
- Custom select/listbox: Enter/Space open, arrows move, Enter select, Esc close, typeahead, focus return.
- Checkbox = independent boolean; switch/toggle = immediate setting; radio = exclusive choice.
- Toggle needs visible label and `aria-pressed`/`role="switch"` + `aria-checked`.
- Group labels for radio/checkbox sets; errors apply to the group.

## 5. Dialogs and drawers

- Prefer `<dialog>` or a tested focus-trapped primitive unless the project has a design system dialog.
- Modal has accessible name (`aria-labelledby`) and optionally description.
- Focus moves inside on open; Tab stays within; Escape closes (unless destructive confirmation explicitly requires choice).
- Return focus to the triggering element on close.
- Background inert/scroll locked; no nested dialogs.
- Click-outside closes only when no unsaved data; destructive dialogs require explicit action.
- On mobile, long dialogs may be full-height sheets; keep close reachable and scrollable content.

## 6. Menus, tabs and accordions

- Menu button has `aria-expanded`, `aria-controls`; menu supports arrow keys, Escape, focus return.
- Tabs: roving tabindex, arrow keys, `role="tablist/tab/tabpanel"`, selected state; URL sync if useful.
- Accordion: button headers with `aria-expanded` + `aria-controls`; animate height via grid `0fr -> 1fr` or limited technical equivalent; no content clipped.
- FAQ: one or multiple open? Decide; keyboard toggles; content remains readable.

## 7. Tables and lists

- Real `<table>` with `<thead>`, `<th scope>` for data; captions/aria-label where useful.
- Sticky header on long tables; horizontal scroll wrapper for narrow screens with visible affordance.
- Long lists (>5 items) need search/filter/grouping/pagination, not endless undifferentiated rows.
- Row actions: accessible names that include row context ("Remove iPhone 18 Pro").
- Empty/loading/error row states inside the table region.

## 8. Search, autocomplete and command palette

- Visible labeled search entry; `role="search"` on form if appropriate.
- Results announce count via live region; keyboard navigation; Escape closes.
- No-results message suggests alternative terms; clear button resets.
- Command palette (`Ctrl/Cmd+K`) is an enhancement, not the only way to search.
- Debounce input reasonably; cancel stale requests; show loading and error.

## 9. Toasts, alerts, notifications

- Toasts are transient confirmation; important errors must stay inline/persistent too.
- Use `role="status"`/`aria-live="polite"` for non-urgent; `alert` for urgent.
- Never move focus to a toast automatically; keep dismiss accessible.
- Do not stack infinite toasts; dedupe and set sensible timeout (pause on hover/focus).
- Confirm exact change; pair with undo where destructive.

## 10. Tabs, steppers, wizards

- Show current step, total steps, completed/upcoming states; allow back when safe.
- Validate per step or at submit with clear error summary.
- Don't lose entered data on back/forward; persist draft if flow is long.
- Make the final action explicit ("Place order", not "Next").

## 11. Skeletons and loading

- Skeleton shape matches final layout; no shimmer if it distracts or hurts low-end performance.
- Prefer progressive loading: show usable content while secondary areas load.
- Use `aria-busy="true"` on loading regions; avoid announcing every skeleton.
- No fake progress percentage without real measurement.

## 12. Feedback and recovery

- Destructive: confirm or offer undo; never irreversible one-click delete without warning.
- Validation prevents errors; recovery lets users fix them.
- Show character counts for constrained fields only when near limit.
- Autosave with visible status ("Saved just now") when forms are long.

## 13. Pre-ship component checklist

- [ ] All applicable states implemented and visually checked.
- [ ] Keyboard, focus-visible, Enter/Space/Escape behavior verified.
- [ ] Accessible names/labels/aria pass automated + manual smoke test.
- [ ] Loading prevents double submit; errors preserve input.
- [ ] Touch targets meet minimum; hover enhancements don't hide actions.
- [ ] No layout shift during state changes; width preserved for loading labels.
- [ ] Copy matches action outcome vocabulary.
- [ ] Empty/error states have one clear next action.
- [ ] Dialogs return focus and lock background scroll correctly.
