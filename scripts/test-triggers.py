#!/usr/bin/env python3
"""Trigger regression suite for NingX-UITeam router.

Checks:
  - every language list has >= 50 keywords
  - every case in evals/trigger-cases.json routes with intent + expected full skills
  - every route represents all skills (full + digests == all skills, no overlap)
  - no empty route for UI/motion/design prompts; no route for unrelated prompt
  - hook keyword-trigger output includes full paths + digest index
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "hooks"))
import router_core  # noqa: E402

fails = []
passes = []


def check(cond, name, detail=""):
    if cond:
        passes.append(name)
    else:
        fails.append(f"{name}: {detail}" if detail else name)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    data = router_core.load_map()
    all_names = {e["name"] for e in data["skills"]}
    for lang, words in data.get("languages", {}).items():
        check(len(words) >= 50, f"language {lang} has >=50 keywords", f"found {len(words)}")
    for lang in ("english", "hinglish", "hindi"):
        check(lang in data.get("languages", {}), f"language {lang} present")
    cases = json.loads((ROOT / "evals" / "trigger-cases.json").read_text(encoding="utf-8"))
    for case in cases:
        r = router_core.route(case["prompt"])
        check(r["intent"], f"case {case['id']} intent", case["prompt"])
        full = set(r["full_skills"])
        digest = set(r["digest_skills"])
        check(full | digest == all_names, f"case {case['id']} covers all skills", f"{len(full)} + {len(digest)} vs {len(all_names)}")
        check(not (full & digest), f"case {case['id']} no overlap")
        if case.get("all_full"):
            check(full == all_names, f"case {case['id']} all full", f"{len(full)}/{len(all_names)}")
        for need in case.get("full", []):
            check(need in full, f"case {case['id']} includes {need}", f"full={sorted(full)}")
        check(len(r["digest_skills"]) == len(all_names) - len(full), f"case {case['id']} digest count")
    # no-match prompt stays silent
    r = router_core.route("hello there, how are you")
    check(not r["intent"] and not r["full_skills"], "unrelated prompt does not trigger")
    # hook output
    payload = json.dumps({"prompt": "motion graphics wala hero banao"})
    p = subprocess.run([sys.executable, str(ROOT / "hooks" / "keyword-trigger.py")], input=payload, text=True, capture_output=True, encoding="utf-8", errors="replace")
    check(p.returncode == 0 and "skills/motion-graphics/SKILL.md" in p.stdout and "references/digests/INDEX.md" in p.stdout and "MANDATORY FULL-LOAD" in p.stdout, "hook output contains full + digest instructions", p.stdout[:200])
    # router skill exists and keyword-rich
    router_text = (ROOT / "skills" / "ningx-ui-router" / "SKILL.md").read_text(encoding="utf-8")
    check("motion graphics" in router_text.lower() and "banao" in router_text.lower() and "वेबसाइट" in router_text, "router skill description is multilingual")

    print(f"Trigger tests: PASS {len(passes)} FAIL {len(fails)}")
    for f in fails:
        print("FAIL " + f)
    if fails:
        return 1
    print("trigger evals: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
