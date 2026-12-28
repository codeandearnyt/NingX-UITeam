#!/usr/bin/env python3
"""NingX-UITeam ui-guard - PreToolUse gate (and standalone pre-commit guard).

Reads Claude Code hook JSON from stdin, extracts the file about to be written
(tool_input.file_path + content/new_string), and blocks mechanical violations
of the ten non-negotiables from AGENTS.md.

Exit 0 -> allow.
Exit 2 -> block; reasons printed to stderr.

Only source files are checked, so README/reference edits are never blocked for
mentioning banned phrases. Profile can be set with NINGX_UI_GUARD_PROFILE or
CLAUDE_PLUGIN_OPTION_HOOK_PROFILE (minimal | standard | strict). Default standard.
"""
from __future__ import annotations

import json
import os
import re
import sys

CODE_EXT = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS = ("node_modules", "dist", "build", ".next", ".nuxt", ".output", "vendor", "coverage", ".git", ".cache")
TOKEN_FILES = ("tokens.css", "tokens.scss", "tokens.less", "tokens.ts", "tokens.js", "motion-tokens.css", "type-system.css")

BANNED_COPY = [
    r"elevate\s+your\s+workflow", r"seamlessly\s+integrate", r"unlock\s+the\s+power\s+of",
    r"built\s+for\s+modern\s+teams", r"\blorem\s+ipsum\b", r"\bacme\s+corp\b", r"\bjane\s+doe\b",
    r"\bjohn\s+smith\b", r"scroll\s+to\s+explore",
]
BANNED_RE = re.compile("|".join(BANNED_COPY), re.IGNORECASE)
SECRET_RE = re.compile(r"(ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{20,}|vcp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")
OUTLINE_NONE_RE = re.compile(r"outline\s*:\s*(?:none|0)(?:\s*!important)?\s*[;}]", re.IGNORECASE)
INPUT_TAG_RE = re.compile(r"<input\b[^>]*>", re.IGNORECASE)
IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
LABEL_FOR_RE = re.compile(r"<label\b[^>]*\bfor\s*=\s*[\"']([^\"']+)[\"']", re.IGNORECASE)
HEX_RE = re.compile(r"(?<![\w&-])#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")


def profile() -> str:
    raw = (os.environ.get("NINGX_UI_GUARD_PROFILE") or os.environ.get("CLAUDE_PLUGIN_OPTION_HOOK_PROFILE") or "standard").lower()
    return raw if raw in ("minimal", "standard", "strict") else "standard"


def extract(payload: dict):
    tool = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else payload
    file_path = tool.get("file_path") or tool.get("path") or ""
    content = tool.get("content")
    if content is None:
        content = tool.get("new_string")
    if content is None:
        content = tool.get("new_str")
    if not isinstance(file_path, str):
        file_path = ""
    if not isinstance(content, str):
        return file_path, None
    return file_path, content


def should_check(file_path: str):
    ext = os.path.splitext(file_path)[1].lower()
    if ext not in CODE_EXT:
        return False
    parts = [p.lower() for p in re.split(r"[\\/]+", file_path) if p]
    if any(p in SKIP_DIRS for p in parts):
        return False
    return True


def attr(tag: str, name: str) -> bool:
    return re.search(rf"\b{re.escape(name)}\s*=", tag, re.IGNORECASE) is not None


def check(file_path: str, content: str):
    prof = profile()
    ext = os.path.splitext(file_path)[1].lower()
    base = os.path.basename(file_path).lower()
    markup = ext in {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".js", ".ts"}
    style = ext in {".css", ".scss", ".sass", ".less"} or "<style" in content
    found = []

    for tag in IMG_TAG_RE.findall(content):
        if not attr(tag, "alt"):
            found.append(("A11Y-ALT", "img without alt attribute"))
            break

    for tag in INPUT_TAG_RE.findall(content):
        t = re.search(r"\btype\s*=\s*[\"']?([\w-]+)", tag, re.IGNORECASE)
        typ = t.group(1).lower() if t else "text"
        if typ in ("hidden", "submit", "button", "reset", "image"):
            continue
        if attr(tag, "aria-label") or attr(tag, "aria-labelledby") or attr(tag, "title"):
            continue
        idm = re.search(r"\bid\s*=\s*[\"']([^\"']+)[\"']", tag, re.IGNORECASE)
        if idm and idm.group(1) in LABEL_FOR_RE.findall(content):
            continue
        found.append(("A11Y-LABEL", "form input without label/aria-label/aria-labelledby"))
        break

    if OUTLINE_NONE_RE.search(content) and ":focus-visible" not in content and ":focus" not in content:
        found.append(("A11Y-FOCUS", "outline: none without a visible focus replacement"))
    if re.search(r"<div\b[^>]*\bonclick\s*=", content, re.IGNORECASE):
        found.append(("A11Y-BUTTON", "<div onclick> used as a button"))
    if re.search(r"transition\s*:\s*all\b|transition-all\b", content, re.IGNORECASE):
        found.append(("PERF-01", "transition: all / transition-all"))
    if style and HEX_RE.search(content) and base not in TOKEN_FILES:
        # Ignore URLs/anchors like href="#fff" or id="#abc" by checking a small context.
        suspicious = []
        for m in HEX_RE.finditer(content):
            before = content[max(0, m.start() - 12):m.start()]
            if re.search(r"(href|src|url|to|from|for|id)\s*=?\s*[\"']?$", before, re.IGNORECASE):
                continue
            suspicious.append(m.group(0))
        if suspicious:
            found.append(("DESIGN-HEX", f"hex literal outside token layer ({', '.join(suspicious[:3])})"))

    has_motion = bool(re.search(r"@keyframes\b|\banimation\s*:|\btransition\s*:", content))
    if has_motion and "prefers-reduced-motion" not in content and ext in {".css", ".scss", ".sass", ".less"}:
        # Components may rely on a global reduced-motion rule; strict also checks markup.
        if prof == "strict" or "<style" not in content and ext in {".css", ".scss", ".sass", ".less"}:
            found.append(("A11Y-MOTION", "animation/transition without a prefers-reduced-motion path in this stylesheet"))

    if BANNED_RE.search(content):
        m = BANNED_RE.search(content)
        found.append(("SLOP-01", f"banned placeholder/marketing copy: '{m.group(0)}'"))
    if re.search(r"href\s*=\s*[\"']#[\"']", content, re.IGNORECASE):
        found.append(("SLOP-02", "dead href=\"#\" link"))
    if re.search(r"dangerouslySetInnerHTML", content) and not re.search(r"DOMPurify|sanitize", content, re.IGNORECASE):
        found.append(("SEC-XSS", "dangerouslySetInnerHTML without DOMPurify/sanitizer"))
    if ext in {".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro", ".html", ".htm"} and re.search(r"(?<![\w.])eval\s*\(|new\s+Function\s*\(|document\.write\s*\(", content):
        found.append(("SEC-EVAL", "dynamic code execution (eval / new Function / document.write)"))
    if SECRET_RE.search(content):
        found.append(("SEC-SECRET", "hardcoded secret/token pattern in source"))

    if prof == "minimal":
        keep = {"A11Y-ALT", "A11Y-LABEL", "A11Y-FOCUS", "A11Y-BUTTON", "PERF-01", "SLOP-01", "SLOP-02", "SEC-XSS", "SEC-SECRET", "A11Y-MOTION"}
        found = [x for x in found if x[0] in keep]
    return found


def main() -> int:
    raw = sys.stdin.read()
    if not raw.strip():
        return 0
    try:
        payload = json.loads(raw)
    except ValueError:
        return 0
    if not isinstance(payload, dict):
        return 0
    file_path, content = extract(payload)
    if not file_path or content is None or not should_check(file_path):
        return 0
    found = check(file_path, content)
    if not found:
        return 0
    sys.stderr.write(f"NINGX UI-GUARD - blocked write to {file_path}\n")
    for code, reason in found:
        sys.stderr.write(f"[{code}] {reason}\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        sys.stderr.write(f"ui-guard internal error: {exc}\n")
        sys.exit(0)
