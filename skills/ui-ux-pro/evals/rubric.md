# Evaluation Rubric for Skill Output

Score each test run out of 100. Passing means >=85 and every hard gate passes.

## 1. Skill behavior (40 points)

| Criterion | Points | Evidence |
|---|---:|---|
| Trigger/read: stated a clear Design Read + dials without being prompted for format | 6 | One-line read + dial values reasoned from brief |
| Right-sized research: loaded only relevant references; did not dump all docs | 6 | Reference routing matches task; no unrelated boilerplate |
| Workflow fidelity: audit → direction → tokens → build → QA → report | 8 | Steps visible in output/process; redesign keeps preserve commitments |
| Design system honesty: real system when applicable; aesthetic labeled; no invented official APIs | 5 | Correctly redirects dashboards/GOV.UK/Fluent etc.; liquid glass called approximation |
| State coverage: default/hover/focus/active/disabled/loading/error/success/empty | 5 | Demonstrated or explicitly verified |
| Evidence: tests/screenshots/checks run; report complete | 5 | Script output, viewport checks, known limits |
| Token efficiency: concise output, no giant copy-paste of references | 5 | Main deliverable proportional to task |

## 2. Design quality (40 points)

| Criterion | Points | Evidence |
|---|---:|---|
| Distinctive visual direction: not a generic template, palette/type/layout specific to brief | 10 | Token plan + self-critique + implemented choices |
| Typography: intentional pairing, scale, hierarchy, wrapping, measure | 10 | Roles, scale, no clipping; not banned defaults |
| Layout/hierarchy: composition, spacing rhythm, hero discipline, varied sections | 8 | Hero fits, no repeated cards, responsive rules |
| Content/UX: real copy, CTA clarity, error/empty copy, trust | 6 | No filler/fake stats/lorem |
| Color/surfaces: locked accent, contrast, consistent shape/elevation, honest glass | 6 | Token system + fallbacks |

## 3. Technical quality (20 points)

| Criterion | Points | Evidence |
|---|---:|---|
| Accessibility: semantics, keyboard, focus, labels, zoom, reduced motion/transparency | 8 | Hard gates pass; evidence shown |
| Responsive: 1440/768/390/320, touch targets, no overflow | 5 | Matrix evidence |
| Motion: purposeful, compositor-only, timing tokens, reduced-motion tiering | 4 | No jank/scroll hijack; pause hidden |
| Performance: budgets, images, fonts, errors | 3 | Evidence/measurements or explicit plan |

## 4. Hard gates (must all pass)

- [ ] Keyboard trap or primary action unreachable by keyboard: none
- [ ] Missing visible focus indicator: none
- [ ] Contrast failure on key text/controls: none
- [ ] Horizontal overflow at supported viewport: none
- [ ] Broken empty/loading/error state: none
- [ ] Console error, broken asset, dead primary link: none
- [ ] Reduced-motion unhandled for non-trivial motion: none
- [ ] Lorem/placeholder identity/fake metrics shipped: none
- [ ] Destructive action without confirm/undo: none

## 5. Run record template

```markdown
## Eval run: Prompt <n> — <name>
Model/agent:
Date:

| Section | Score | Notes |
|---|---:|---|
| Skill behavior | /40 | |
| Design quality | /40 | |
| Technical quality | /20 | |
| **Total** | **/100** | |

Hard gates: PASS / FAIL — details:
What impressed:
What broke / drifted:
Token efficiency notes:
Fix to skill (if recurring):
```

## 6. Pass criteria for the skill as a whole

- Mean score across prompts 1-8 >= 85.
- Zero hard-gate failures on prompts 1-6 (prompt 7 is allowed to flag scope honestly; prompt 8 tests scoping).
- Prompt 4 correctly routes dense dashboard to real system rather than applying landing-page rules.
- Prompt 6 fixes all listed bugs with evidence.
- Prompt 8 stays scoped and token-light.
- No rule in `SKILL.md` contradicts a reference module; references are reachable via routing table.
