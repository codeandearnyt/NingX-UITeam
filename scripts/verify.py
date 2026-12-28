#!/usr/bin/env python3
"""Verify the NingX-UITeam repository: structure, skills, adapters, maps, links, hooks and installer.

Usage: python scripts/verify.py
Exit 0 = all checks pass; exit 1 = failures listed.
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


def run(args, stdin=None, cwd=None, env=None):
    e = os.environ.copy()
    if env:
        e.update(env)
    return subprocess.run(args, input=stdin, cwd=cwd or ROOT, env=e, text=True, capture_output=True, encoding="utf-8", errors="replace")


def check_links(rel):
    text = read(rel)
    base = (ROOT / rel).parent
    missing = []
    for m in re.finditer(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
        target = m.group(1).strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")) or target.startswith("<"):
            continue
        target = target.split("#")[0]
        if not target:
            continue
        if not (base / target).exists():
            missing.append(target)
    check(not missing, f"links in {rel}", ", ".join(missing[:8]))


def main():
    # --- structure ---
    required = ["AGENTS.md", "DESIGN-LAW.md", "README.md", "USE.md", "LICENSE", "VERSION", "CHANGELOG.md", "CLAUDE.md", "GEMINI.md",
                ".cursor/rules/ningx-uiteam.mdc", ".github/copilot-instructions.md", ".windsurfrules", ".gitattributes", ".gitignore",
                ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "hooks/hooks.json", "hooks/ui-guard.py", "hooks/keyword-trigger.py",
                "hooks/session-brief.py", "references/keyword-triggers.json", "references/skills-index.md", "references/checklists.md",
                "docs/install.md", "docs/harnesses.md", "docs/commands.md", "docs/faq.md", "scripts/install-harnesses.py", "scripts/build-adapters.py"]
    for f in required:
        check((ROOT / f).is_file(), f"exists {f}")
    for rel in ["README.md", "USE.md", "AGENTS.md", "DESIGN-LAW.md"]:
        check_links(rel)

    # --- version ---
    version = read("VERSION").strip()
    plugin = json.loads(read(".claude-plugin/plugin.json"))
    market = json.loads(read(".claude-plugin/marketplace.json"))
    check(plugin["version"] == version, "plugin version == VERSION", f"{plugin['version']} vs {version}")
    check(market["version"] == version and market["plugins"][0]["version"] == version, "marketplace version == VERSION")
    check(plugin["name"] == "ningx-uiteam" and market["plugins"][0]["name"] == "ningx-uiteam", "plugin names")

    # --- skills + adapters ---
    skills = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    check(len(skills) == 32, "32 skills present", f"found {len(skills)}")
    kmap = json.loads(read("references/keyword-triggers.json"))
    map_skills = [e["name"] for e in kmap.get("skills", [])]
    check(sorted(map_skills) == skills, "keyword map covers every skill", f"map {len(map_skills)} vs skills {len(skills)}")
    for e in kmap.get("skills", []):
        check((ROOT / e["path"]).is_file(), f"map path {e['path']}")
        check(bool(e.get("keywords")), f"keywords {e['name']}")
    for s in kmap.get("baseline", {}).get("skills", []):
        check(s in skills, f"baseline skill {s}")
    adapter_files = ["AGENTS.md", "CLAUDE.md", "copilot-instructions.md", "windsurfrules.md", "cursor-rule.md"]
    for name in skills:
        text = read(f"skills/{name}/SKILL.md")
        check(text.startswith("---\n") and "\nname:" in text[:800] and "\ndescription:" in text[:3000], f"frontmatter {name}")
        ad = ROOT / "skills" / name / "assets" / "ide-adapters"
        missing = [f for f in adapter_files if not (ad / f).is_file()]
        check(not missing, f"5 adapters {name}", ", ".join(missing))
        if (ad / "AGENTS.md").is_file():
            check("MANDATORY TRIGGER KEYWORDS" in (ad / "AGENTS.md").read_text(encoding="utf-8"), f"adapter trigger {name}")

    # --- roles, rules, commands, harnesses ---
    agents = sorted(p.stem for p in (ROOT / "agents").glob("*.md"))
    check(len(agents) == 12, "12 agents", f"found {len(agents)}: {agents}")
    for a in agents:
        t = read(f"agents/{a}.md")
        check(t.startswith("---\nname:") and f"name: {a}" in t[:200] and "description:" in t[:900], f"agent frontmatter {a}")
    rules = sorted(p.stem for p in (ROOT / "rules").glob("*.md") if p.name != "README.md")
    check(len(rules) == 10, "10 rule files", f"found {rules}")
    for need in ["design-quality", "anti-slop", "typography", "color-material", "layout-responsive", "motion", "accessibility", "performance", "frontend-security", "keyword-triggers"]:
        check(need in rules, f"rule {need}")
    commands = sorted(p.stem for p in (ROOT / "commands").glob("*.md"))
    check(len(commands) == 7, "7 commands", f"found {commands}")
    harness_docs = sorted(p.stem for p in (ROOT / "harnesses").glob("*.md"))
    check(len(harness_docs) == 8, "8 harness docs", f"found {harness_docs}")

    # --- hooks ---
    r = run([PY, "hooks/keyword-trigger.py"], stdin=json.dumps({"prompt": "make a glassmorphism landing page with 60fps and reduced motion"}))
    check(r.returncode == 0 and "skills/glassmorphism/SKILL.md" in r.stdout and "skills/60fps-animation/SKILL.md" in r.stdout and "skills/accessible-animation/SKILL.md" in r.stdout and "UI build baseline" in r.stdout and "frontend-design" in r.stdout, "keyword-trigger glass/60fps/reduced", (r.stdout + r.stderr)[:300])
    r = run([PY, "hooks/keyword-trigger.py"], stdin='{"prompt":"build a scroll-scrubbed hero with a shader background"}')
    check(r.returncode == 0 and "skills/scroll-world/SKILL.md" in r.stdout and "skills/shader-glsl/SKILL.md" in r.stdout, "keyword-trigger scroll-world/shader", r.stdout[:300])
    r = run([PY, "hooks/keyword-trigger.py"], stdin='{"prompt":"hello there"}')
    check(r.returncode == 0 and r.stdout.strip() == "", "keyword-trigger no match silent", r.stdout[:100])
    r = run([PY, "hooks/keyword-trigger.py"], stdin='not json: glassmorphism')
    check(r.returncode == 0 and "glassmorphism" in r.stdout, "keyword-trigger plain stdin")

    def guard(path, content, extra_env=None):
        return run([PY, "hooks/ui-guard.py"], stdin=json.dumps({"tool_input": {"file_path": path, "content": content}}), env=extra_env)

    cases = [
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
        ("README.md", "Elevate your workflow <img src=x> <input>", 0, "guard skips markdown"),
        ("page.html", '<a href="#">Dead</a>', 2, "guard dead link"),
        ("app.tsx", "<div onClick={go}>x</div>", 2, "guard div onclick"),
        ("app.tsx", "dangerouslySetInnerHTML={{__html: user}}", 2, "guard unsanitized html"),
    ]
    for path, content, code, name in cases:
        r = guard(path, content)
        check(r.returncode == code, name, f"exit {r.returncode}: {r.stderr[:120]}")
    r = run([PY, "hooks/session-brief.py"])
    check(r.returncode == 0 and "NINGX-UITEAM" in r.stdout and "ui-ux-pro" in r.stdout, "session-brief", r.stderr[:100])

    # --- installer on throwaway HOME / project ---
    installer = [PY, str(ROOT / "scripts" / "install-harnesses.py")]
    with tempfile.TemporaryDirectory(prefix="ningx-ui-verify-") as td:
        tmp = Path(td)
        home = tmp / "home"
        home.mkdir()
        r = run(installer + ["--harness", "all", "--scope", "global", "--home", str(home), "--dry-run"])
        check(r.returncode == 0 and "copy 32 skills" in r.stdout and not (home / ".claude").exists(), "installer dry-run writes nothing", r.stderr[:200])
        r = run(installer + ["--harness", "all", "--scope", "global", "--home", str(home)])
        check(r.returncode == 0, "installer global all exit 0", (r.stderr or r.stdout)[-300:])
        global_dirs = [".claude/skills", ".agents/skills", ".config/opencode/skills", ".cursor/skills", ".copilot/skills", ".gemini/config/skills"]
        for d in global_dirs:
            count = len([p for p in (home / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (home / d).is_dir() else 0
            check(count == 32, f"installer global skills {d}", str(count))
        for f in [".claude/CLAUDE.md", ".codex/AGENTS.md", ".config/opencode/AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".copilot/copilot-instructions.md", ".codeium/windsurf/memories/global_rules.md", ".gemini/AGENTS.md", ".agents/AGENTS.md"]:
            fp = home / f
            check(fp.exists() and "ningx-uiteam:begin" in fp.read_text(encoding="utf-8"), f"installer global instruction {f}")
        r = run(installer + ["--harness", "all", "--scope", "global", "--home", str(home), "--uninstall"])
        check(r.returncode == 0, "installer global uninstall exit 0", (r.stderr or r.stdout)[-300:])
        for d in global_dirs:
            left = len([p for p in (home / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (home / d).is_dir() else 0
            check(left == 0, f"uninstall clears {d}", str(left))
        for f in [".claude/CLAUDE.md", ".codex/AGENTS.md", ".config/opencode/AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".copilot/copilot-instructions.md", ".codeium/windsurf/memories/global_rules.md", ".gemini/AGENTS.md", ".agents/AGENTS.md"]:
            fp = home / f
            leaked = fp.exists() and "ningx-uiteam" in fp.read_text(encoding="utf-8")
            check(not leaked, f"uninstall strips {f}")

        proj = tmp / "project"
        proj.mkdir()
        (proj / "AGENTS.md").write_text("# My existing project rules\n\nKeep me.\n", encoding="utf-8")
        r = run(installer + ["--harness", "all", "--scope", "project", "--project-dir", str(proj)], cwd=proj)
        check(r.returncode == 0, "installer project all exit 0", (r.stderr or r.stdout)[-300:])
        for d in [".claude/skills", ".agents/skills", ".opencode/skills", ".cursor/skills", ".github/skills"]:
            count = len([p for p in (proj / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (proj / d).is_dir() else 0
            check(count == 32, f"installer project skills {d}", str(count))
        for f in ["CLAUDE.md", "AGENTS.md", ".cursor/rules/ningx-uiteam.mdc", ".github/copilot-instructions.md", ".windsurfrules", "GEMINI.md"]:
            fp = proj / f
            check(fp.exists() and "ningx-uiteam:begin" in fp.read_text(encoding="utf-8"), f"installer project instruction {f}")
        check("Keep me." in (proj / "AGENTS.md").read_text(encoding="utf-8"), "installer preserves existing AGENTS.md content")
        r = run(installer + ["--harness", "all", "--scope", "project", "--project-dir", str(proj), "--uninstall"], cwd=proj)
        check(r.returncode == 0, "installer project uninstall exit 0", (r.stderr or r.stdout)[-300:])
        check("Keep me." in (proj / "AGENTS.md").read_text(encoding="utf-8"), "uninstall preserves existing AGENTS.md content")
        check("ningx-uiteam" not in (proj / "AGENTS.md").read_text(encoding="utf-8"), "uninstall strips project AGENTS block")
        for d in [".claude/skills", ".agents/skills", ".opencode/skills", ".cursor/skills", ".github/skills"]:
            left = len([p for p in (proj / d).iterdir() if p.is_dir() and (p / "SKILL.md").is_file()]) if (proj / d).is_dir() else 0
            check(left == 0, f"uninstall project clears {d}", str(left))

    print(f"PASS {len(PASSES)}  FAIL {len(FAILS)}")
    if FAILS:
        for f in FAILS:
            print("FAIL " + f)
        return 1
    print("verify: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
