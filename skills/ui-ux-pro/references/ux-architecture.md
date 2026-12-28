# UX Architecture

Use before choosing colors or components. A beautiful page with unclear flow is still broken.

## 1. Brief extraction

Before designing, write down:

- **Page/screen kind:** landing, product detail, pricing, portfolio, dashboard, settings, onboarding, checkout, editorial.
- **Primary job:** one sentence describing the single action or understanding the user should leave with.
- **Audience:** context, device, motivation, domain knowledge, trust level.
- **Entry points:** organic search, paid ad, email, direct, internal link.
- **Success signal:** CTA click, signup, purchase, activation, content read, support deflection.
- **Constraints:** brand, stack, legal, accessibility, performance, localization.

If two interpretations would produce materially different layouts, ask one question. Otherwise state the Design Read and proceed.

## 2. IA and page inventory

For a new page:

| Level | Decide |
|---|---|
| Primary nav | 4-7 destinations max; labels match user vocabulary |
| Page sections | Each section answers one question in the user's decision path |
| CTA | One primary intent; secondary action only when genuinely secondary |
| Footer | Secondary navigation, legal, contact, status |
| Deep content | Move detail to dedicated pages/sections instead of stuffing the hero |

For existing UI, map every route/screen and every entry to the primary flow. Flag orphan pages, dead ends and duplicate destinations.

## 3. Core flow: discover → evaluate → decide → act → confirm → recover

Design all six moments:

1. **Discover:** clear value proposition, page title, first viewport.
2. **Evaluate:** proof, specs, comparison, pricing, examples, FAQ.
3. **Decide:** one obvious primary action; remove competing intents.
4. **Act:** short form, no unnecessary fields, visible progress.
5. **Confirm:** success state says what happened; next step is clear.
6. **Recover:** validation errors, payment failure, timeout, empty state, undo/retry.

Every CTA should have a defined destination and state after activation.

## 4. Hierarchy and cognitive load

- One H1 per page. Headings follow order.
- One primary action above the fold; supporting links look secondary.
- Group related content with spacing and alignment before adding borders or cards.
- Use progressive disclosure for advanced options, specs and long content.
- Keep mobile scroll focused: collapse secondary details, avoid repeating the same pitch.
- The hero carries at most 4 text elements: eyebrow OR brand strip (optional), headline, subtext, CTAs.
- Prefer concrete benefits and numbers people can verify over vague superlatives.

## 5. Navigation

| Model | Use when | Watch out for |
|---|---|---|
| Top bar + mobile menu | Small marketing site, 4-7 destinations | Single line desktop; <=80px height; keyboard + Escape |
| Sidebar | Product app, many destinations | Remember collapse state; highlight current route |
| Tabs | Sibling views in one context | ARIA tab pattern; keep tab state in URL when useful |
| Breadcrumbs | Deep hierarchy | Not a substitute for primary nav |
| Command palette | Power-user search/actions | Must be reachable via visible button too |

- Current page is marked visually and with `aria-current="page"`.
- Nav labels say what users get, not internal codenames.
- Mobile menu closes on route change, Escape and outside click; returns focus to trigger.
- Skip link must be first focusable element.

## 6. Forms and validation

- Label above input. Placeholder is an example, never the label.
- Keep required fields to the minimum; mark optional fields if most are optional.
- Validate on blur and submit; not on every keystroke of an unfinished value.
- Error text sits below the field, describes the fix, and is linked with `aria-describedby`.
- Show a summary at submit for multi-error forms; move focus to the summary or first error.
- Disable submit only when truly required; otherwise keep enabled and explain errors.
- Success confirms what happened and preserves next-step context.
- Autofill semantics: correct `autocomplete`, `inputmode`, `type` and `name`.

## 7. Search, filters and selection

- Search field is visible and labeled; keyboard shortcut is an enhancement.
- Provide initial state, typing results, no-results state and error state.
- No-results state suggests broader terms or popular items.
- Filters show active count, clear-all and result count; mobile filters use a drawer or sheet.
- Keep selection/filter state in URL when users may share or revisit it.
- Empty lists explain why they are empty and offer one action.

## 8. State model

Design these states for every screen and component:

| State | UX requirement |
|---|---|
| Initial/empty | Explain purpose, next action, what happens after |
| Loading | Show layout-shaped skeleton or progress; avoid blocking spinner if content can stream |
| Partial | Keep visible content usable; indicate what is still loading |
| Error | Plain-language cause + retry/recovery; no stack traces |
| Success | Confirm outcome and next step |
| Disabled | Explain why if reason is not obvious |
| Offline/lost connection | Preserve input where possible; offer retry |

## 9. Dialogs, drawers, menus

- Prefer inline disclosure over modal for non-blocking tasks.
- Use `<dialog>` or a correct focus-trapped implementation for modal content.
- Close on Escape, return focus to trigger, make background inert.
- Destructive actions require confirmation or undo; never hide cancel.
- Label close buttons; support click-outside only when no unsaved data is lost.
- Do not nest dialogs.

## 10. Commerce and trust patterns

- Pricing: show billing cadence, currency, taxes, renewal and cancel terms near the price.
- Product pages: real product imagery, dimensions/weight, compatibility, what's in the box.
- Trust: reviews/testimonials only when real; otherwise use product facts and transparent policies.
- Bag/cart: item, finish/variant, quantity, price, remove, total; empty state invites browsing.
- Checkout: guest option, clear steps, error recovery, no dark patterns.
- Concept/demo storefronts must clearly state they are concepts and that orders are demos.

## 11. Redesign protocol

1. Detect mode: greenfield, redesign-preserve or redesign-overhaul.
2. Audit current tokens, IA, content, signature patterns and analytics hooks.
3. Preserve URL slugs, primary nav labels, form field names/order, legal copy and brand marks unless explicitly approved.
4. Fix highest-leverage items first: typography → spacing → color → motion → composition → block replacement.
5. Redirect old URLs; keep anchor IDs stable or add aliases.
6. Compare before/after screenshots and conversion-path parity.

## 12. UX QA checklist

- [ ] Primary job is understood in the first viewport.
- [ ] Primary CTA visible without scrolling; secondary actions visually subordinate.
- [ ] Navigation works with mouse, keyboard and touch; mobile menu closes cleanly.
- [ ] Every form field has a visible label and error path.
- [ ] Empty, loading, error, partial and success states exist.
- [ ] Destructive actions confirm or offer undo.
- [ ] No dead links, placeholder routes or "coming soon" without explanation.
- [ ] User can recover from mistakes without reloading.
- [ ] Copy uses user language, not internal terminology.
- [ ] Analytics/event names are not silently changed during redesign.
