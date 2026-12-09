#!/usr/bin/env python3
"""Build a Scrivener 3 project (.scriv) from novel/manifest.json and the chapter Markdown.

The Markdown files in novel/chapters/ are the record. The .scriv package is a
generated working copy: rebuild it any time; nothing here edits a chapter file.

Usage (from the repo root):
    python3 novel/tools/build_scrivener.py            # -> novel/build/
    python3 novel/tools/build_scrivener.py --out DIR

Writes:
    <out>/Go South for Cunning.scriv/        Scrivener 3 package (binder + RTF)
    <out>/Go South for Cunning.scriv.zip     the same package, zipped
    <out>/rtf-import/NN Title.rtf            fallback: File > Import > Files...

Stdlib only. Untested against Scrivener itself; see novel/README.md.
"""
import argparse, json, re, uuid, zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

NOVEL = Path(__file__).resolve().parents[1]
UUID_NS = uuid.UUID("6f1c2d3e-9a7b-4c5d-8e0f-1a2b3c4d5e6f")  # fixed: same binder ids every build

# ---------------------------------------------------------------- ids, time
def item_uuid(key):
    return str(uuid.uuid5(UUID_NS, key)).upper()

def stamp(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S +0000")

# ---------------------------------------------------------------- Markdown -> blocks
FRONT_MATTER = re.compile(r"\A---\n.*?\n---\n", re.S)
BREAKS = {"---": "* * *", "***": "* * *", "* * *": "* * *", "⁂": "⁂"}

def md_blocks(md):
    """Split chapter Markdown into (style, text) blocks.

    Styles: prose, quote, quote_last, break, display, footnote, heading.
    Leading YAML front matter, the chapter's own H1/H2 and any rule directly
    under them are dropped: the binder title carries the chapter name.
    """
    md = FRONT_MATTER.sub("", md.replace("\r\n", "\n"), count=1)
    raw = [b.strip("\n") for b in re.split(r"\n\s*\n", md) if b.strip()]
    while raw and (raw[0].startswith("#") or raw[0].strip() in BREAKS):
        raw.pop(0)
    blocks = []
    for b in raw:
        lines = b.split("\n")
        if b.strip() in BREAKS:
            blocks.append(("break", BREAKS[b.strip()]))
        elif all(l.startswith(">") for l in lines):
            qs = [l[1:].lstrip() for l in lines]
            blocks += [("quote", q) for q in qs[:-1]] + [("quote_last", qs[-1])]
        elif lines[0].strip() == "<!-- display -->":
            blocks.append(("display", " ".join(lines[1:])))
        elif lines[0].startswith("[^"):
            blocks.append(("footnote", " ".join(lines)))
        elif lines[0].startswith("#"):
            blocks.append(("heading", lines[0].lstrip("# ")))
        else:
            blocks.append(("prose", " ".join(lines)))
    return blocks

# ---------------------------------------------------------------- RTF
def rtf_escape(s):
    out = []
    for ch in s:
        o = ord(ch)
        if ch in "\\{}":
            out.append("\\" + ch)
        elif o < 128:
            out.append(ch)
        elif o < 0x10000:
            out.append(f"\\u{o if o < 32768 else o - 65536}?")
        else:  # astral plane: UTF-16 surrogate pair
            o -= 0x10000
            for u in (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF)):
                out.append(f"\\u{u - 65536}?")
    return "".join(out)

INLINE = re.compile(r"(\*\*.+?\*\*|\*[^*\s][^*]*?\*)")

def rtf_inline(text):
    parts = []
    for tok in INLINE.split(text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**") and len(tok) > 4:
            parts.append("{\\b " + rtf_inline(tok[2:-2]) + "}")
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            parts.append("{\\i " + rtf_escape(tok[1:-1]) + "}")
        else:
            parts.append(rtf_escape(tok))
    return "".join(parts)

PARA = {
    "prose":      "\\pard\\fi360\\sa120\\f0\\fs24 ",
    "heading":    "\\pard\\sa240\\f0\\fs24\\b ",
    "quote":      "\\pard\\li720\\ri720\\sa0\\f0\\fs22 ",
    "quote_last": "\\pard\\li720\\ri720\\sa240\\f0\\fs22 ",
    "break":      "\\pard\\qc\\sa240\\f0\\fs24 ",
    "display":    "\\pard\\qc\\sa240\\f0\\fs24 ",
    "footnote":   "\\pard\\li360\\sa120\\f0\\fs20 ",
}

def to_rtf(blocks):
    head = "{\\rtf1\\ansi\\ansicpg1252\\uc1\\deff0\n{\\fonttbl{\\f0\\froman\\fcharset0 Times New Roman;}}\n"
    body = []
    for style, text in blocks:
        close = "\\b0" if style == "heading" else ""
        inner = rtf_escape(text) if style == "break" else rtf_inline(text)  # "* * *" is not emphasis
        body.append(PARA[style] + inner + close + "\\par\n")
    return head + "".join(body) + "}\n"

# ---------------------------------------------------------------- binder model
class Node:
    def __init__(self, key, title, kind="Text", compile_=True, synopsis="", md=None, children=None):
        self.uuid, self.title, self.kind = item_uuid(key), title, kind
        self.compile, self.synopsis, self.md = compile_, synopsis, md
        self.children = children or []

def unit_node(unit, missing):
    path = unit.get("file")
    md = None
    if path:
        f = NOVEL / path
        if f.exists():
            md = f.read_text(encoding="utf-8")
        else:
            missing.append(path)
    syn = unit.get("synopsis", "")
    return Node(unit["id"], unit["binder_title"], "Text", unit.get("compile", True), syn, md)

def build_tree(manifest, missing):
    draft = []
    for unit in manifest["units"]:
        if "variants" in unit:
            kids = [unit_node(v, missing) for v in unit["variants"]]
            draft.append(Node(unit["id"], unit["binder_title"], "Folder", unit.get("compile", False),
                              unit.get("synopsis", ""), None, kids))
        else:
            draft.append(unit_node(unit, missing))
    prov = Node("research-provenance", "Provenance (generated from manifest.json)", "Text", False,
                "Where every binder document came from.", provenance_md(manifest))
    return [
        Node("draft", "Manuscript", "DraftFolder", True, "", None, draft),
        Node("research", "Research", "ResearchFolder", False, "", None, [prov]),
        Node("trash", "Trash", "TrashFolder", False),
    ]

def provenance_md(manifest):
    out = []
    def line(u):
        src = u.get("source", {})
        out.append(f"**{u['binder_title']}**: {src.get('kind', 'none')}; {src.get('path', 'no source')}; "
                   f"status {u.get('status', '?')}.")
    for u in manifest["units"]:
        line(u)
        for v in u.get("variants", []):
            line(v)
    return "\n\n".join(out) + "\n"

# ---------------------------------------------------------------- writers
def scrivx(nodes, created):
    def item(n, depth):
        pad = "    " * depth
        x = [f'{pad}<BinderItem UUID="{n.uuid}" Type="{n.kind}" Created="{created}" Modified="{created}">',
             f"{pad}    <Title>{xml_escape(n.title)}</Title>",
             f"{pad}    <MetaData>",
             f"{pad}        <IncludeInCompile>{'Yes' if n.compile else 'No'}</IncludeInCompile>",
             f"{pad}    </MetaData>"]
        if n.children:
            x.append(f"{pad}    <Children>")
            x += [item(c, depth + 2) for c in n.children]
            x.append(f"{pad}    </Children>")
        x.append(f"{pad}</BinderItem>")
        return "\n".join(x)
    ident = item_uuid("project")
    return ('<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n'
            f'<ScrivenerProject Template="No" Version="2.0" Identifier="{ident}" '
            f'Modified="{created}" ModID="{item_uuid("modid")}">\n'
            "    <Binder>\n" + "\n".join(item(n, 2) for n in nodes) + "\n    </Binder>\n"
            "</ScrivenerProject>\n")

def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n.children)

def write_package(nodes, title, out, created):
    pkg = out / f"{title}.scriv"
    data = pkg / "Files" / "Data"
    data.mkdir(parents=True, exist_ok=True)
    (pkg / f"{title}.scrivx").write_text(scrivx(nodes, created), encoding="utf-8")
    for n in walk(nodes):
        if n.md is None and not n.synopsis:
            continue
        d = data / n.uuid
        d.mkdir(exist_ok=True)
        if n.md is not None:
            (d / "content.rtf").write_text(to_rtf(md_blocks(n.md)), encoding="ascii")
        if n.synopsis:
            (d / "synopsis.txt").write_text(n.synopsis, encoding="utf-8")
    return pkg

def write_rtf_import(nodes, out):
    folder = out / "rtf-import"
    folder.mkdir(parents=True, exist_ok=True)
    texts = [n for n in walk(nodes[0].children) if n.md is not None]
    for i, n in enumerate(texts, 1):
        safe = re.sub(r'[\\/:*?"<>|]', "-", n.title)
        (folder / f"{i:02d} {safe}.rtf").write_text(to_rtf(md_blocks(n.md)), encoding="ascii")
    return folder

def zip_dir(src, dest):
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(src.rglob("*")):
            z.write(p, p.relative_to(src.parent))

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=NOVEL / "build")
    args = ap.parse_args()
    manifest = json.loads((NOVEL / "manifest.json").read_text(encoding="utf-8"))
    missing = []
    nodes = build_tree(manifest, missing)
    args.out.mkdir(parents=True, exist_ok=True)
    created = stamp(datetime.now(timezone.utc))
    pkg = write_package(nodes, manifest["title"], args.out, created)
    zip_dir(pkg, args.out / f"{pkg.name}.zip")
    rtf = write_rtf_import(nodes, args.out)
    print(f"package: {pkg}\nzip:     {pkg}.zip\nrtf:     {rtf}")
    for m in missing:
        print(f"note: {m} is not in this checkout; its binder entry is an empty document")

if __name__ == "__main__":
    main()
