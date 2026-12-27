"""Independent outward Arb recomputation of interaction sum from archived c3 boxes;
not a regeneration of raw chain data."""
import json,sys,math
from collections import Counter
from flint import arb,acb,ctx
if not __debug__:raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
ctx.prec=128
rows=[json.loads(l) for l in open(sys.argv[1])]
assert len(rows)==1560 and {r['k'] for r in rows}==set(range(1560))
assert Counter(r['kind'] for r in rows)=={'pair':1350,'short':200,'single':5,'single_eps':5}
assert len({(r['name'],r['h'],r['s'],r['G']) for r in rows if r['kind']=='pair'})==1350
def interval(a,b):return arb(math.nextafter(float(a),-math.inf)).union(arb(math.nextafter(float(b),math.inf)))
def box(w):return acb(interval(*w['re']),interval(*w['im']))
def weight(r):return (box(r['A'])*box(r['B']))**3
S={(r['name'],0 if r['kind']=='single' else 1):weight(r) for r in rows if r['kind'] in ('single','single_eps')}
t=arb(0);n=0
for r in rows:
    if r['kind']=='pair':
        i,j=r['name'].split('+');t+=abs(weight(r)-S[(i,0)]*S[(j,r['h'])]);n+=1
print('rows',len(rows),'pairs',n,'Arb interval',t,'upper',t.upper())
assert len(S)==10 and n==1350
assert t.upper()<arb('5.14476e-7')
