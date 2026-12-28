# Security Audit

**Skill:** `security-audit` · **Layer:** security · **Full file:** `skills/security-audit/SKILL.md`

**Focus:** Full security audit and scanning for web apps and products — secrets, dependency vulnerabilities, SAST, XSS, injection, auth/session, RBAC/IDOR, CSRF, CORS, SSRF, uploads, rate limiting, security headers, exposed files and error leakage. Use on every build before production or whenever the user mentions security, au...

## Non-negotiables (digest)
- Grep/scan source, config, git history and staged diff for: GitHub tokens (ghp, githubpat), Vercel tokens (vcp), cloud keys (AKIA...), OpenAI/API keys (sk-...), private key blocks, bearer tokens, passwords in co
- Check .gitignore, deploy ignore files and repo contents: .env, tokens.txt, .pem, .key, .p12, backups, SQL dumps must be ignored and return 404/403 live.
- No secrets in client bundles, source maps, HTML comments, logs or error messages.
- Any real secret found = FAIL; rotate it and rewrite history if committed.
- Run the ecosystem audit: npm audit --audit-level=high, pnpm audit, pip-audit, osv-scanner (whichever applies).
- Flag high/critical vulnerabilities; document accepted-risk with justification only for non-exploitable dev-only transitive issues.
- Check for unused packages and abandoned dependencies.
- If the tool/registry is unavailable: NOT VERIFIED.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
