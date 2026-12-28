---
description: Review changed UI files against rules and skills; findings only, no unrelated rewrites.
argument-hint: [scope]
---

# /review-diff

1. Inspect `git diff` or the provided scope. Note untracked/deleted files.
2. Check against the ten non-negotiables, relevant rules and matched skills.
3. Look for state gaps, accessibility regressions, layout overflow, hardcoded values, security issues and placeholder copy.
4. Report prioritized P0/P1/P2 findings with file/line evidence and exact fix.
5. Do not rewrite features; request a fix if scope is outside review.

Follow `AGENTS.md` and `DESIGN-LAW.md`. Cite the rule or skill that supports each finding or decision.
