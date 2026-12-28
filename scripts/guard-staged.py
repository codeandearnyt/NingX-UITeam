#!/usr/bin/env python3
"""Run hooks/ui-guard.py against every staged source file.

Usage: python scripts/guard-staged.py
Exit 0 = all staged files allowed; exit 1 = at least one blocked (the guard's
reason is printed). Intended for .git/hooks/pre-commit or manual use.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUARD = ROOT / "hooks" / "ui-guard.py"
SKIP_EXT = {".md", ".mdx", ".txt", ".json", ".yml", ".yaml", ".toml", ".lock", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".woff2", ".woff", ".ttf", ".pdf"}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main() -> int:
    r = git("diff", "--cached", "--name-only", "--diff-filter=ACM")
    if r.returncode != 0:
        sys.stderr.write(r.stderr or "git diff failed\n")
        return 1
    files = [f for f in r.stdout.splitlines() if f and Path(f).suffix.lower() not in SKIP_EXT]
    if not files:
        return 0
    failed = 0
    for f in files:
        show = git("show", f":{f}")
        if show.returncode != 0:
            continue
        payload = json.dumps({"tool_input": {"file_path": f, "content": show.stdout}})
        g = subprocess.run([sys.executable, str(GUARD)], input=payload, text=True, capture_output=True, encoding="utf-8", errors="replace")
        if g.returncode != 0:
            failed += 1
            sys.stderr.write(g.stderr or f"ui-guard blocked {f}\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
