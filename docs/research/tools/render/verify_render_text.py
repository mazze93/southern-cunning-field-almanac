"""Prove the rendered page carries the report's text unchanged and in order.

Usage: python3 -I verify_render_text.py REPORT.md RENDERED.html

Report side: the Markdown body with frontmatter, HTML comments, emphasis
asterisks, heading hashes, list dashes, and table pipes and separator rows removed.
Code-fence markers stay: the page shows the Mermaid source with its fence.
Page side: visible and screen-reader text, skipping <head>, aria-hidden
ornaments and anything marked data-derived (masthead stamps, index, colophon,
diagram ledgers that restate the Mermaid source shown verbatim beside them).
Both are split on whitespace and compared word for word. Exits 1 on any diff.
"""
from __future__ import annotations

import difflib
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

BLOCK = {"p", "li", "dt", "dd", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6", "div",
         "article", "pre", "figure", "figcaption", "summary", "details", "tr", "ul", "ol", "dl",
         "header", "footer", "nav", "main", "br", "table", "thead", "tbody"}
VOID = {"br", "meta", "link", "img", "hr", "input"}
SKIP_TAGS = {"head", "style", "script", "title"}


class TextOf(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip_depth = 0
        self.stack: list[bool] = []  # per open element: does it start a skipped subtree

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in BLOCK:
            self.parts.append(" ")
        if tag in VOID:
            return
        skipped = tag in SKIP_TAGS or "data-derived" in a or a.get("aria-hidden") == "true"
        self.stack.append(skipped)
        self.skip_depth += skipped

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack:
            self.skip_depth -= self.stack.pop()
        if tag in BLOCK:
            self.parts.append(" ")

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)


def page_words(html_text: str) -> list[str]:
    p = TextOf()
    p.feed(html_text)
    return "".join(p.parts).split()


def report_words(md_text: str) -> list[str]:
    body = md_text.split("\n---\n", 1)[1]
    body = re.sub(r"<!--.*?-->", " ", body)
    lines = []
    for line in body.split("\n"):
        if re.fullmatch(r"\|?(\s*-+\s*\|)+\s*-*\s*\|?", line.strip()):
            continue  # table separator row
        line = re.sub(r"^#{1,6} ", "", line)
        line = re.sub(r"^\s*- ", "", line)
        line = line.replace("|", " ")
        lines.append(line)
    return "\n".join(lines).replace("*", "").split()


def main(md_path: str, html_path: str) -> int:
    a = report_words(Path(md_path).read_text(encoding="utf-8"))
    b = page_words(Path(html_path).read_text(encoding="utf-8"))
    ok = a == b
    print(f"report words: {len(a)} | page words: {len(b)} | identical: {ok}")
    if not ok:
        for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op[0] != "equal":
                print(op[0], a[op[1]:op[2]][:12], "->", b[op[3]:op[4]][:12])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
