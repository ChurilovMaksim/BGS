"""Finite independent checks of rooted edge-class sizes and exact switch coefficients.
Not a calculation of the fixed-strength full coherent pin."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import collections
import itertools
from fractions import Fraction
import json

counts=collections.Counter()
def compose(p,q):
    return tuple(p[q[j]] for j in range(len(p)))

def single_cycle(p):
    j=0
    seen=set()
    while j not in seen:
        seen.add(j)
        j=p[j]
    return len(seen)==len(p)

def key(x,k,H,edge,offset=0):
    m=len(x)
    return tuple(tuple(sorted((x[(offset+u+j*H)%m],x[(offset+u+j*H+1)%m]) if edge else x[(offset+u+j*H)%m] for j in range(k))) for u in range(H))

for n,k,H in [(2,2,2),(2,2,3),(3,2,3),(2,3,2),(2,3,3),(3,3,2),(3,2,4),(4,2,3)]:
    m=k*H
    words=list(itertools.product(range(n),repeat=m))
    groups=collections.defaultdict(list)
    for x in words:
        groups[key(x,k,H,True)].append(x)
    for x in words:
        coll=[]
        good=True
        for u in range(H):
            v=collections.defaultdict(list)
            for i in range(k):v[x[u+i*H]].append(i)
            repeat=[r for r in v.values() if len(r)>1]
            if repeat:
                if len(repeat)!=1 or len(repeat[0])!=2:good=False
                else:coll.append((u,repeat[0]))
        if coll and coll[0][0]==0:good=False
        hits={u for u,_ in coll}
        if any((u+1)%H in hits for u in hits):good=False
        B=len(groups[key(x,k,H,True)])
        Hit=sum(len(set(x[u+i*H] for i in range(k)))<k for u in range(H))
        import math
        assert B<=k*math.factorial(k)**Hit
        counts["rooted_class_upper"]+=1
        if good:
            sig=tuple((a+1)%k for a in range(k))
            yes=0
            for bits in itertools.product((0,1),repeat=len(coll)):
                p=tuple(range(k))
                for bit,(_,pair) in zip(bits,coll):
                    if bit:
                        a,b=pair; tr=list(range(k));tr[a],tr[b]=tr[b],tr[a]
                        p=compose(tuple(tr),p)
                yes+=single_cycle(compose(sig,p))
            assert B==k*yes,(x,k,H,B,yes)
            counts["good_exact_circuit_class"]+=1
        # All H offsets give rotations of exact vertex and edge classes;
        # once-counted relation remains a subset of vertex union.
        es={y for d in range(H) for y in groups[key(x,k,H,True,d)]}
        assert all(any(key(x,k,H,False)==key(y,k,H,False,d) for d in range(H)) for y in es)
        counts["offset_edge_subset"]+=1

# Pure exact group walks from seam k-cycle. Dynamic enumeration all products.
for k in range(2,8):
    sigma=tuple((i+1)%k for i in range(k))
    trans=[]
    for a,b in itertools.combinations(range(k),2):
        t=list(range(k));t[a],t[b]=t[b],t[a];trans.append(tuple(t))
    B=len(trans)
    current={sigma:1}
    for r in range(9):
        got=Fraction(k*sum(w for p,w in current.items() if single_cycle(p)),B**r)
        expected=sum((Fraction(k-1-2*d,k-1)**r for d in range(k)),Fraction())
        assert got==expected,(k,r,got,expected)
        counts["exact_switch_coefficient"]+=1
        nxt=collections.Counter()
        for p,w in current.items():
            for t in trans:nxt[compose(t,p)]+=w
        assert sum(nxt.values())==B**(r+1)
        current=nxt
print(json.dumps({"checks":dict(counts),"scope":"exact finite combinatorial controls only"},sort_keys=True))
