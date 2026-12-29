#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact run-geometry, cyclic counting and multi-mark transfer tests.
These checks do not substitute a finite model for the true dynamical map."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
import random,json

def geometry():
    rng=random.Random(310629);checks=0
    for lam in [3,5,6,9]:
        a=Q(1,7);c=Q(1,11)
        for r in range(1,12):
            for i in range(200):
                u=Q(rng.randint(-25,25),25)*a*Q(1,lam**(r-1))
                s=Q(rng.randint(-25,25),25)*c
                inside=lambda j: abs(u*Q(lam)**j)<a and abs(s*Q(lam)**(-j))<c
                actual=all(inside(j)for j in range(r)) and not inside(-1)
                rect=abs(u)<a*Q(lam)**(1-r) and c/lam<=abs(s)<c
                assert actual==rect
                checks+=1
    return checks

def cyclic_counts():
    starts=0;close=0
    for d in range(3,12):
        for word in product((0,1),repeat=d):
            if all(word):continue # fixed point whole-period run excluded
            for r in range(1,d):
                ss=[j for j in range(d)if all(word[(j+s)%d]for s in range(r))and not word[(j-1)%d]]
                exists=any(all(word[(j+s)%d]for s in range(r))for j in range(d))
                assert bool(ss)==exists
                for i,j in permutations(ss,2):assert (j-i)%d>r
                starts+=1
    for d in range(5,14):
        for h in range(2,5):
            for L in range(1,4):
                c=0
                for inds in combinations(range(d),h):
                    gaps=[(inds[(i+1)%h]-inds[i])%d for i in range(h)]
                    if min(gaps)<L:c+=1
                assert c<=h*d**(h-1)*L
                close+=1
    return starts,close

def periodic_multimarks():
    rng=random.Random(41);checks=0
    for A,d in [(2,4),(2,5),(2,6),(3,4)]:
        states=range(A);raw=[[rng.randint(1,9)for _ in states]for _ in states]
        P=[[Q(raw[a][b],sum(raw[x][b]for x in states))for b in states]for a in states]
        for q,j in [(1,1),(2,2),(2,3)]:
            G={u:Q(rng.randint(-3,4),7)for u in product(states,repeat=q)}
            def perval(u,t):return G[tuple(u[(t+s)%d]for s in range(q))]
            def mass(u):
                z=Q(1)
                for t in range(d):z*=P[u[t]][u[(t+1)%d]]
                return z
            words=list(product(states,repeat=d));weights={u:mass(u)for u in words}
            def pred(z,g):
                for u in product(states,repeat=g):
                    y=u+z;v=Q(1)
                    for i in range(g):v*=P[y[i]][y[i+1]]
                    yield y,v
            for h in range(1,min(4,d)+1):
                for marks in combinations(range(1,d),h-1):
                    times=(0,)+marks; gaps=tuple(times[i+1]-times[i]for i in range(h-1))+(d-times[-1],)
                    ref=Q(0)
                    for u in words:
                        v=weights[u]
                        for t in times:v*=perval(u,t)
                        ref+=v
                    out=Q(0)
                    for w in product(states,repeat=j):
                        z=tuple(w[i%j]for i in range(d+j+q))
                        def rec(i,z):
                            ans=Q(0)
                            for zz,p in pred(z,gaps[i]):
                                g=G[zz[:q]]
                                if i==0:ans+=p*g*(zz[:j]==w)
                                else:ans+=p*g*rec(i-1,zz)
                            return ans
                        out+=rec(h-1,z)
                    assert out==ref
                    checks+=1
    return checks

def bonferroni():
    rng=random.Random(31);checks=0
    for d in range(1,30):
        raw=[rng.randint(1,20)for _ in range(d+1)];tot=sum(raw);P=[Q(x,tot)for x in raw]
        for K in range(d+1):
            trunc=sum(Q((-1)**h)*sum(P[w]*comb(w,h)for w in range(h,d+1))for h in range(K+1))
            if K%2:assert trunc<=P[0]
            else:assert trunc>=P[0]
            if K==d:assert trunc==P[0]
            checks+=1
    return checks

a=geometry();b,c=cyclic_counts();d=periodic_multimarks();e=bonferroni()
print(json.dumps({'exact_box_run_start_checks':a,'cyclic_run_marker_checks':b,'close_tuple_count_checks':c,'periodic_multimark_transfer_identities':d,'bonferroni_bound_checks':e},sort_keys=True))
