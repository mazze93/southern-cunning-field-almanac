"""Parse the research report's Markdown into blocks.

Scope: the subset this report uses (frontmatter, #..#### headings, paragraphs
with two-space line breaks, nested "- " lists, pipe tables, fenced code, and
single-line HTML comments). Anything else would surface as a plain paragraph,
so a new construct shows up visibly instead of disappearing.

Pure functions only. No I/O.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field

# ── Block types ──────────────────────────────────────────────────────────


@dataclass
class Heading:
    level: int
    text: str


@dataclass
class Para:
    lines: list[str]  # raw lines; a line ending in two spaces is a hard break


@dataclass
class ListItem:
    text: str
    children: list["ListItem"] = field(default_factory=list)


@dataclass
class BulletList:
    items: list[ListItem]


@dataclass
class Table:
    header: list[str]
    rows: list[list[str]]


@dataclass
class Code:
    lang: str
    text: str


@dataclass
class Comment:
    text: str


# ── Frontmatter ──────────────────────────────────────────────────────────

_ENTITY = re.compile(r'\{type: (?P<type>[^,]+), name: "(?P<name>[^"]*)", note: "(?P<note>[^"]*)"\}')


def split_frontmatter(text: str) -> tuple[str, str]:
    """Return (frontmatter_text, body). Body starts after the closing ---."""
    if not text.startswith("---\n"):
        return "", text
    end = text.index("\n---\n", 4)
    return text[4:end], text[end + 5:]


def parse_frontmatter(fm: str) -> dict:
    """Parse the flat YAML subset used by this report's frontmatter."""
    meta: dict = {}
    key = None
    for line in fm.splitlines():
        if line.startswith("  - "):
            item = line[4:].strip()
            m = _ENTITY.fullmatch(item)
            meta[key].append(m.groupdict() if m else item.strip('"'))
            continue
        k, _, v = line.partition(":")
        key = k.strip()
        v = v.split("  #")[0].strip()
        if not v:
            meta[key] = []
        elif v.startswith("["):
            meta[key] = [s.strip() for s in v.strip("[]").split(",")]
        else:
            meta[key] = v.strip('"')
    return meta


# ── Blocks ───────────────────────────────────────────────────────────────

_LIST_LINE = re.compile(r"^( *)- (.*)$")


def _parse_list(lines: list[str]) -> BulletList:
    root: list[ListItem] = []
    stack: list[tuple[int, list[ListItem]]] = [(-1, root)]
    for line in lines:
        m = _LIST_LINE.match(line)
        depth, text = len(m.group(1)) // 2, m.group(2)
        while stack[-1][0] >= depth:
            stack.pop()
        item = ListItem(text.rstrip())
        stack[-1][1].append(item)
        stack.append((depth, item.children))
    return BulletList(root)


def _cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def _parse_table(lines: list[str]) -> Table:
    return Table(_cells(lines[0]), [_cells(r) for r in lines[2:]])


def parse_blocks(body: str) -> list:
    """Split the Markdown body into a flat list of blocks."""
    lines = body.split("\n")
    blocks: list = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("```"):
            j = lines.index("```", i + 1)
            blocks.append(Code(line[3:].strip(), "\n".join(lines[i + 1:j])))
            i = j + 1
            continue
        if line.startswith("<!--"):
            blocks.append(Comment(line))
            i += 1
            continue
        if m := re.match(r"^(#{1,6}) (.*)$", line):
            blocks.append(Heading(len(m.group(1)), m.group(2).strip()))
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].strip() and not lines[j].startswith(("#", "```", "<!--")):
            j += 1
        chunk = lines[i:j]
        k = next((n for n, c in enumerate(chunk) if _LIST_LINE.match(c)), None)
        if k and all(_LIST_LINE.match(c) for c in chunk[k:]):
            # paragraph immediately followed by a list, with no blank line between
            blocks.extend([Para(chunk[:k]), _parse_list(chunk[k:])])
        elif all(_LIST_LINE.match(c) for c in chunk):
            blocks.append(_parse_list(chunk))
        elif all(c.startswith("|") for c in chunk):
            blocks.append(_parse_table(chunk))
        else:
            blocks.append(Para(chunk))
        i = j
    return blocks


# ── Inline ───────────────────────────────────────────────────────────────


def inline(text: str) -> str:
    """Escape, then apply ***x***, **x**, *x*. Output is safe static markup."""
    s = html.escape(text, quote=False)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def plain(text: str) -> str:
    """Text with Markdown emphasis removed, for slugs and table-of-contents entries."""
    return re.sub(r"\*+", "", text)
