#!/usr/bin/env python3
"""WCAG contrast checker for ui-ux-pro.

Usage:
  python contrast.py "#f2f4fb" "#05070d"
  python contrast.py "#f2f4fb" "#05070d" --large
  python contrast.py "#fff:#000" "#777:#fff" --json
  python contrast.py                 # runs built-in self-test

Accepts #rgb, #rgba, #rrggbb, #rrggbbaa, rgb()/rgba(). Alpha is composited
over the background; translucent backgrounds are composited over white.
"""
from __future__ import annotations

import json
import re
import sys

AA_NORMAL = 4.5
AA_LARGE = 3.0
AAA_NORMAL = 7.0
AAA_LARGE = 4.5


def parse_color(value: str):
    v = value.strip().lower()
    named = {"white": "#ffffff", "black": "#000000", "transparent": "rgba(0,0,0,0)"}
    v = named.get(v, v)

    if v.startswith("#"):
        h = v[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h)
        if len(h) == 6:
            h += "ff"
        if len(h) != 8 or not re.fullmatch(r"[0-9a-f]{8}", h):
            raise ValueError(f"Invalid hex color: {value}")
        return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4, 6))

    m = re.fullmatch(r"rgba?\(([^)]+)\)", v)
    if m:
        parts = [p.strip() for p in re.split(r"[,\s/]+", m.group(1)) if p.strip()]
        if len(parts) not in (3, 4):
            raise ValueError(f"Invalid rgb color: {value}")
        rgb = []
        for p in parts[:3]:
            if p.endswith("%"):
                rgb.append(max(0.0, min(1.0, float(p[:-1]) / 100.0)))
            else:
                rgb.append(max(0.0, min(1.0, float(p) / 255.0)))
        a = 1.0
        if len(parts) == 4:
            a = float(parts[3][:-1]) / 100.0 if parts[3].endswith("%") else float(parts[3])
            a = max(0.0, min(1.0, a))
        return (rgb[0], rgb[1], rgb[2], a)

    raise ValueError(f"Unsupported color: {value}")


def composite(fg, bg):
    """Composite fg over opaque bg. If bg is translucent, put it over white."""
    if bg[3] < 1.0:
        bg = composite(bg, (1.0, 1.0, 1.0, 1.0))
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def luminance(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg_value: str, bg_value: str) -> float:
    bg = parse_color(bg_value)
    fg = composite(parse_color(fg_value), bg)
    composed_bg = composite(bg, (1.0, 1.0, 1.0, 1.0))
    l1, l2 = luminance(fg), luminance(composed_bg)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def evaluate(fg: str, bg: str, large: bool = False) -> dict:
    ratio = contrast_ratio(fg, bg)
    aa_req = AA_LARGE if large else AA_NORMAL
    aaa_req = AAA_LARGE if large else AAA_NORMAL
    return {
        "fg": fg,
        "bg": bg,
        "large": large,
        "ratio": round(ratio, 2),
        "aa": ratio >= aa_req,
        "aaa": ratio >= aaa_req,
        "aa_required": aa_req,
    }


def self_test() -> int:
    assert round(contrast_ratio("#000", "#fff"), 2) == 21.0
    assert contrast_ratio("#767676", "#fff") >= 4.5
    assert contrast_ratio("#777777", "#fff") < 4.5
    assert contrast_ratio("rgba(255,255,255,0.5)", "#000") > 5.0
    print("contrast.py self-test passed: #000/#fff=21.0, #767676/#fff>=4.5, alpha compositing ok")
    return 0


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    if "--help" in flags or "-h" in argv:
        print(__doc__)
        return 0
    if not args:
        return self_test()

    pairs = []
    if len(args) == 2 and ":" not in args[0]:
        pairs.append((args[0], args[1]))
    else:
        for item in args:
            if ":" not in item:
                print(f"Expected fg:bg pair, got {item!r}", file=sys.stderr)
                return 2
            fg, bg = item.split(":", 1)
            pairs.append((fg, bg))

    results = []
    failed = False
    for fg, bg in pairs:
        try:
            r = evaluate(fg, bg, large="--large" in flags)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        results.append(r)
        if not r["aa"]:
            failed = True

    if "--json" in flags:
        print(json.dumps(results, indent=2))
    else:
        print(f"{'foreground':<12} {'background':<12} {'ratio':>7}  {'AA':>4}  {'AAA':>4}  required")
        for r in results:
            print(
                f"{r['fg']:<12} {r['bg']:<12} {r['ratio']:>7}:1  "
                f"{'PASS' if r['aa'] else 'FAIL':>4}  {'PASS' if r['aaa'] else 'FAIL':>4}  {r['aa_required']}:1"
            )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
