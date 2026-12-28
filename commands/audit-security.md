---
description: Run the full security audit on a local project or live URL — secrets, dependencies, SAST patterns, auth/RBAC, headers, exposed files and OWASP checks — and produce a PASS/FAIL/NOT VERIFIED report.
argument-hint: <project-dir> [url]
---

# /audit-security

1. Load `security-audit` and `production-readiness`.
2. Run `python scripts/security-scan.py --target <project-dir> --out security-report.md` (add `--url <url>` when deployed).
3. Run available external tools: `gitleaks`/`trufflehog`, `npm audit`/`pip-audit`/`osv-scanner`, `semgrep`/CodeQL, header checks. Mark unavailable tools `NOT VERIFIED`.
4. Manually review auth/session flags, RBAC/IDOR, password hashing, rate limiting, CSRF/CORS, SSRF, uploads, webhook signatures, error leakage and `.env`/`.git` exposure.
5. Report a table of checks with status + evidence and a final **PASS / FAIL / NOT VERIFIED** verdict. Any secret or high/critical finding blocks shipping; do not fix silently unless the user asked for fixes — list concrete remediation.
