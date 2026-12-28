#!/usr/bin/env python3
"""NingX-UITeam keyword trigger - UserPromptSubmit hook (v2 router).

Reads prompt from Claude Code hook JSON (or plain stdin), routes via
hooks/router_core.py against references/keyword-triggers.json v2, and prints:
  - matched languages/bundles
  - mandatory full-load skill paths
  - all-skill digest paths (every skill represented)
Exit 0 always; no network, no writes.
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import router_core  # noqa: E402


def read_prompt() -> str:
    raw = sys.stdin.read()
    if not raw.strip():
        return ""
    try:
        payload = json.loads(raw)
    except ValueError:
        return raw
    if isinstance(payload, dict):
        for key in ("prompt", "user_prompt", "message", "text"):
            value = payload.get(key)
            if isinstance(value, str):
                return value
    return ""


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    prompt = read_prompt()
    if not prompt.strip():
        return 0
    result = router_core.route(prompt)
    text = router_core.format_context(result)
    if text:
        sys.stdout.write(text)
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        sys.stderr.write(f"keyword-trigger: {exc}\n")
        sys.exit(0)
