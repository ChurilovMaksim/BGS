if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from collections import defaultdict,Counter
from functools import cache
from pathlib import Path
from hashlib import sha256
import json

repo=Path(__file__).resolve().parents[2]
path=repo/'evidence/executions/20261006/corpus-revision/final/checks/certificates-mpuvq_28/resonance_nondegeneracy_radius8.json'
cert=json.loads(path.read_bytes())
R=cert['radius']
assert R==8 and cert['matrix']==[[3,2],[4,3]]
modes=[(a,b) for a in range(R+1) for b in range(-R,R+1) if a>0 or b>0]
n=len(modes); assert n==144
def mat(v,sg=1):
    x,y=v; return (3*x+sg*2*y,sg*4*x+3*y)
def neg(v):return tuple(-x for x in v)
@cache
def canon(v):
    assert v!=(0,0)
    seq={0:v}
    for j in range(1,17):seq[j]=mat(seq[j-1]);seq[-j]=mat(seq[1-j],-1)
    candidates=[(2*x*x+y*y,(sx,sy),sg,j) for j,(x,y) in seq.items() for sg in [1,-1] for sx,sy in [(sg*x,sg*y)]]
    _,k,sg,j=min(candidates)
    assert abs(j)<16
    return k,sg
# independent full signed-frequency loops, not positive modes plus sign.
freq={v:(i,1) for i,v in enumerate(modes)} | {neg(v):(i,-1) for i,v in enumerate(modes)}
bins=defaultdict(Counter)
for u,a in freq.items():
    for v,b in freq.items():
        w=mat(v);det=u[0]*w[1]-u[1]*w[0]
        if not det:continue
        k,sg=canon((u[0]+w[0],u[1]+w[1]))
        if sg==1:bins[k][tuple(sorted((a,b)))]-=det
rows=[{'key':list(k),'terms':[[i,e,j,f,a] for ((i,e),(j,f)),a in sorted(vals.items()) if a]} for k,vals in sorted(bins.items()) if any(vals.values())]
hash_=sha256((json.dumps(rows,separators=(',',':'),sort_keys=True)+'\n').encode()).hexdigest()
assert hash_==cert['equation_sha256'];assert len(rows)==1475
print('INDEPENDENT ROWS',len(rows),hash_)

# Single store of bound facts. Key singleton = zero variable, pair = zero product.
# Each value (L,p,k) bounds absolute monomial by 2^L δ^(p−k b).
counts=Counter();requirements=[];depth_max=0
def p2(a):return Q(2**a) if a>=0 else Q(1,2**(-a))
def ceil_log2(x):
    assert x>=1
    # bit length gives exact bracket and adjust
    a=x.numerator.bit_length()-x.denominator.bit_length()
    while p2(a)<x:a+=1
    while p2(a-1)>=x:a-=1
    return a
def floor_log2(x):
    a=ceil_log2(Q(x))
    return a if p2(a)==x else a-1

def proof(steps,known,pivot=None,depth=0):
    global depth_max
    depth_max=max(depth_max,depth); assert depth<=1
    for ins in steps:
        op,*args=ins;counts[op]+=1
        assert pivot is None or (pivot,) not in known
        if op in ['P','S']:
            allterms=rows[args[0]]['terms'];remaining=[];deleted=[]
            for i,e,j,f,a in allterms:
                pair=tuple(sorted((i,j)))
                facts=[known[k] for k in ((i,),(j,),pair) if k in known]
                if not facts:remaining.append((i,e,j,f,a))
                else:
                    # select any valid fact, use same deterministic objective as published
                    L,p,k=max(facts,key=lambda x:(x[1],-x[2],-x[0]))
                    deleted.append((abs(a)*p2(L),p,k))
            assert remaining
            # δ from |Q| <= δ also counted.
            deleted.append((Q(1),Q(1),Q(0)))
            boundL=ceil_log2(sum(a for a,p,k in deleted));boundp=min(p for a,p,k in deleted);boundk=max(k for a,p,k in deleted)
            if op=='P':
                assert len(remaining)==1
                i,e,j,f,a=remaining[0];assert i!=j
                key=tuple(sorted((i,j)));assert key not in known
                known[key]=(boundL-floor_log2(abs(a)),boundp,boundk)
            else:
                assert (len(remaining)==1 and remaining[0][0]==remaining[0][2]) or (all(i==j and e==-f for i,e,j,f,a in remaining) and len(set(a>0 for i,e,j,f,a in remaining))==1)
                for i,e,j,f,a in remaining:
                    known[(i,)]=(-(-(boundL-floor_log2(abs(a)))//2),boundp/2,boundk/2)
        elif op=='D':
            i,j=args;assert i==pivot
            key=tuple(sorted((i,j)));assert key in known and (j,) not in known
            L,p,k=known[key];known[(j,)]=(L,p,k+1)
        elif op=='F':
            assert pivot is None
            u,child=args;assert (u,) not in known
            deeper=dict(known);proof(child,deeper,u,depth+1)
            assert (u,) in deeper
            L,p,k=deeper[(u,)];assert p>0 and k>=0
            b=p/(2*(k+1));assert p-k*b-b==p/2
            requirements.append(2*(L+1)/p)
            known[(u,)]=(0,b,Q(0))
        else:raise ValueError(op)
    if pivot is not None:assert (pivot,) in known

known={};proof(cert['proof'],known)
for i in range(n):
    L,p,k=known[(i,)];assert p>0 and k==0
    requirements.append(Q(L+1)/p)
b=max(requirements);B=-(-b.numerator//b.denominator)
assert counts==dict(P=3293,S=1077,D=1229,F=105)
assert B<=2**714
print('INDEPENDENT DEDUCTIONS',dict(counts),'depth',depth_max,'B bits',B.bit_length(),'B',B)
