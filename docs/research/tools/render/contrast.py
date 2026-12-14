"""WCAG 2.x contrast audit for the report's CSS tokens.

Reads the :root token block from report.css and checks every text/ground and
graphic/ground pair the page actually uses. Thresholds follow
ACCESSIBILITY-RULES-TCF: 4.5:1 for all text (small letterspaced caps count as
normal text), 3:1 for focus rings and frame rules.

Usage: python3 -I contrast.py [path/to/report.css]   exits 1 if any pair fails.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

GROUNDS = ("ground", "panel", "cell")

# (foreground token, minimum ratio, role). Each is checked on every ground.
PAIRS = (
    ("parchment", 4.5, "body prose"),
    ("dim", 4.5, "secondary prose, colophon notes"),
    ("muted", 4.5, "metadata floor"),
    ("gold", 4.5, "headings, small-caps labels"),
    ("gold-bright", 4.5, "display title, card titles"),
    ("rust-text", 4.5, "cost/countermeasure labels, failure numerals"),
    ("blue-text", 4.5, "resonance labels, grid numerals, links, index numerals"),
    ("blue-text", 3.0, "focus ring"),
    ("gold-rule", 3.0, "frame and table rules"),
    ("blue-deco", 3.0, "foliage ornaments, index rule (decorative)"),
    ("rust-deco", 3.0, "failure rings, root line (decorative)"),
)


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def read_tokens(css: str) -> dict[str, str]:
    root = re.search(r":root\s*\{(.*?)\n\}", css, re.S).group(1)
    return dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", root))


def audit(tokens: dict[str, str]) -> list[tuple[str, str, str, float, float, bool]]:
    """Return rows: (fg, ground, role, ratio, minimum, passed)."""
    rows = []
    for fg, minimum, role in PAIRS:
        for g in GROUNDS:
            r = ratio(tokens[fg], tokens[g])
            rows.append((fg, g, role, r, minimum, r >= minimum))
    return rows


def as_markdown(rows) -> str:
    out = ["| Token | Ground | Role | Ratio | Min | Result |", "|---|---|---|---|---|---|"]
    for fg, g, role, r, m, ok in rows:
        out.append(f"| --{fg} | --{g} | {role} | {r:.2f}:1 | {m}:1 | {'pass' if ok else 'FAIL'} |")
    return "\n".join(out)


def main(path: str) -> int:
    rows = audit(read_tokens(Path(path).read_text(encoding="utf-8")))
    print(as_markdown(rows))
    failed = [r for r in rows if not r[5]]
    if failed:
        print(f"\n{len(failed)} pair(s) below threshold.", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name("report.css"))))
