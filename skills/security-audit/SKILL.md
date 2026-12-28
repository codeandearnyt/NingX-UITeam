---

name: security-audit
description: Full security audit and scanning for web apps and products — secrets, dependency vulnerabilities, SAST, XSS, injection, auth/session, RBAC/IDOR, CSRF, CORS, SSRF, uploads, rate limiting, security headers, exposed files and error leakage. Use on every build before production or whenever the user mentions security, audit, vulnerability, auth, login, payment or deployment. TRIGGER ON - security, security audit, security review, vulnerability, vulnerability scan, owasp, penetration test, pentest, secret scan, secrets, dependency audit, npm audit, sast, xss, csrf, ssrf.
---

# Security Audit

Security is a hard gate. Produce evidence for every checked item and mark tools that cannot run as `NOT VERIFIED`, never as `PASS`.

## 1. Secrets scan

- Grep/scan source, config, git history and staged diff for: GitHub tokens (`ghp_`, `github_pat_`), Vercel tokens (`vcp_`), cloud keys (`AKIA...`), OpenAI/API keys (`sk-...`), private key blocks, bearer tokens, passwords in code, database URLs with credentials.
- Check `.gitignore`, deploy ignore files and repo contents: `.env*`, `tokens.txt`, `.pem`, `.key`, `.p12`, backups, SQL dumps must be ignored and return 404/403 live.
- No secrets in client bundles, source maps, HTML comments, logs or error messages.
- Any real secret found = **FAIL**; rotate it and rewrite history if committed.

## 2. Dependencies

- Run the ecosystem audit: `npm audit --audit-level=high`, `pnpm audit`, `pip-audit`, `osv-scanner` (whichever applies).
- Flag high/critical vulnerabilities; document accepted-risk with justification only for non-exploitable dev-only transitive issues.
- Check for unused packages and abandoned dependencies.
- If the tool/registry is unavailable: `NOT VERIFIED`.

## 3. SAST and dangerous patterns

- Use Semgrep/CodeQL when available. Static scan must also catch:
  - `eval(`, `new Function(`, `document.write(`, unsafe `innerHTML` / `dangerouslySetInnerHTML` without sanitizer
  - unparameterized SQL / string-concatenated queries
  - `child_process.exec` with user input / command injection
  - `fetch`/requests with user-controlled URL → SSRF
  - open redirects, path traversal, prototype pollution
  - CSRF protection missing on cookie-auth mutations
  - `target="_blank"` without `rel="noopener noreferrer"`
  - mixed content/`http://` in production
- High/critical finding = **FAIL** unless proven false positive with evidence.

## 4. Auth, session and authorization

- Passwords: Argon2id or bcrypt with strong cost, never MD5/SHA1/plaintext.
- Sessions/JWTs: expiry, rotation, revocation/logout, secure storage (HttpOnly, Secure, SameSite), no tokens in localStorage if XSS-sensitive.
- Server-side authorization and RBAC on every resource and admin route; never rely on hidden UI links.
- IDOR/BOLA tests: request another user's IDs and confirm denial.
- Rate-limit login, register, password reset, OTP, payments, sensitive mutations.
- MFA/email verification where applicable; generic login/reset error messages.

## 5. Input, output and web defenses

- Validate all input server-side with a schema; ignore client validation for security.
- Parameterized queries/ORM; least-privilege DB roles; RLS where applicable.
- Output encode / sanitize user content; CSP to reduce XSS impact.
- CSRF tokens or double-submit/SameSite for cookie-auth state changes; verify Origin/Host.
- CORS explicit allowlist; never `*` with credentials.
- File uploads: type/size validation, safe filenames, store off-execution path, malware scan if possible.
- SSRF: allowlist outbound hosts; block metadata/internal IP ranges.
- Error handling: generic user-facing errors, request IDs for logs; no stack traces/internal config.
- Webhooks: verify signatures, timestamp/replay protection.

## 6. Headers and exposure

Check live response headers for:
`Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options`/`frame-ancestors`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`/`Resource-Policy` as appropriate.

Also verify live: `/tokens.txt`, `/.env`, `/.env.local`, `/.git/config`, `/vercel.json`, backups and source maps containing secrets return 404/403.

## 7. Tooling

```bash
python scripts/security-scan.py --target <project> --out security-report.md
python scripts/production-gate.py --target <project> --url <deployed-url> --out audit-report
```

Use external tools when available: gitleaks/trufflehog (secrets), semgrep/CodeQL (SAST), npm audit/pip-audit/osv-scanner (deps), OWASP ZAP (DAST), curl (headers).

## 8. Report format

| Check | Status | Evidence |
|---|---|---|
| Secrets | PASS / FAIL / NOT VERIFIED | file/line or tool output |
| Dependencies | ... | command + summary |
| SAST | ... | rule/finding counts |
| Auth/RBAC | ... | test/manual evidence |
| Headers/exposure | ... | URLs + header values |

End with **VERDICT: PASS | FAIL | NOT VERIFIED** and concrete remediation for every non-PASS item. No production-ready claim on FAIL.
