#!/usr/bin/env python3
"""NingX-UITeam production gate.

Usage:
  python scripts/production-gate.py --target <project-dir> [--url <url>] [--out audit-report]

Runs completeness, build/typecheck/lint/tests, security scan (scripts/security-scan.py),
and optional live header/UI checks when tools are available. Writes <out>.md and <out>.json.
Exit 0 only when overall PASS (no FAIL and no NOT VERIFIED required gates).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"node_modules", ".git", "dist", "dist-electron", "release", "build", ".next", ".nuxt", ".output", "vendor", "coverage", ".cache", "__pycache__", ".venv", "venv"}
CODE_EXT = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".py", ".rb", ".php", ".go", ".rs", ".sh"}
PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b|lorem\s+ipsum|\bAcme\b|\bJane\s+Doe\b|\bJohn\s+Smith\b|Elevate your workflow|Seamlessly integrate|Unlock the power of|Built for modern teams|coming\s+soon|href\s*=\s*[\"']#[\"']", re.IGNORECASE)


def which(bin_name):
    return shutil.which(bin_name)


def iter_code(target: Path):
    for dirpath, dirnames, filenames in os.walk(target):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in CODE_EXT and not p.is_symlink():
                yield p


def completeness_scan(target: Path):
    findings = []
    code_files = list(iter_code(target))
    for p in code_files:
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for m in PLACEHOLDER_RE.finditer(text):
            findings.append({"file": p.relative_to(target).as_posix(), "line": text.count("\n", 0, m.start()) + 1, "match": m.group(0)[:40]})
    if not code_files:
        return {"status": "FAIL", "detail": "no source files found", "findings": []}
    return {"status": "FAIL" if findings else "PASS", "detail": f"{len(code_files)} source files scanned; {len(findings)} placeholder(s)", "findings": findings[:30]}


def run_cmd(cmd, cwd, timeout=180):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, encoding="utf-8", errors="replace")
        out = (r.stdout + "\n" + r.stderr).strip()
        return r.returncode, out[-800:]
    except Exception as exc:
        return 127, str(exc)[:300]


def build_test_scan(target: Path):
    pkg = target / "package.json"
    if not pkg.is_file():
        return {"status": "NOT APPLICABLE", "detail": "no package.json", "steps": []}
    if not which("npm"):
        return {"status": "NOT VERIFIED", "detail": "npm not on PATH", "steps": []}
    try:
        scripts = json.loads(pkg.read_text(encoding="utf-8")).get("scripts", {})
    except Exception:
        scripts = {}
    steps = []
    for name in ("lint", "typecheck", "test", "build"):
        if name in scripts:
            code, out = run_cmd(["npm", "run", name], target)
            steps.append({"name": name, "status": "PASS" if code == 0 else "FAIL", "detail": out if code != 0 else "ok"})
        else:
            steps.append({"name": name, "status": "NOT VERIFIED", "detail": "script not defined"})
    if not steps:
        return {"status": "NOT VERIFIED", "detail": "no lint/typecheck/test/build scripts", "steps": []}
    if any(s["status"] == "FAIL" for s in steps):
        status = "FAIL"
    elif all(s["status"] == "NOT VERIFIED" for s in steps):
        status = "NOT VERIFIED"
    elif any(s["status"] == "NOT VERIFIED" for s in steps):
        status = "NOT VERIFIED"
    else:
        status = "PASS"
    return {"status": status, "detail": "; ".join(f"{s['name']}={s['status']}" for s in steps), "steps": steps}


def security_scan(target: Path, url):
    cmd = [sys.executable, str(ROOT / "scripts" / "security-scan.py"), "--target", str(target), "--json"]
    if url:
        cmd += ["--url", url]
    code, out = run_cmd(cmd, ROOT, timeout=180)
    try:
        data = json.loads(out)
    except ValueError:
        # run_cmd truncates output; run again with direct capture for JSON
        try:
            r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=180, encoding="utf-8", errors="replace")
            data = json.loads(r.stdout)
        except Exception as exc:
            return {"status": "NOT VERIFIED", "detail": f"scanner output unreadable: {exc}", "raw": out[:300]}
    return {"status": data.get("overall", "FAIL"), "detail": "; ".join(data.get("failures", [])) or "no failures", "data": data}


def optional_ui_audit(target: Path, url):
    if not url:
        return {"status": "NOT APPLICABLE", "detail": "no --url supplied"}
    audit_script = ROOT / "skills" / "ui-ux-pro" / "scripts" / "audit.mjs"
    if not which("node"):
        return {"status": "NOT VERIFIED", "detail": "node not on PATH"}
    if not audit_script.is_file():
        return {"status": "NOT VERIFIED", "detail": "ui-ux-pro audit.mjs missing"}
    # Try running from target so project Playwright is resolved.
    code, out = run_cmd(["node", str(audit_script), url, "--json"], target, timeout=240)
    if code == 0:
        return {"status": "PASS", "detail": "Playwright UI audit passed"}
    if "Playwright is required" in out or code == 127:
        return {"status": "NOT VERIFIED", "detail": "Playwright not installed in target"}
    return {"status": "FAIL", "detail": out[-500:]}


def main(argv=None):
    p = argparse.ArgumentParser(description="NingX-UITeam production readiness gate")
    p.add_argument("--target", required=True)
    p.add_argument("--url", default=None)
    p.add_argument("--out", default="audit-report", help="Output prefix (.md and .json)")
    args = p.parse_args(argv)
    target = Path(args.target).expanduser().resolve()
    if not target.is_dir():
        print(f"Target not found: {target}", file=sys.stderr)
        return 2
    gates = []
    comp = completeness_scan(target)
    gates.append({"name": "Completeness", **comp})
    bt = build_test_scan(target)
    gates.append({"name": "Build & tests", **bt})
    sec = security_scan(target, args.url)
    gates.append({"name": "Security scan", **sec})
    ui = optional_ui_audit(target, args.url)
    gates.append({"name": "UI audit", **ui})
    # headers are part of security scan when URL supplied; add explicit gate summary
    if args.url and isinstance(sec.get("data"), dict) and "headers" in sec["data"]:
        h = sec["data"]["headers"]
        gates.append({"name": "HTTP headers", "status": h.get("status", "NOT VERIFIED"), "detail": f"missing: {', '.join(h.get('missing', []))}" if h.get("missing") else "all required headers present"})
    required_statuses = [g["status"] for g in gates if g["status"] != "NOT APPLICABLE"]
    if any(s == "FAIL" for s in required_statuses):
        overall = "FAIL"
    elif any(s == "NOT VERIFIED" for s in required_statuses):
        overall = "NOT VERIFIED"
    else:
        overall = "PASS"
    report = {"generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(), "target": target.as_posix(), "url": args.url, "overall": overall, "gates": gates}
    out_prefix = Path(args.out)
    if not out_prefix.is_absolute():
        out_prefix = Path.cwd() / out_prefix
    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    (out_prefix.with_suffix(".json")).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Production Gate Report", "", f"- Target: `{target.as_posix()}`", f"- Generated: {report['generatedAt']}", f"- **Verdict: {overall}**", "", "| Gate | Status | Detail |", "|---|---|---|"]
    for g in gates:
        lines.append(f"| {g['name']} | **{g['status']}** | {str(g.get('detail', '')).replace('|', '/')[:220]} |")
    lines += ["", "## Notes", "", "- `PASS` = checked and clean. `FAIL` = blocker. `NOT VERIFIED` = tool/step unavailable; run it manually before claiming production-ready. `NOT APPLICABLE` = no matching stack/config.", "- Do not ship with any FAIL or unverified required gate.", ""]
    (out_prefix.with_suffix(".md")).write_text("\n".join(lines), encoding="utf-8")
    print(f"Production gate: {overall}")
    for g in gates:
        print(f"  {g['status']:14} {g['name']}: {g.get('detail', '')[:160]}")
    print(f"Report: {out_prefix.with_suffix('.md')} and .json")
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
