#!/usr/bin/env python3
"""Deterministic CLI router for any harness/CI.

Usage:
  python scripts/route-prompt.py "motion graphics wala hero banao" --json
  echo "ek UI banao" | python scripts/route-prompt.py --json
  python scripts/route-prompt.py --check "glassmorphism landing page"
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "hooks"))
import router_core  # noqa: E402


def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    p = argparse.ArgumentParser(description="Route a prompt to NingX-UITeam skills (full + all-skill digests).")
    p.add_argument("prompt", nargs="*", help="Prompt text; omit to read stdin")
    p.add_argument("--json", action="store_true", help="Print JSON route")
    p.add_argument("--check", action="store_true", help="Exit 1 if no route matched")
    args = p.parse_args(argv)
    prompt = " ".join(args.prompt).strip() if args.prompt else sys.stdin.read().strip()
    result = router_core.route(prompt)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        text = router_core.format_context(result)
        if text:
            print(text)
        else:
            print("No UI/motion/design trigger matched.")
    if args.check and not result.get("intent"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
