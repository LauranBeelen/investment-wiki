"""Print chosen articles (heading line to next heading) from a capture body. Usage: fedlex_extract.py body.md "Art. 31 " "Art. 205i" ..."""
import re,sys
lines=open(sys.argv[1],encoding='utf-8').read().split('\n')
want=sys.argv[2:]
out=[];keep=False
for l in lines:
    if l.startswith('#'):
        keep = l.startswith('###### ') and any(re.sub(r'\{\d+\}','',l[7:]).strip()==w or re.sub(r'\{\d+\}','',l[7:]).strip().startswith(w+' ') for w in want)
    if keep: out.append(l)
print('\n'.join(out))
