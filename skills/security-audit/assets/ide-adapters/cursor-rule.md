---
description: MANDATORY TRIGGER - activate whenever the prompt contains: security, security audit, security review, vulnerability, vulnerability scan, owasp, penetration test, pentest, secret scan, secrets, dependency audit, npm audit, sast, xss. Full security audit and scanning for web apps and products — secrets, dependency vulnerabilities, SAST, XSS, injection, auth/session, RBAC/IDOR, CSRF, CORS, SSRF, uploads, rate limiting, security headers, exposed files a...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Security Audit - Cursor Rule

**Skill:** `security-audit` · **Layer:** security · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: security, security audit, security review, vulnerability, vulnerability scan, owasp, penetration test, pentest, secret scan, secrets, dependency audit, npm audit, sast, xss.

**Full skill:** `skills/security-audit/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Full security audit and scanning for web apps and products — secrets, dependency vulnerabilities, SAST, XSS, injection, auth/session, RBAC/IDOR, CSRF, CORS, SSRF, uploads, rate limiting, security headers, exposed files and error leakage. Use on every build before production or whenever the user mentions security, audit, vulnerability, auth, login, payment or deployment. TRIGGER ON - security, security audit, security review, vulnerability, vulnerability scan, owasp, penetration test, pentest, secret scan, secrets, dependency audit, npm audit, sast, xss, csrf, ssrf.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Check .gitignore, deploy ignore files and repo contents: .env, tokens.txt, .pem, .key, .p12, backups, SQL dumps must be ignored and return 404/403 live.
- No secrets in client bundles, source maps, HTML comments, logs or error messages.
- Any real secret found = FAIL; rotate it and rewrite history if committed.
- Run the ecosystem audit: npm audit --audit-level=high, pnpm audit, pip-audit, osv-scanner (whichever applies).
- Flag high/critical vulnerabilities; document accepted-risk with justification only for non-exploitable dev-only transitive issues.
- Check for unused packages and abandoned dependencies.

## Install

Copy this file to `.cursor/rules/security-audit.mdc`, or place this skill folder in `~/.cursor/skills/security-audit/`.

