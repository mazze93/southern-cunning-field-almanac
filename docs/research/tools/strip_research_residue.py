# Usage: python3 -I strip_research_residue.py SOURCE.md OUT_BODY.md
"""Mechanical residue strip for the Almanac research report.
Removes research-tool tokens delimited by U+E200 / U+E202 / U+E201.
Changes nothing else except closing five unbalanced '**' runs (logged)."""
import json, re, sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
S, E, M = '', '', ''
TOK = re.compile(r'( ?)' + S + r'(\w+)' + M + r'([^' + E + r']*)' + E)
log = []

def repl(m):
    sp, kind, body = m.groups()
    if kind == 'cite':
        return ''
    if kind == 'entity':
        typ, name = json.loads(body)[:2]
        return sp + (f'*{name}*' if typ == 'book' else name)
    if kind == 'image_group':
        g = json.loads(body)
        q = '; '.join(g['query'])
        return sp + (f'<!-- image_group placeholder from the research tool, removed in v1.0.0. '
                     f'layout={g["layout"]}, aspect_ratio={g["aspect_ratio"]}, '
                     f'num_per_query={g.get("num_per_query")}. Queries: {q} -->')
    raise SystemExit(f'unknown token kind {kind}')

# Unbalanced bold: '**' + entity token not followed by '**'. Close it after the name.
BOLD = re.compile(r'\*\*(' + S + r'entity' + M + r'[^' + E + r']*' + E + r')(?!\*\*)')
def bold(m):
    log.append(m.group(1)[:80])
    return '**' + m.group(1) + '**'
t = BOLD.sub(bold, t)
out = TOK.sub(repl, t)
assert not any(c in out for c in (S, E, M)), 'markers remain'
open(dst, 'w', encoding='utf-8').write(out)
print('bold closed:', len(log))
