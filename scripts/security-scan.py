#!/usr/bin/env python3
"""NingX-UITeam security scanner (stdlib only).

Usage:
  python scripts/security-scan.py --target <dir> [--url <live-url>] [--out security-report.md] [--json]

Checks: high-confidence secrets, dangerous code patterns, exposed sensitive files,
dependency audit (npm audit / pip-audit when available), and live security headers
when --url is given. Exit 0 only when no FAIL findings.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

SKIP_DIRS = {"node_modules", ".git", "dist", "dist-electron", "release", "build", ".next", ".nuxt", ".output", "vendor", "coverage", ".cache", "__pycache__", ".venv", "venv"}
TEXT_EXT = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".json", ".md", ".py", ".rb", ".php", ".go", ".rs", ".sh", ".yml", ".yaml", ".toml", ".txt", ".env", ".xml", ".sql"}

SECRET_PATTERNS = [
    ("GitHub classic token", re.compile(r"ghp_[A-Za-z0-9]{36}")),
    ("GitHub fine-grained token", re.compile(r"github_pat_[A-Za-z0-9_]{20,}")),
    ("Vercel token", re.compile(r"vcp_[A-Za-z0-9]{20,}")),
    ("OpenAI-style key", re.compile(r"sk-[A-Za-z0-9_-]{24,}")),
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("Hardcoded bearer", re.compile(r"(?i)authorization\s*:\s*[\"']Bearer\s+[A-Za-z0-9._-]{20,}")),
    ("Slack token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("Stripe live key", re.compile(r"sk_live_[A-Za-z0-9]{16,}")),
]

DANGER_PATTERNS = [
    ("eval()", re.compile(r"(?<![\w.])eval\s*\("), "high"),
    ("new Function()", re.compile(r"new\s+Function\s*\("), "high"),
    ("document.write()", re.compile(r"document\.write\s*\("), "high"),
    ("innerHTML assignment", re.compile(r"\.innerHTML\s*=\s*(?!['\"`]\s*['\"`])"), "medium"),
    ("dangerouslySetInnerHTML", re.compile(r"dangerouslySetInnerHTML"), "medium"),
    ("child_process exec with input", re.compile(r"child_process.*exec|execSync\s*\("), "low"),
    ("http:// link", re.compile(r"(?:src|href)\s*=\s*[\"']http://"), "low"),
]

HEADERS = [
    "content-security-policy", "strict-transport-security", "x-content-type-options",
    "referrer-policy", "x-frame-options", "permissions-policy",
]


def iter_files(target: Path):
    for dirpath, dirnames, filenames in os.walk(target):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.is_symlink():
                continue
            try:
                if p.stat().st_size > 2_000_000:
                    continue
            except OSError:
                continue
            yield p


def is_text(p: Path) -> bool:
    if p.name.lower().startswith(".env"):
        return True
    return p.suffix.lower() in TEXT_EXT


def scan_files(target: Path):
    secrets, dangers, exposed = [], [], []
    for p in iter_files(target):
        rel = p.relative_to(target).as_posix()
        name = p.name.lower()
        if name in (".env", ".env.local", ".env.production", ".env.development", "tokens.txt", "id_rsa", "id_ed25519") or name.endswith((".pem", ".key", ".p12", ".pfx")):
            exposed.append({"file": rel, "reason": "sensitive file in project tree"})
        if not is_text(p):
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pat in SECRET_PATTERNS:
            for m in pat.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                secrets.append({"file": rel, "line": line, "type": label})
        if p.suffix.lower() in {".html", ".htm", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".php"}:
            for label, pat, sev in DANGER_PATTERNS:
                for m in pat.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    if label == "dangerouslySetInnerHTML" and re.search(r"DOMPurify|sanitize", text, re.IGNORECASE):
                        continue
                    if label == "innerHTML assignment" and re.search(r"textContent|escapeHTML|DOMPurify", text):
                        # still report as low unless clearly raw user data; keep medium if no sanitizer near
                        pass
                    dangers.append({"file": rel, "line": line, "type": label, "severity": sev})
    return secrets, dangers, exposed


def dependency_audit(target: Path):
    results = []
    if (target / "package.json").is_file():
        if (target / "package-lock.json").is_file() and shutil_which("npm"):
            try:
                r = subprocess.run(["npm", "audit", "--json", "--audit-level=high"], cwd=target, capture_output=True, text=True, timeout=120, encoding="utf-8", errors="replace")
                data = {}
                try:
                    data = json.loads(r.stdout or "{}")
                except ValueError:
                    pass
                vulns = data.get("metadata", {}).get("vulnerabilities", {})
                high = int(vulns.get("high", 0)) + int(vulns.get("critical", 0))
                results.append({"ecosystem": "npm", "status": "FAIL" if high > 0 else "PASS", "detail": f"high={vulns.get('high', 0)} critical={vulns.get('critical', 0)}"})
            except Exception as exc:
                results.append({"ecosystem": "npm", "status": "NOT VERIFIED", "detail": str(exc)[:160]})
        else:
            results.append({"ecosystem": "npm", "status": "NOT VERIFIED", "detail": "package-lock.json or npm unavailable"})
    if (target / "requirements.txt").is_file():
        if shutil_which("pip-audit"):
            try:
                r = subprocess.run(["pip-audit", "-r", "requirements.txt"], cwd=target, capture_output=True, text=True, timeout=120)
                results.append({"ecosystem": "pip", "status": "PASS" if r.returncode == 0 else "FAIL", "detail": (r.stdout + r.stderr).strip()[-240:]})
            except Exception as exc:
                results.append({"ecosystem": "pip", "status": "NOT VERIFIED", "detail": str(exc)[:160]})
        else:
            results.append({"ecosystem": "pip", "status": "NOT VERIFIED", "detail": "pip-audit not installed"})
    if not results:
        results.append({"ecosystem": "none", "status": "NOT APPLICABLE", "detail": "no package.json / requirements.txt"})
    return results


def shutil_which(bin_name):
    import shutil
    return shutil.which(bin_name)


def header_scan(url: str):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "NingX-UITeam-Security-Scan/1.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            headers = {k.lower(): v for k, v in resp.headers.items()}
            status = resp.status
        findings = []
        for h in HEADERS:
            findings.append({"header": h, "present": h in headers, "value": headers.get(h, "")[:160]})
        missing = [h for h in HEADERS if h not in headers]
        return {"status": "FAIL" if missing else "PASS", "httpStatus": status, "headers": findings, "missing": missing}
    except Exception as exc:
        return {"status": "NOT VERIFIED", "error": str(exc)[:200], "missing": []}


def main(argv=None):
    p = argparse.ArgumentParser(description="NingX-UITeam security scanner")
    p.add_argument("--target", required=True)
    p.add_argument("--url", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    target = Path(args.target).expanduser().resolve()
    if not target.is_dir():
        print(f"Target directory not found: {target}", file=sys.stderr)
        return 2
    secrets, dangers, exposed = scan_files(target)
    high_dangers = [d for d in dangers if d["severity"] == "high"]
    deps = dependency_audit(target)
    headers = header_scan(args.url) if args.url else {"status": "NOT APPLICABLE", "missing": [], "headers": []}
    dep_fail = any(d["status"] == "FAIL" for d in deps)
    header_fail = headers["status"] == "FAIL"
    failures = []
    if secrets: failures.append(f"{len(secrets)} secret finding(s)")
    if exposed: failures.append(f"{len(exposed)} exposed sensitive file(s)")
    if high_dangers: failures.append(f"{len(high_dangers)} high-risk code pattern(s)")
    if dep_fail: failures.append("dependency audit failed")
    if header_fail: failures.append("missing security headers: " + ", ".join(headers["missing"]))
    overall = "FAIL" if failures else "PASS"
    report = {"target": target.as_posix(), "overall": overall, "failures": failures, "secrets": secrets[:50], "exposed": exposed, "dangerous": dangers[:80], "dependencies": deps, "headers": headers}
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"Security scan: {target}")
        print(f"Overall: {overall}")
        for f in failures: print("  FAIL " + f)
        print(f"  secrets={len(secrets)} exposed={len(exposed)} dangerous={len(dangers)}")
        for d in deps: print(f"  deps[{d['ecosystem']}]: {d['status']} - {d['detail']}")
        if args.url: print(f"  headers: {headers['status']} missing={headers.get('missing', [])}")
    if args.out:
        out = Path(args.out)
        out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
