---
description: Final production verdict — runs completeness, build/tests, QA, security and header gates, writes audit-report.md/json and returns SHIP / NO-SHIP with evidence and remaining risks.
argument-hint: <project-dir> [url]
---

# /ship-production

1. Load `ningx-ui-router`, `production-readiness`, `security-audit`, `qa-automation` (and matched domain skills from the router).
2. Confirm full scope implemented, real content, all states, no TODO/lorem/placeholder/dead links.
3. Run `python scripts/production-gate.py --target <project-dir> [--url <url>] --out audit-report`.
4. Review `audit-report.md` + `.json`: `PASS` only when all required gates pass; `FAIL` blocks ship; `NOT VERIFIED` must be run manually or explicitly listed as remaining risk.
5. Run any missing project-native checks (`npm test`, `npm run build`, `npm audit`, gitleaks/trufflehog, semgrep/CodeQL, Lighthouse) and verify security headers live.
6. Return:
   - **VERDICT: SHIP / NO-SHIP**
   - gate table with status + evidence
   - `Changed / Verified / Left`
   - never say production-ready while a required gate is FAIL or unverified.
