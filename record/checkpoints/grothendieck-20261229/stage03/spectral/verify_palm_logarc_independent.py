#!/usr/bin/env python3
"""Independent exact finite tests for ba7cfeb..., not a test of asymptotic FUP."""
from fractions import Fraction as F
import itertools, json, math, sys
if not __debug__ or sys.flags.optimize: raise SystemExit("FAIL: optimized")
def ck(t):
    if not t: raise ArithmeticError("failed")
npairs=0; nneg=0
for lens in [(1,2,3),(2,3,6),(1,3,4),(2,4,8),(3,6,9)]:
    m=math.lcm(*lens); ids=[(k,i) for k,n in enumerate(lens) for i in range(n)]
    def step(v,s): return v[0],(v[1]+s)%lens[v[0]]
    def close(x,y): return (x[1]-y[1]+x[0]-y[0])%3!=1
    def T(x,y): return (2*x[1]+y[1]+x[0])%3!=0 and x[0]!=y[0]
    def amp(x): return F(((-1)**x[0])*(x[0]+1),7)
    lhs=F(0); rhs=F(0); wrong=F(0)
    for x,y in itertools.product(ids,repeat=2):
        hit=sum(close(step(x,s),step(y,t)) for s,t in itertools.product(range(m),repeat=2))
        if not hit: continue
        lhs+=T(x,y)*amp(x)*amp(y)
        if close(x,y):
            subtotal=sum(T(step(x,-s),step(y,-t)) for s,t in itertools.product(range(m),repeat=2))
            rhs+=amp(x)*amp(y)*F(subtotal,hit)
            wrong+=amp(x)*amp(y)*F(m*m*T(x,y),hit)
        npairs+=1
    ck(lhs==rhs); nneg+=lhs!=wrong
ck(nneg>=3)
tclips=0
for b in range(1,11):
    for i in range(b+1):
        for o in range(b-i+1):
            mid=b-i-o; bits=[F(998,999)]*i+[F(1,999)]*o+[F(1,2)]*mid
            pol=[F(1)]
            for a in bits: pol=[(pol[j] if j<len(pol) else 0)*(1-a)+(pol[j-1] if j else 0)*a for j in range(len(pol)+1)]
            ck(sum(pol)==1)
            for threshold in range(b+1):
                hi=sum(pol[threshold+1:])
                if b-o<=threshold:ck(hi<=F(b,999))
                if i>threshold:ck(1-hi<=F(b,999))
                tclips+=1
narcs=0
for L in range(1,9):
    for m in range(10*L,10*L+19):
        k,rest=divmod(m-1,L); sizes=[L]*(k-1)+[L+rest]
        bars=[]; a0=1
        for b in sizes: bars.append(frozenset(range(a0,a0+b)));a0+=b
        for x,u in itertools.product(range(m),range(10*L,m+1)):
            arc=frozenset((x+t)%m for t in range(u))
            covered=sum(len(b) for b in bars if b<=arc)
            ck(2*covered>=u); narcs+=1
print(json.dumps(dict(status='PASS',scope='independent Palm reroot and positive clip/tiling algebra, not transfer/FUP',date_pair_roots=npairs,detected_unaveraged_radical=nneg,clip_bounds=tclips,tiling_arc_support=narcs),sort_keys=True))
