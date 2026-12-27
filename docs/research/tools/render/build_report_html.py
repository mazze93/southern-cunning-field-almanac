"""Render the cleaned Almanac research report as one self-contained HTML page
in the design system of plate GSC-001.

Usage:
  python3 -I build_report_html.py REPORT.md OUT.html            # full document (repo copy)
  python3 -I build_report_html.py REPORT.md OUT.html --fragment # body-only (Artifact preview)
  python3 -I build_report_html.py REPORT.md OUT.html --regions  # page v1.1.0: regions open and close

--regions wraps each region of the 21-page expansion (the "… spreads" h4
sections) in a <details> element, closed on load, and inlines
report-regions.css and regions.js. Without it the output is the v1.0.0 page,
byte for byte, so the committed v1.0.0 build stays reproducible.

The build refuses to write if any token pair fails contrast (contrast.py).
Report text is never altered: every visible word comes from the Markdown, and
verify_render_text.py proves it. Pages derived from frontmatter (masthead,
colophon) and visual renderings of diagrams carry data-derived so the verifier
can tell them apart from report text.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # sibling modules under python3 -I

import contrast
import ornaments as orn
from md_blocks import (BulletList, Code, Comment, Heading, ListItem, Para, Table,
                       inline, parse_blocks, parse_frontmatter, plain, split_frontmatter)

HERE = Path(__file__).parent
FONTS = ("https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600"
         "&family=IM+Fell+English:ital@0;1&family=Spectral:ital,wght@0,400;0,600;1,400&display=swap")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

# Field labels that open a run inside spread and entity paragraphs.
FIELD_LABELS = ("Symbol", "Relic", "Ritual", "Dates", "Cost", "Resonances", "Countermeasures",
                "Hook", "Icon", "Origin", "Behavior", "Thresholds", "Mechanics",
                "Narrative consequence", "Failure mode")
_FIELD = re.compile(r"(?:^|(?<=; )|(?<=\. )|(?<=\.” ))(" + "|".join(FIELD_LABELS) + r"): ")
_BOLD_LINE = re.compile(r"^\*\*(.+?)\*\*\s*$")
_CELL = re.compile(r"^(\w[\w ]*? cell): (.*)$", re.S)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", plain(text).lower()).strip("-")


# ── Labelled fields (spreads, entities) ──────────────────────────────────


def split_fields(text: str) -> list[tuple[str, str]] | None:
    """Split 'Label: value; Label: value' into pairs. Separators stay in the value."""
    hits = list(_FIELD.finditer(text))
    if not hits or hits[0].start() != 0:
        return None
    out = []
    for n, m in enumerate(hits):
        end = hits[n + 1].start() if n + 1 < len(hits) else len(text)
        out.append((m.group(1), text[m.end():end].rstrip()))
    return out


def render_fields(pairs: list[tuple[str, str]]) -> str:
    rows = "".join(
        f'<dt class="k-{slug(k)}">{esc(k)}<span class="sr-only">:</span></dt><dd>{inline(v)}</dd>'
        for k, v in pairs)
    return f'<dl class="fields">{rows}</dl>'


# ── Block renderers ──────────────────────────────────────────────────────


def render_list(items: list[ListItem], cls: str = "") -> str:
    attr = f' class="{cls}"' if cls else ""
    lis = "".join(
        f"<li>{inline(it.text)}{render_list(it.children) if it.children else ''}</li>" for it in items)
    return f"<ul{attr}>{lis}</ul>"


def render_para(p: Para, cls: str = "") -> str:
    parts = []
    for n, line in enumerate(p.lines):
        hard = line.endswith("  ") and n < len(p.lines) - 1
        parts.append(inline(line.rstrip()) + ("<br>" if hard else ("" if n == len(p.lines) - 1 else " ")))
    attr = f' class="{cls}"' if cls else ""
    return f"<p{attr}>{''.join(parts)}</p>"


def render_table(t: Table, caption: str | None = None) -> str:
    is_grid = t.header[0].startswith("Region row")
    head = "".join(f'<th scope="col">{inline(h)}</th>' for h in t.header)
    body = []
    for r_i, row in enumerate(t.rows):
        cells = [f'<th scope="row">{inline(row[0])}</th>']
        for c_i, cell in enumerate(row[1:]):
            col = esc(plain(t.header[c_i + 1]))
            if is_grid:
                n = r_i * 7 + c_i + 1
                cls = ' class="center"' if n == 25 else ""
                idx = f'<span class="idx" aria-hidden="true" data-derived>{n}</span>'
                cells.append(f'<td{cls} data-col="{col}">{idx}{inline(cell)}</td>')
            else:
                cells.append(f'<td data-col="{col}">{inline(cell)}</td>')
        body.append(f"<tr>{''.join(cells)}</tr>")
    cls = "grid reflow" if is_grid else "reflow"
    cap = f"<caption>{esc(caption)}</caption>" if caption else ""
    region = ' tabindex="0" role="region" aria-label="Scrollable table"'
    table = (f'<div class="table-wrap"{region}><table class="{cls}">{cap}<thead><tr>{head}</tr></thead>'
             f'<tbody>{"".join(body)}</tbody></table></div>')
    if is_grid:
        return f'<figure class="grid-figure">{orn.COMPASS}{table}</figure>'
    return table


def _flowchart_edges(src: str) -> list[tuple[str, str]]:
    labels: dict[str, str] = {}
    edges = []
    node = r"(\w+)(?:\[([^\]]+)\])?"
    for line in src.splitlines():
        m = re.match(r"\s*" + node + r"\s*-->\s*" + node + r"\s*$", line)
        if not m:
            continue
        a, al, b, bl = m.groups()
        labels.setdefault(a, al or a)
        labels.setdefault(b, bl or b)
        edges.append((a, b))
    return [(labels[a], labels[b]) for a, b in edges]


def render_flowchart(src: str) -> str:
    grouped: dict[str, list[str]] = {}
    for a, b in _flowchart_edges(src):
        grouped.setdefault(a, []).append(b)
    rows = "".join(
        f'<li><span class="from">{esc(a)}</span><span class="arrow" aria-hidden="true">→</span>'
        f'<span class="to"><span class="sr-only">leads to </span>{esc(", ".join(bs))}</span></li>'
        for a, bs in grouped.items())
    return (f'<figure class="diagram"><figcaption data-derived>Entity relationships, read as a ledger'
            f'</figcaption><ul class="relations" data-derived>{rows}</ul>{_source(src)}</figure>')


def render_timeline(src: str) -> str:
    items, title = [], ""
    for line in src.splitlines()[1:]:
        s = line.strip()
        if s.startswith("title "):
            title = s[6:]
        elif " : " in s:
            when, what = s.split(" : ", 1)
            items.append(f'<li><span class="when">{esc(when)}</span><span class="what">{esc(what)}</span></li>')
    return (f'<figure class="diagram"><figcaption data-derived>{esc(title)}</figcaption>'
            f'<ol class="calendar" data-derived>{"".join(items)}</ol>{_source(src)}</figure>')


def _source(src: str) -> str:
    return (f'<details class="source"><summary data-derived>Diagram source (Mermaid)</summary>'
            f'<pre><code>```mermaid\n{esc(src)}\n```</code></pre></details>')


def render_code(c: Code) -> str:
    if c.lang == "mermaid" and c.text.lstrip().startswith("flowchart"):
        return render_flowchart(c.text)
    if c.lang == "mermaid" and c.text.lstrip().startswith("timeline"):
        return render_timeline(c.text)
    return f"<pre><code>{esc(c.text)}</code></pre>"


# ── Card grouping: spreads and entities ──────────────────────────────────


def card_title(p: Para) -> tuple[str, str] | None:
    """(title, rest) when a paragraph opens with a bold title line followed by fields."""
    m = _BOLD_LINE.match(p.lines[0].rstrip())
    if not m or len(p.lines) < 2:
        return None
    rest = " ".join(l.rstrip() for l in p.lines[1:])
    return (m.group(1), rest) if split_fields(rest) else None


def cell_of(p: Para) -> tuple[str, list] | None:
    m = _CELL.match(" ".join(l.rstrip() for l in p.lines))
    if not m:
        return None
    pairs = split_fields(m.group(2))
    return (m.group(1), pairs) if pairs else None


# ── Document walk ────────────────────────────────────────────────────────


class Renderer:
    """Walks blocks in order; keeps just enough state to group cards and lists."""

    def __init__(self, blocks: list, regions: bool = False):
        self.blocks = blocks
        self.regions = regions      # page v1.1.0: wrap each "… spreads" region in <details>
        self.region_open = False
        self.region_tools_done = False
        self.out: list[str] = []
        self.toc: list[tuple[int, str, str, str]] = []  # (level, id, text, numeral)
        self.h2_count = 0
        self.first_para_done = False
        self.title = ""

    def run(self) -> str:
        i = 0
        while i < len(self.blocks):
            i = self.step(i)
        self.close_region()
        return "".join(self.out)

    def step(self, i: int) -> int:
        b = self.blocks[i]
        if isinstance(b, Heading):
            self.heading(i, b)
            return i + 1
        if isinstance(b, Para):
            return self.para(i, b)
        if isinstance(b, BulletList):
            self.out.append(render_list(b.items))
        elif isinstance(b, Table):
            self.out.append(render_table(b, self.caption_for(b)))
        elif isinstance(b, Code):
            self.out.append(render_code(b))
        elif isinstance(b, Comment):
            if "--" in b.text[4:-3]:
                raise ValueError(f"comment would break HTML: {b.text[:60]}")
            self.out.append(b.text)  # kept as an HTML comment, invisible, as in the Markdown
        return i + 1

    def caption_for(self, t: Table) -> str | None:
        return None  # captions would add words not in the report; headings above each table name it

    def heading(self, i: int, h: Heading) -> None:
        if h.level <= 4:
            self.close_region()
        if h.level == 1:
            self.title = h.text
            return
        hid = slug(h.text)
        if self.regions and h.level == 4 and plain(h.text).endswith(" spreads"):
            self.open_region(i, hid, h)
            return
        if h.level == 2:
            numeral = ROMAN[self.h2_count]
            if self.h2_count:
                self.out.append(orn.ornament_divider())
            self.h2_count += 1
            self.toc.append((2, hid, plain(h.text), numeral))
            self.out.append(f'<h2 id="{hid}"><span class="num" aria-hidden="true" data-derived>'
                            f'{numeral}</span><span>{inline(h.text)}</span></h2>')
            return
        if h.level == 3:
            self.toc.append((3, hid, plain(h.text), ""))
        self.out.append(f'<h{h.level} id="{hid}">{inline(h.text)}</h{h.level}>')

    # ── Page v1.1.0 regions ──────────────────────────────────────────────

    def spread_count(self, i: int) -> int:
        """Spreads under the heading at i, up to the next heading of level 4 or above."""
        n = 0
        for b in self.blocks[i + 1:]:
            if isinstance(b, Heading) and b.level <= 4:
                break
            if isinstance(b, Para) and (ct := card_title(b)) and ct[0].endswith(" spread"):
                n += 1
        return n

    def open_region(self, i: int, hid: str, h: Heading) -> None:
        if not self.region_tools_done:
            # Toolbar words are not report text: data-derived keeps them out of the verifier.
            self.out.append('<div class="region-tools" data-derived hidden>'
                            '<button type="button" data-regions="open">Open all regions</button>'
                            '<button type="button" data-regions="close">Close all regions</button></div>')
            self.region_tools_done = True
        n = self.spread_count(i)
        count = f'<span class="count" data-derived>{n} spread{"" if n == 1 else "s"}</span>'
        self.out.append(f'<details class="region"><summary><h4 id="{hid}">{inline(h.text)}</h4>'
                        f'{count}</summary>')
        self.region_open = True

    def close_region(self) -> None:
        if self.region_open:
            self.out.append("</details>")
            self.region_open = False

    def para(self, i: int, p: Para) -> int:
        nxt = self.blocks[i + 1] if i + 1 < len(self.blocks) else None
        bold = _BOLD_LINE.match(p.lines[0].rstrip()) if len(p.lines) == 1 else None
        if bold and isinstance(nxt, BulletList):
            return self.kicker_list(i, bold.group(1))
        if (ct := card_title(p)) is not None:
            return self.card(i, *ct)
        cls = "lede" if not self.first_para_done else ""
        self.first_para_done = True
        self.out.append(render_para(p, cls))
        return i + 1

    def kicker_list(self, i: int, title: str) -> int:
        if title.startswith("Tier "):
            return self.chain(i)
        lst = self.blocks[i + 1]
        cls = {"Core mechanic": "panels", "Failure modes (story engines)": "failures"}.get(title, "")
        self.out.append(f'<p class="kicker"><strong>{inline(title)}</strong></p>')
        self.out.append(render_list(lst.items, cls))
        return i + 2

    def chain(self, i: int) -> int:
        parts = []
        while i + 1 < len(self.blocks) and isinstance(self.blocks[i], Para):
            m = _BOLD_LINE.match(self.blocks[i].lines[0].rstrip())
            if not (m and m.group(1).startswith("Tier ") and isinstance(self.blocks[i + 1], BulletList)):
                break
            parts.append(f'<p class="kicker"><strong>{inline(m.group(1))}</strong></p>')
            parts.append(render_list(self.blocks[i + 1].items))
            i += 2
        self.out.append(f'<div class="chain">{"".join(parts)}</div>')
        return i

    def card(self, i: int, title: str, rest: str) -> int:
        is_spread = title.endswith(" spread")
        tag, cls = ("h5", "spread") if is_spread else ("h4", "entity")
        body = [f"<{tag}><strong>{inline(title)}</strong></{tag}>", render_fields(split_fields(rest))]
        i += 1
        while is_spread and i < len(self.blocks) and isinstance(self.blocks[i], Para):
            cell = cell_of(self.blocks[i])
            if not cell:
                break
            body.append(f'<div class="cell"><h6>{esc(cell[0])}<span class="sr-only">:</span></h6>'
                        f'{render_fields(cell[1])}</div>')
            i += 1
        self.out.append(f'<article class="{cls}">{"".join(body)}</article>')
        return i


# ── Page frame: masthead, index, colophon ────────────────────────────────


def masthead(title: str, meta: dict) -> str:
    the, _, rest = title.partition(" ")
    sub = meta["title"].split(":")[-1].strip()
    return (
        '<header class="masthead">'
        '<div class="masthead-row" data-derived>'
        f'<p class="stamp">Research report<b>No. v{esc(meta["version"])}</b>{esc(meta["status"].replace("-", " "))}</p>'
        f'<p class="stamp">Received<b>{esc(meta["received"])}</b>Cleaned {esc(meta["cleaned"])}</p>'
        f'</div>{orn.STAR}'
        f'<h1><span class="the">{esc(the)}</span> {esc(rest)}</h1>'
        f'<p class="sub" data-derived>{esc(sub)}</p>{orn.sprig_pair()}</header>')


def index_rail(toc) -> str:
    items, open_sub = [], False
    for level, hid, text, numeral in toc:
        if level == 2:
            if open_sub:
                items.append("</ol></li>")
                open_sub = False
            elif items:
                items.append("</li>")
            items.append(f'<li><a href="#{hid}"><span class="num">{numeral}</span>{esc(text)}</a>')
        else:
            if not open_sub:
                items.append("<ol>")
                open_sub = True
            items.append(f'<li><a href="#{hid}">{esc(text)}</a></li>')
    items.append("</ol></li>" if open_sub else "</li>")
    return (f'<nav class="index-rail" aria-labelledby="index-title" data-derived>'
            f'<h2 id="index-title">Index</h2><ol>{"".join(items)}</ol></nav>')


def colophon(meta: dict, regions: bool = False) -> str:
    strip_keys = ("version", "status", "received", "cleaned", "cleaned_by", "source_file", "source_sha256")
    strip = "".join(f'<li><span class="k">{esc(k.replace("_", " "))}</span>{esc(str(meta[k]))}</li>'
                    for k in strip_keys)
    notes = "".join(f"<li>{esc(n)}</li>" for n in meta["cleaning_notes"])
    ent_rows = "".join(
        f'<tr><th scope="row">{esc(e["name"])}</th><td data-col="Type">{esc(e["type"].replace("_", " "))}</td>'
        f'<td data-col="Note">{esc(e["note"])}</td></tr>' for e in meta["entity_metadata_removed"])
    return (
        '<footer class="colophon" data-derived>'
        '<h2>Colophon</h2>'
        f'<ul class="strip">{strip}<li><span class="k">tags</span>{esc(", ".join(meta["tags"]))}</li></ul>'
        f'<p>Cleaning notes from the v1.0.0 frontmatter:</p><ol>{notes}</ol>'
        '<p>Entity notes kept in the frontmatter, since the cleaned text shows only each name:</p>'
        '<div class="table-wrap"><table class="reflow"><thead><tr><th scope="col">Name</th>'
        f'<th scope="col">Type</th><th scope="col">Note</th></tr></thead><tbody>{ent_rows}</tbody></table></div>'
        '<p>Rendered from almanac-research-report_v1.0.0.md by docs/research/tools/render/build_report_html.py. '
        'Design carried forward from plate GSC-001 (cover art, Series I Plate I). '
        'verify_render_text.py checks that every word of the report appears here unchanged and in order.</p>'
        + ('<p>Page v1.1.0: each region of the 21-page almanac expansion opens and closes, '
           'and every region opens when the page is printed.</p>' if regions else '')
        + f'{orn.ROOTS}</footer>')


def page(md_text: str, fragment: bool, regions: bool = False) -> str:
    fm, body = split_frontmatter(md_text)
    meta = parse_frontmatter(fm)
    r = Renderer(parse_blocks(body), regions)
    main_html = r.run()
    css = (HERE / "report.css").read_text(encoding="utf-8")
    if regions:
        css += "\n" + (HERE / "report-regions.css").read_text(encoding="utf-8")
    title = "Southern Cunning Research Report" + (" v1.1.0" if regions else "")
    head = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta name="description" content="{esc(meta["title"])}, v{esc(meta["version"])}, '
            f'rendered in the design of plate GSC-001.">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            f'<link rel="stylesheet" href="{FONTS}">\n<style>\n{css}</style>\n')
    content = (f'<a class="skip" href="#report" data-derived>Skip to the report</a>\n<div class="plate">'
               f'{masthead(r.title, meta)}<div class="folio">{index_rail(r.toc)}'
               f'<main id="report" tabindex="-1">{main_html}{colophon(meta, regions)}</main></div></div>\n')
    if regions:
        content += f'<script>\n{(HERE / "regions.js").read_text(encoding="utf-8")}</script>\n'
    if fragment:
        return head + content
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'{head}</head>\n<body>\n{content}</body>\n</html>\n')


def main(argv: list[str]) -> int:
    src, out = Path(argv[1]), Path(argv[2])
    rows = contrast.audit(contrast.read_tokens((HERE / "report.css").read_text(encoding="utf-8")))
    failed = [r for r in rows if not r[5]]
    if failed:
        print(contrast.as_markdown(failed), file=sys.stderr)
        return 1
    if out.exists() and "--fragment" not in argv:
        print(f"refusing to overwrite {out}; write a new version instead", file=sys.stderr)
        return 1
    out.write_text(page(src.read_text(encoding="utf-8"), "--fragment" in argv, "--regions" in argv),
                   encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
