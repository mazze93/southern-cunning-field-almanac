"""Inline SVG ornaments echoing plate GSC-001. All decorative: aria-hidden, no text.

Each ornament draws with currentColor so its color comes from a CSS token
(gold, blue-deco or rust-deco), never from a literal in this file.
"""

_SVG = '<svg viewBox="{vb}" aria-hidden="true" focusable="false" class="{cls}">{body}</svg>'

# Eight-point star from the plate's top cartouche.
STAR = _SVG.format(vb="0 0 40 40", cls="star", body=(
    '<path fill="currentColor" d="M20 2 L23 17 L38 20 L23 23 L20 38 L17 23 L2 20 L17 17 Z"/>'
    '<path fill="currentColor" d="M20 9 L21.6 18.4 L31 20 L21.6 21.6 L20 31 L18.4 21.6 L9 20 L18.4 18.4 Z" '
    'transform="rotate(45 20 20)"/>'))

# Sprig of leaves, the plate's dusty blue foliage. Stem and leaves both use currentColor.
SPRIG = _SVG.format(vb="0 0 80 32", cls="sprig", body=(
    '<path d="M2 16 C 24 16, 48 15, 78 10" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    '<path fill="currentColor" d="M18 16 C 20 8, 27 5, 31 5 C 29 10, 25 15, 18 16 Z"/>'
    '<path fill="currentColor" d="M26 16 C 29 23, 35 27, 40 27 C 37 21, 32 17, 26 16 Z"/>'
    '<path fill="currentColor" d="M40 15 C 43 7, 50 4, 55 4 C 52 10, 47 14, 40 15 Z"/>'
    '<path fill="currentColor" d="M50 14 C 54 20, 60 23, 65 22 C 61 17, 56 14, 50 14 Z"/>'
    '<path fill="currentColor" d="M62 12 C 65 6, 70 4, 75 5 C 72 9, 68 12, 62 12 Z"/>'))

# Compass rose for the 7x7 grid (the plate frames its grid with N/E/S/W arrows).
COMPASS = _SVG.format(vb="0 0 40 40", cls="compass", body=(
    '<circle cx="20" cy="20" r="12" fill="none" stroke="currentColor" stroke-width="1"/>'
    '<path fill="currentColor" d="M20 1 L23 20 L20 39 L17 20 Z"/>'
    '<path fill="currentColor" d="M1 20 L20 17 L39 20 L20 23 Z"/>'))

# Root line for the foot of the page (the plate's rust roots).
ROOTS = _SVG.format(vb="0 0 400 56", cls="roots", body=(
    '<g fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round">'
    '<path d="M0 6 H400"/>'
    '<path d="M80 6 C 78 20, 70 30, 56 44 M76 22 C 84 32, 92 38, 100 52 M66 34 C 60 40, 50 44, 40 46"/>'
    '<path d="M200 6 C 200 22, 196 34, 188 50 M200 20 C 208 30, 216 40, 222 54 M194 36 C 184 40, 176 42, 166 48"/>'
    '<path d="M320 6 C 322 20, 330 30, 344 44 M324 22 C 316 32, 308 38, 300 52 M334 34 C 340 40, 350 44, 360 46"/>'
    '</g>'))


def ornament_divider() -> str:
    """Gold rule with a blue sprig at its centre; used between H2 sections."""
    return f'<div class="ornament" aria-hidden="true">{SPRIG}</div>'


def sprig_pair() -> str:
    """Two mirrored blue sprigs under the masthead subtitle."""
    return f'<div class="sprig-pair" aria-hidden="true">{SPRIG}{SPRIG}</div>'
