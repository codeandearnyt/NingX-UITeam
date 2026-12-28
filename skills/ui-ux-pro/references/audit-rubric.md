# Audit Rubric and Report

Use this for final QA and for review-only requests. Evidence over taste.

## 1. Scoring (100 points)

| Category | Weight | What earns points |
|---|---:|---|
| UX, IA and flow clarity | 20 | Clear primary job/CTA, coherent IA, complete states, low friction, trust |
| Visual craft, layout and hierarchy | 20 | Intentional composition, spacing rhythm, strong hierarchy, no template feel |
| Typography | 15 | Deliberate pairing, consistent scale, safe wrapping, readable measure, good loading |
| Accessibility | 15 | Semantics, keyboard, focus, contrast, labels, zoom/reflow, reduced motion/transparency |
| Motion and interaction | 10 | Motivated motion, timing/easing, feedback, reduced-motion tiering, 60fps |
| Responsive and mobile | 10 | No overflow, touch targets, sensible collapse, 320px reflow, mobile nav |
| Performance | 5 | LCP/CLS budgets, lazy images, fonts, budgets, no errors |
| Content, trust and conversion | 5 | Real copy, clear pricing/CTAs, no filler or AI-slop wording |

Score each category only on evidence. If a category does not apply (e.g. no commerce), redistribute its points proportionally or mark n/a and adjust denominator.

## 2. Bands

- 90-100: ship; only minor polish left.
- 80-89: good; fix P1 issues before calling it done.
- 60-79: needs work; noticeable hierarchy/UX/a11y/perf gaps.
- <60: rework core direction or structure.

## 3. Hard gates (any failure invalidates score)

Stop and fix before delivery if any are true:
- keyboard trap or primary action unreachable by keyboard
- missing visible focus indicator on a key control
- contrast failure on body/key text or controls
- horizontal overflow at a supported viewport (e.g. 390/320px)
- broken empty, loading or error state on a core flow
- console error, unhandled exception, broken asset or dead primary link
- no reduced-motion handling when non-trivial motion exists
- lorem ipsum / placeholder identity / fake metrics shipped as real
- destructive action without confirmation or undo

## 4. Review procedure

1. **Automated smoke:** run `scripts/audit.mjs <url>` (or Playwright) for console errors, broken images, missing alt/names/labels, duplicates, overflow; run `scripts/contrast.py` on token pairs.
2. **Matrix screenshots:** `scripts/screenshot-matrix.mjs <url>` at 1440/1280/768/390 and reduced motion.
3. **Manual keyboard journey:** Tab/Shift+Tab through primary flow; check focus visible, dialogs trap/return, menus close.
4. **State audit:** open dialogs, forms, search, bag, empty/loading/error states; verify recovery.
5. **Responsive/zoom:** 200% zoom, 320px width; check reflow and no clipping.
6. **Performance:** Lighthouse mobile or Playwright navigation timing; 4x CPU scroll test; verify compression/cache live.
7. **Content read:** read every visible string; remove placeholder, vague errors, duplicate CTA labels.
8. **Report** using the template below.

## 5. Finding format and priority

For each finding:
- **Priority:** P0 blocks ship, P1 fix before polish, P2 nice-to-have
- **Evidence:** selector/screenshot/metric, not opinion
- **Why it matters:** user impact
- **Fix:** concrete change

Example:
> **P1 — Mobile CTA below fold.** At 390px the `Add to bag` button sits below the hero viewport (y=910). Users must scroll to discover the primary action. Reduce hero copy by one line and place CTA above the 844px fold.

## 6. Report template

```markdown
# UI/UX Review: <project>

## Design Read
Reading this as: <page kind> for <audience>, with <vibe> language. Dials: V <n> / M <n> / D <n>.

## Hard gates
- [ ] Pass / Fail: <list any failures>

## Score
| Category | Score | Notes |
|---|---:|---|
| UX/IA | /20 | |
| Visual craft/layout | /20 | |
| Typography | /15 | |
| Accessibility | /15 | |
| Motion/interaction | /10 | |
| Responsive | /10 | |
| Performance | /5 | |
| Content/trust | /5 | |
| **Total** | **/100** | |

## P0 blockers
- ...

## P1 before polish
- ...

## P2 nice-to-have
- ...

## What works (preserve)
- ...

## Evidence
- Viewports tested:
- Scripts/tests run:
- Screenshots: <paths>
- Notes/limits:
```

## 7. Feedback rules

- Lead with blockers and what works; avoid vague "make it pop".
- Cite where it happens and what to change; one issue per finding.
- Don't blame the tool; fix the cause.
- When user asks "is this done?", answer directly: done / not done + gates failing.
- Separate taste preferences from gates/defects. Label subjective notes as opinion.

## 8. Pre-delivery checklist

- [ ] Hard gates all pass.
- [ ] Rubric scored with evidence.
- [ ] Files changed and preview/test commands listed.
- [ ] Screenshots or test outputs captured.
- [ ] Known limitations stated honestly.
- [ ] No leftover debug files, secrets, or console logs in deliverable.
- [ ] User's requested scope met; extra changes called out.
