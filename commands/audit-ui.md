---
description: Read-only UI audit with prioritized findings, evidence, hard gates and score.
argument-hint: <file, route or URL>
---

# /audit-ui

1. Identify the target and the style direction it claims. Missing direction is a finding.
2. Load `ui-ux-pro` and relevant references/rules. Do not modify files in this command.
3. Inspect structure, hierarchy, typography, color/contrast, spacing, states, responsiveness, accessibility, motion, performance and content.
4. Assign P0 (blocks ship), P1 (fix before polish), P2 (nice to have); include selector/location + evidence + concrete fix.
5. List hard gates separately and give the rubric score (UX 20, visual 20, type 15, a11y 15, motion 10, responsive 10, perf 5, content 5).

Follow `AGENTS.md` and `DESIGN-LAW.md`. Cite the rule or skill that supports each finding or decision.
