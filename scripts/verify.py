#!/usr/bin/env python3
"""Verify the NingX-UITeam repository: structure, skills, adapters, digests, trigger router,
language counts, hooks, production gate, installer and versions.

Usage: python scripts/verify.py   (exit 0 = all pass)
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable
FAILS, PASSES = [], []


def check(cond, name, detail=""):
    if cond:
        PASSES.append(name)
    else:
        FAILS.append(f"{name}: {detail}" if detail else name)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8", errors="replace")


def run(args, stdin=None, cwd=None, env=None, timeout=180):
    e = os.environ.copy()
    if env:
        e.update(env)
    return subprocess.run(args, input=stdin, cwd=cwd or ROOT, env=e, text=True, capture_output=True, encoding="utf-8", errors="replace", timeout=timeout)


def check_links(rel):
    text = read(rel)
    base = (ROOT / rel).parent
    missing = []
    for m in re.finditer(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
        target = m.group(1).strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")) or target.startswith("<"):
            continue
        target = target.split("#")[0]
        if target and not (base / target).exists():
            missing.append(target)
    check(not missing, f"links in {rel}", ", ".join(missing[:8]))


def main():
    required = [
        "AGENTS.md", "DESIGN-LAW.md", "README.md", "USE.md", "LICENSE", "VERSION", "CHANGELOG.md", "CLAUDE.md", "GEMINI.md",
        ".cursor/rules/ningx-uiteam.mdc", ".github/copilot-instructions.md", ".windsurfrules", ".gitattributes", ".gitignore",
        ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "hooks/hooks.json", "hooks/ui-guard.py", "hooks/keyword-trigger.py",
        "hooks/router_core.py", "hooks/session-brief.py", "scripts/route-prompt.py", "scripts/test-triggers.py", "scripts/security-scan.py",
        "scripts/production-gate.py", "scripts/build-digests.py", "scripts/install-harnesses.py", "scripts/build-adapters.py",
        "references/keyword-triggers.json", "references/trigger-bundles.json", "references/skills-index.md", "references/checklists.md",
        "references/digests/INDEX.md", "evals/trigger-cases.json", "templates/ci/production-ci.yml",
        "docs/install.md", "docs/harnesses.md", "docs/commands.md", "docs/faq.md", "rules/production-readiness.md",
        "commands/route-check.md", "commands/audit-security.md", "commands/test-all.md", "commands/ship-production.md",
    ]
    for f in required:
        check((ROOT / f).is_file(), f"exists {f}")
    for rel in ["README.md", "USE.md", "AGENTS.md", "DESIGN-LAW.md"]:
        check_links(rel)

    # versions
    version = read("VERSION").strip()
    plugin = json.loads(read(".claude-plugin/plugin.json"))
    market = json.loads(read(".claude-plugin/marketplace.json"))
    check(bool(re.fullmatch(r"\d+\.\d+\.\d+", version)), "semver VERSION", version)
    check(plugin["version"] == version and market["version"] == version and market["plugins"][0]["version"] == version, "plugin/marketplace versions == VERSION", f"{version}/{plugin['version']}/{market['version']}")
    check(plugin["name"] == "ningx-uiteam" and market["plugins"][0]["name"] == "ningx-uiteam", "plugin names")

    # skills + adapters + digests
    skills = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    check(len(skills) == 37, "37 skills present", f"found {len(skills)}")
    kmap = json.loads(read("references/keyword-triggers.json"))
    check(kmap.get("version") == "2.0.0", "trigger map v2")
    map_skills = [e["name"] for e in kmap.get("skills", [])]
    check(sorted(map_skills) == skills, "keyword map covers every skill")
    for e in kmap.get("skills", []):
        check((ROOT / e["path"]).is_file(), f"map path {e['path']}")
        check(bool(e.get("keywords")), f"keywords {e['name']}")
        check((ROOT / "references" / "digests" / f"{e['name']}.md").is_file(), f"digest {e['name']}")
    for s in kmap.get("baseline", {}).get("skills", []):
        check(s in skills, f"baseline skill {s}")
    for lang in ("english", "hinglish", "hindi"):
        count = len(kmap.get("languages", {}).get(lang, []))
        check(count >= 50, f"language {lang} has >=50 keywords", f"found {count}")
    for bundle in ("motion", "scene3d", "gsap", "mobile", "production"):
        check(bundle in kmap.get("bundles", {}), f"bundle {bundle}")
        for s in kmap.get("bundles", {}).get(bundle, {}).get("skills", []):
            check(s in skills, f"bundle {bundle} skill {s}")
    adapter_files = ["AGENTS.md", "CLAUDE.md", "copilot-instructions.md", "windsurfrules.md", "cursor-rule.md"]
    for name in skills:
        text = read(f"skills/{name}/SKILL.md")
        check(text.startswith("---\n") and "\nname:" in text[:900] and "\ndescription:" in text[:4500], f"frontmatter {name}")
        check("TRIGGER ON" in text[:6000] or name == "ningx-ui-router", f"trigger keywords in SKILL.md description {name}")
        ad = ROOT / "skills" / name / "assets" / "ide-adapters"
        missing = [f for f in adapter_files if not (ad / f).is_file()]
        check(not missing, f"5 adapters {name}", ", ".join(missing))
        if (ad / "AGENTS.md").is_file():
            check("MANDATORY TRIGGER KEYWORDS" in (ad / "AGENTS.md").read_text(encoding="utf-8"), f"adapter trigger {name}")

    # roles, rules, commands, harnesses
    agents = sorted(p.stem for p in (ROOT / "agents").glob("*.md"))
    check(len(agents) == 12, "12 agents", f"found {len(agents)}")
    for a in agents:
        t = read(f"agents/{a}.md")
        check(t.startswith("---\nname:") and f"name: {a}" in t[:200] and "description:" in t[:900], f"agent frontmatter {a}")
    rules = sorted(p.stem for p in (ROOT / "rules").glob("*.md") if p.name != "README.md")
    check(len(rules) == 11, "11 rule files", f"found {rules}")
    commands = sorted(p.stem for p in (ROOT / "commands").glob("*.md"))
    check(len(commands) == 11, "11 commands", f"found {commands}")
    for c in ("route-check", "audit-security", "test-all", "ship-production"):
        check(c in commands, f"command {c}")
    harness_docs = sorted(p.stem for p in (ROOT / "harnesses").glob("*.md"))
    check(len(harness_docs) == 9, "9 harness docs", f"found {harness_docs}")
    check("patch-coder" in harness_docs, "harness patch-coder")

    # trigger router
    def route_text(prompt):
        return run([PY, "hooks/keyword-trigger.py"], stdin=json.dumps({"prompt": prompt}))
    cases = [
        ("ek UI banao", ["skills/ningx-ui-router/SKILL.md", "skills/ui-ux-pro/SKILL.md", "skills/production-readiness/SKILL.md", "skills/security-audit/SKILL.md", "references/digests/INDEX.md"], "UI Hinglish"),
        ("motion graphics wala hero banao", ["skills/motion-graphics/SKILL.md", "skills/animation-principles/SKILL.md", "skills/kinetic-typography/SKILL.md", "references/digests/INDEX.md"], "motion graphics Hinglish"),
        ("motion design animation", ["skills/motion-graphics/SKILL.md", "skills/micro-interaction/SKILL.md"], "motion design EN"),
        ("3d hero with shader", ["skills/threejs-animation/SKILL.md", "skills/shader-glsl/SKILL.md", "skills/particle-system/SKILL.md"], "3d shader"),
        ("glass wala ui banao", ["skills/glassmorphism/SKILL.md", "skills/ui-ux-pro/SKILL.md"], "glass Hinglish"),
        ("मोशन ग्राफ़िक्स वाला हीरो बनाओ", ["skills/motion-graphics/SKILL.md"], "motion Hindi"),
        ("React Native app screen", ["skills/vercel-react-native-skills/SKILL.md", "skills/ui-ux-pro/SKILL.md"], "React Native"),
        ("security audit karo", ["skills/security-audit/SKILL.md", "skills/production-readiness/SKILL.md"], "security Hinglish"),
    ]
    for prompt, needs, label in cases:
        r = route_text(prompt)
        ok = r.returncode == 0 and all(n in r.stdout for n in needs)
        check(ok, f"router {label}", (r.stdout + r.stderr)[:280])
    r = route_text("hello there")
    check(r.returncode == 0 and r.stdout.strip() == "", "router unrelated silent", r.stdout[:100])
    r = run([PY, "scripts/route-prompt.py", "motion graphics wala hero banao", "--json"])
    try:
        routed = json.loads(r.stdout)
        check(r.returncode == 0 and routed["intent"] and set(routed["full_skills"]) | set(routed["digest_skills"]) == set(skills) and not (set(routed["full_skills"]) & set(routed["digest_skills"])), "route-prompt JSON covers all skills")
    except Exception as exc:
        check(False, "route-prompt JSON parse", str(exc)[:160])

    r = run([PY, "scripts/test-triggers.py"])
    check(r.returncode == 0 and "OK" in r.stdout, "trigger eval suite", (r.stdout + r.stderr)[-320:])

    # guard
    def guard(path, content):
        return run([PY, "hooks/ui-guard.py"], stdin=json.dumps({"tool_input": {"file_path": path, "content": content}}))
    guard_cases = [
        ("page.html", '<img src="a.png">', 2, "guard missing alt"),
        ("page.html", '<img src="a.png" alt="Product">', 0, "guard valid img"),
        ("style.css", ".x{transition:all .3s}", 2, "guard transition all"),
        ("style.css", ".x{transition:opacity .2s}", 2, "guard unreduced css motion"),
        ("style.css", "@media (prefers-reduced-motion: reduce){.x{transition:none}} .x{transition:opacity .2s}", 0, "guard reduced motion present"),
        ("style.css", ".x{outline:none}", 2, "guard outline none"),
        ("style.css", ".x{outline:none}.x:focus-visible{outline:2px solid red}", 0, "guard focus replacement"),
        ("form.html", '<input type="text" name="email">', 2, "guard unlabeled input"),
        ("form.html", '<label for="email">Email</label><input id="email" type="email">', 0, "guard labeled input"),
        ("hero.html", "<h1>Elevate your workflow</h1>", 2, "guard banned copy"),
        ("app.js", 'const k = "ghp_' + "a" * 36 + '";', 2, "guard secret pattern"),
        ("app.js", 'eval("1+1")', 2, "guard eval"),
        ("README.md", "Elevate your workflow <img src=x> <input> eval(1)", 0, "guard skips markdown"),
        ("page.html", '<a href="#">Dead</a>', 2, "guard dead link"),
        ("app.tsx", "<div onClick={go}>x</div>", 2, "guard div onclick"),
        ("app.tsx", "dangerouslySetInnerHTML={{__html: user}}", 2, "guard unsanitized html"),
    ]
    for path, content, code, name in guard_cases:
        r = guard(path, content)
        check(r.returncode == code, name, f"exit {r.returncode}: {r.stderr[:120]}")
    r = run([PY, "hooks/session-brief.py"])
    check(r.returncode == 0 and "NINGX-UITEAM" in r.stdout and "ningx-ui-router" in r.stdout and "PRODUCTION GATE" in r.stdout, "session-brief", r.stderr[:100])

    # production gate on fixtures
    with tempfile.TemporaryDirectory(prefix="ningx-ui-gate-") as td:
        tmp = Path(td)
        okdir, baddir = tmp / "ok", tmp / "bad"
        okdir.mkdir(); baddir.mkdir()
        (okdir / "index.html").write_text('<!doctype html><html><head><title>Real product</title></head><body><h1>Real product</h1><img src="hero.webp" alt="Product hero" width="600" height="400"><button type="button">Add to bag</button></body></html>', encoding="utf-8")
        (baddir / "index.html").write_text('<h1>Elevate your workflow</h1><img src="x.png"><a href="#">click</a>', encoding="utf-8")
        (baddir / "app.js").write_text('const token = "ghp_' + "a" * 36 + '"; eval("1+1");', encoding="utf-8")
        gate = [PY, str(ROOT / "scripts" / "production-gate.py")]
        r = run(gate + ["--target", str(okdir), "--out", str(tmp / "ok-report")])
        check(r.returncode == 0 and "Production gate: PASS" in r.stdout and (tmp / "ok-report.md").is_file() and (tmp / "ok-report.json").is_file(), "production gate hardened fixture PASS", (r.stdout + r.stderr)[-300:])
        r = run(gate + ["--target", str(baddir), "--out", str(tmp / "bad-report")])
        check(r.returncode == 1 and "Production gate: FAIL" in r.stdout and "Security scan" in r.stdout, "production gate vulnerable fixture FAIL", (r.stdout + r.stderr)[-300:])

        # installer tests
        home = tmp / "home"; home.mkdir()
        installer = [PY, str(ROOT / "scripts" / "install-harnesses.py")]
        r = run(installer + ["--harness", "all", "--scope", "global", "--home", str(home), "--dry-run"])
        check(r.returncode == 0 and "copy 37 skills" in r.stdout and not (home / ".claude").exists(), "installer dry-run writes nothing", r.stderr[:200])
        r = run(installer + ["--harness", "all", "--scope", "global", "--home", str(home)])
        check(r.returncode == 0, "installer global all exit 0", (r.stderr or r.stdout)[-300:])
        global_dirs = [".claude/skills", ".agents/skills", ".config/opencode/skills", ".cursor/skills", ".copilot/skills", ".gemini/config/skills"]
        for d in global_dirs:
            count = len([p for p in (home / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (home / d).is_dir() else 0
            check(count == 37, f"installer global skills {d}", str(count))
        for f in [".claude/CLAUDE.md", ".codex/AGENTS.md", ".config/opencode/AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".copilot/copilot-instructions.md", ".codeium/windsurf/memories/global_rules.md", ".gemini/AGENTS.md", ".agents/AGENTS.md"]:
            fp = home / f
            check(fp.exists() and "ningx-uiteam:begin" in fp.read_text(encoding="utf-8") and "ningx-ui-router" in fp.read_text(encoding="utf-8"), f"installer global instruction {f}")
        r = run(installer + ["--harness", "patch-coder", "--scope", "global", "--home", str(home), "--dry-run"])
        check(r.returncode == 0 and "patch-coder (PATCH CODER" in r.stdout, "installer patch-coder dry-run", r.stdout[-200:])
        r = run(installer + ["--harness", "all", "--scope", "global", "--home", str(home), "--uninstall"])
        check(r.returncode == 0, "installer global uninstall exit 0", (r.stderr or r.stdout)[-300:])
        for d in global_dirs:
            left = len([p for p in (home / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (home / d).is_dir() else 0
            check(left == 0, f"uninstall clears {d}", str(left))
        for f in [".claude/CLAUDE.md", ".codex/AGENTS.md", ".config/opencode/AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".copilot/copilot-instructions.md", ".codeium/windsurf/memories/global_rules.md", ".gemini/AGENTS.md", ".agents/AGENTS.md"]:
            fp = home / f
            check(not (fp.exists() and "ningx-uiteam" in fp.read_text(encoding="utf-8")), f"uninstall strips {f}")

        proj = tmp / "project"; proj.mkdir()
        (proj / "AGENTS.md").write_text("# My existing project rules\n\nKeep me.\n", encoding="utf-8")
        r = run(installer + ["--harness", "all", "--scope", "project", "--project-dir", str(proj)], cwd=proj)
        check(r.returncode == 0, "installer project all exit 0", (r.stderr or r.stdout)[-300:])
        for d in [".claude/skills", ".agents/skills", ".opencode/skills", ".cursor/skills", ".github/skills"]:
            count = len([p for p in (proj / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (proj / d).is_dir() else 0
            check(count == 37, f"installer project skills {d}", str(count))
        for f in ["CLAUDE.md", "AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".github/copilot-instructions.md", ".windsurfrules", "GEMINI.md"]:
            fp = proj / f
            check(fp.exists() and "ningx-uiteam:begin" in fp.read_text(encoding="utf-8"), f"installer project instruction {f}")
        check("Keep me." in (proj / "AGENTS.md").read_text(encoding="utf-8"), "installer preserves existing AGENTS.md content")
        r = run(installer + ["--harness", "all", "--scope", "project", "--project-dir", str(proj), "--uninstall"], cwd=proj)
        check(r.returncode == 0, "installer project uninstall exit 0")
        check("Keep me." in (proj / "AGENTS.md").read_text(encoding="utf-8"), "uninstall preserves existing AGENTS.md content")
        for f in ["CLAUDE.md", "AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".github/copilot-instructions.md", ".windsurfrules", "GEMINI.md"]:
            fp = proj / f
            check(not (fp.exists() and "ningx-uiteam" in fp.read_text(encoding="utf-8")), f"uninstall project strips {f}")

    print(f"PASS {len(PASSES)}  FAIL {len(FAILS)}")
    for f in FAILS:
        print("FAIL " + f)
    if FAILS:
        return 1
    print("verify: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
