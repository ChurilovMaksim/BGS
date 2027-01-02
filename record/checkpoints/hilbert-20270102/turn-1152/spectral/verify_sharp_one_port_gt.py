"""Exact component-swap injection on whole patterns, branching, entropy and sharp family."""
import itertools as it
import json
import math
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache

@lru_cache(None)
def dimension(la):
    m=len(la)
    return math.prod(la[i]-la[j]+j-i for i in range(m) for j in range(i+1,m))//math.prod(j-i for i in range(m) for j in range(i+1,m))

def children(la): return it.product(*(range(b,a+1) for a,b in zip(la,la[1:])))

def patterns(la):
    if len(la)==1: yield la; return
    for v in children(la):
        for more in patterns(v): yield la+more

def edges(n):
    rows=[]; o=0; e=[]
    for k in range(n,0,-1): rows.append(tuple(range(o,o+k)));o+=k
    for a,b in zip(rows,rows[1:]):
        for j,t in enumerate(b):e.extend([(t,a[j]),(a[j+1],t)])
    return e

def exchange(d,e,E):
    lo=tuple(map(min,d,e));hi=tuple(map(max,d,e)); adj=[[] for _ in d]
    for i,j in E:
        if hi[i]>lo[j]:
            adj[i].append(j);adj[j].append(i)
            assert (d[i]>e[i])==(d[j]>e[j]) and lo[i]<hi[i] and lo[j]<hi[j]
    comp={len(d)-1}; active=list(comp)
    while active:
        i=active.pop()
        for j in adj[i]:
            if j not in comp:comp.add(j);active.append(j)
    return tuple(e[i] if i in comp else d[i] for i in range(len(d))),tuple(d[i] if i in comp else e[i] for i in range(len(d))),comp

dc=inj=tied=0
for n in range(2,5):
    E=edges(n)
    for la in it.combinations_with_replacement(range(5),n):
        la=tuple(reversed(la)); buckets=defaultdict(list)
        for t in patterns(la): buckets[t[-1]].append(t)
        assert sum(map(len,buckets.values()))==dimension(la)
        for j in range(min(la)+1,max(la)):
            a,b,c=buckets[j-1],buckets[j],buckets[j+1]; dc+=1; seen=set()
            for x,y in it.product(a,c):
                d=tuple(s+1 for s in x);e=y
                s,t,comp=exchange(d,e,E);assert all(i>=n for i in comp)
                s0=tuple(a-1 for a in s)
                assert s0[:n]==t[:n]==la and s0[-1]==t[-1]==j
                assert all(s0[i]<=s0[k] and t[i]<=t[k] for i,k in E)
                assert (s0,t) not in seen;seen.add((s0,t));inj+=1
                rx,ry,rc=exchange(s,t,E);assert rx==d and ry==e and rc==comp
                if any(d0==e0 for d0,e0 in zip(d,e)): tied+=1
            assert len(seen)==len(a)*len(c)<=len(b)**2

def parts(k,m):
 if k==0: yield ()
 for a in range(1,min(k,m)+1):
  for t in parts(k-a,a): yield (a,)+t

lc=entropy=not_mode=0
for n in range(2,8):
 for k in range(9):
  for a in parts(k,k):
   for b in parts(k,k):
    if len(a)+len(b)>n:continue
    la=a+(0,)*(n-len(a)-len(b))+tuple(-x for x in reversed(b)); h=defaultdict(int)
    for m in children(la):h[-sum(m)]+=dimension(m)
    d=dimension(la); assert sum(h.values())==d and all(h[i]>0 for i in range(la[-1],1+la[0]))
    for i in range(la[-1]+1,la[0]):assert h[i]**2>=h[i-1]*h[i+1];lc+=1
    v=F(sum(j*j*x for j,x in h.items()),d)
    aa=F(sum(abs(j)*x for j,x in h.items()),d); assert aa<=F(2*k,n)
    q=F(h[0],d); H=-sum((x/d)*math.log(x/d) for x in h.values() if x)
    assert float(q)+1e-14>=math.exp(-H)
    assert float(q)+1e-14>=1/math.sqrt(2*math.pi*math.e*(float(v)+1/12))
    assert float(q)>=1/(3*math.e*(1+2*k/n));entropy+=1
    if max(h.values())>h[0]:not_mode+=1
sharp=0
for n in range(2,37):
 for k in [0,1,2,3,7,10,16,30]:
    la=(k,)+(0,)*(n-2)+(-k,);d=dimension(la)
    if n==2: num=1
    else:num=sum(dimension((a,)+(0,)*(n-3)+(-a,)) for a in range(k+1))
    assert F(num,d)==F(n-1,n-1+2*k);sharp+=1
assert 2*F(22,7)*F(68,25)*(F(77,8)+F(1,12))<169
print(json.dumps(dict(exhaustive_signature_intervals=dc,
 all_whole_pattern_pairs_checked_injectively=inj,pattern_pairs_with_ties=tied,
 exact_adjacent_marginal_triplets=lc,center_entropy_and_band_costs=entropy,
 counterexamples_to_zero_is_mode=not_mode,sharp_family_exact=sharp,
 strict_rational_variance_calibration=str(2*F(22,7)*F(68,25)*(F(77,8)+F(1,12)))),indent=2))
