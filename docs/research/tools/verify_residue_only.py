# Usage: python3 -I verify_residue_only.py SOURCE.md CLEANED_WITH_FRONTMATTER.md
# Prints whether the cleaned body equals the token-stripped source (ignoring asterisks and placeholder comments).
import re,sys
o=open(sys.argv[1],encoding='utf-8').read(); c=open(sys.argv[2],encoding='utf-8').read()
c=c.split('\n---\n',1)[1]  # drop frontmatter
S,E,M='','',''
import json
def tok(m):
    k,b=m.group(1),m.group(2)
    return m.group(0)[:m.group(0).index(S)]+json.loads(b)[1] if k=='entity' else ''
on=re.sub(r' ?'+S+r'(\w+)'+M+r'([^'+E+r']*)'+E,tok,o)
cn=re.sub(r'<!-- image_group placeholder.*?-->','',c)
norm=lambda s: s.replace('*','')
print('identical after stripping tokens/comments/asterisks:', norm(on)==norm(cn))
print('words: original', len(o.split()), '| original minus tokens', len(on.split()), '| cleaned body minus comments', len(cn.split()), '| cleaned body', len(c.split()))
import difflib
a=norm(on).split(); b=norm(cn).split()
for op in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op[0]!='equal': print(op[0], a[op[1]:op[2]][:15], '->', b[op[3]:op[4]][:15])
