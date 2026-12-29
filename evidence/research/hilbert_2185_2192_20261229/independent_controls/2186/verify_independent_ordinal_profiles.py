#!/usr/bin/env python3
"""Independent exact tests for a common owner and signed multinomial/collision identities."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO.")
from itertools import product
from math import factorial,prod
from fractions import Fraction as Q
from collections import Counter,defaultdict
import json
stats=Counter()
for N in range(3,154,2):
    owner={}
    recurrent=set()
    for m in range(N+1,2*N):
        for d in range(1,m+1):
            if m%d:continue
            if m==d or m==2*d:
                assert d not in owner
                owner[d]=m
                stats['unique_owner_pairs']+=1
            else:
                assert 3*d<=m
                recurrent.add(d)
                stats['nonowner_inequalities']+=1
    stats['owners_also_appearing_elsewhere']+=len(recurrent&set(owner))
assert stats['owners_also_appearing_elsewhere']>100
def cnj(z):return (z[0],-z[1])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def add(z,w):return (z[0]+w[0],z[1]+w[1])
def power(z,r):
    a=(1,0)
    for _ in range(r):a=mul(a,z)
    return a
def norm2(z):return z[0]**2+z[1]**2
def multi(t):return factorial(sum(t))//prod(map(factorial,t))
# Enumerate true root rotations, not a resampled color law. In particular
# d_i differ and repeated labels at r>=2 test the k! overcount pitfall.
for beta,ds,colors in [([(1,2),(-2,1),(3,-1),(0,-2)], [2,1,1,1],(0,0,1,1)),
        ([(1,0),(-1,0),(0,1),(0,-1)], [1,1,2,1],(0,1,0,1)),
        ([(1,-1),(-1,1),(1,1)], [2,1,2],(0,1,2))]:
    n=len(beta);K=max(colors)+1
    z=[(d*a,d*b) for d,(a,b) in zip(ds,beta)]
    s=[(0,0)]*K
    for v,c in zip(z,colors):s[c]=add(s[c],v)
    a=[sum(norm2(v) for v,c in zip(z,colors) if c==j) for j in range(K)]
    for r in range(1,5):
        val={}; absm={}; cnt=Counter()
        roots=[i for i,d in enumerate(ds) for _ in range(d)]
        for t in product(roots,repeat=r):
            gc=tuple(t.count(i) for i in range(n))
            vc=tuple(sum(gc[i] for i,c in enumerate(colors) if c==j) for j in range(K))
            q=(1,0)
            for i in t:q=mul(q,beta[i])
            val[(vc,gc)]=add(val.get((vc,gc),(0,0)),q)
            cnt[(vc,gc)]+=1
        profiles={x[0] for x in val}
        # Raw pair-sector sums from ordered root-tuple blocks.
        for prof in profiles:
            grouped={gc:x for (vc,gc),x in val.items() if vc==prof}
            T=(0,0);H=0
            for gc,left in grouped.items():
                H+=norm2(left)
                for gc2,right in grouped.items():T=add(T,mul(left,cnj(right)))
            alpha=multi(prof)**2
            assert T==(alpha*prod(norm2(y)**k for y,k in zip(s,prof)),0)
            Mj=[]
            for j,k in enumerate(prof):
                w=[norm2(v) for v,c in zip(z,colors) if c==j]
                hmass=sum(multi(ct)**2*prod(x**u for x,u in zip(w,ct)) for ct in product(range(k+1),repeat=len(w)) if sum(ct)==k)
                # Independent occupancy expression including inverse multiplicity factorials.
                expectation=sum(Q(prod(w[t] for t in indices),prod(factorial(indices.count(i)) for i in range(len(w)))) for indices in product(range(len(w)),repeat=k))
                assert hmass==factorial(k)*expectation
                assert hmass<=factorial(k)*a[j]**k
                assert hmass>=factorial(k)*a[j]**k*(1-Q(k*(k-1)*max(w),2*a[j]))
                Mj.append(hmass);stats['occupancy_collision_factors']+=1
            assert H==alpha*prod(Mj)
            stats['exact_genuine_root_profile_tests']+=1
# Prefix-and-arc discrepancy, ties, high contrast, repeated zero bins, and
# the clipped square-law estimate using exact non-dyadic, unequal loads.
for K in (2,3,7):
  for q in (Q(2,3),Q(8,9),Q(31,32)):
    ceilings=[q**j for j in range(8)]
    bins=[[((h*h+7*i)%19, t*(1-(1-q)*Q((7*h+3)%13,15))) for h in range(1,3*K+7)] for i,t in enumerate(ceilings)]
    colors=[]
    for t,bb in zip(ceilings,bins):
        load=[Q(0)]*K;out=[]
        for arg,w in sorted(bb):
            j=min(range(K),key=lambda j:(load[j],j));load[j]+=w;out.append((arg,w,j))
            assert max(load)-min(load)<=t
            stats['greedy_prefix_steps']+=1
        colors+=out
        L=sum(load);Qall=sum(w*w for _,w,_ in out)
        for j in range(K):
            Qj=sum(w*w for _,w,c in out if c==j)
            assert abs(Qj-Qall/K)<=(1/q-1)*Qall/K+t*t
            stats['exact_square_bin_bounds']+=1
    for start in range(19):
      for end in range(19):
        sel=[(w,j) for arg,w,j in colors if (arg-start)%19<=(end-start)%19]
        tot=sum((w for w,j in sel),Q(0))
        for j in range(K):
            # A wrapping arc is a complement of a nonwrapping interval; d_H plus two prefixes.
            assert abs(sum((w for w,c in sel if c==j),Q(0))-tot/K)<=3*sum(ceilings)
            stats['cyclic_arc_bounds']+=1
print(json.dumps({"status":"PASS",**stats},sort_keys=True))
