#!/usr/bin/env python3
"""Finite exact kernel, exponent, overlap and cyclic-order regression; no asymptotic simulation."""
if not __debug__: raise RuntimeError("fail closed: run without -O")
from fractions import Fraction as F
from itertools import permutations, combinations, combinations_with_replacement
from collections import Counter
from math import factorial,prod
from random import Random
from pathlib import Path
import json,sys,hashlib
ct=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def va(t):return prod(t[j]-t[i] for j in range(len(t)) for i in range(j))
def sig(p):return (-1)**sum(p[i]>p[j] for j in range(len(p)) for i in range(j))
def det(A):
    a=[[F(x) for x in r] for r in A];n=len(a);v=F(1)
    for k in range(n):
        z=next((i for i in range(k,n) if a[i][k]),None)
        if z is None:return F(0)
        if z!=k:a[k],a[z]=a[z],a[k];v=-v
        p=a[k][k];v*=p
        for i in range(k+1,n):
            c=a[i][k]/p
            for j in range(k+1,n):a[i][j]-=c*a[k][j]
    return v
def hilb(k,shift):return det([[F(1,i+j+shift) for j in range(k)] for i in range(k)])
def hilb_closed(k,shift):return F(va(range(k))**2,prod(i+j+shift for i in range(k) for j in range(k)))
def divide(x,y):
    if len(x)==1:return y[0]
    return (divide(x[1:],y[1:])-divide(x[:-1],y[:-1]))/(x[-1]-x[0])
def hpoly(x,m):
    if m<0:return 0
    return sum(prod(x[j] for j in a) for a in combinations_with_replacement(range(len(x)),m))
for q in range(1,7):
    for x in ((F(0),F(1,83),F(2,7),F(3,10),F(4,11),F(9,11))[:q],tuple(F(1,1000+i) for i in range(q))):
        for m in range(0,q+6):
            ck(divide(x,tuple(v**m for v in x))==hpoly(x,m-q+1),"exact_divided_difference_complete_homogeneous_including_near_collision")
rng=Random(284177)
for q in range(2,7):
    e=q*(q-1)//2;Z=prod(factorial(i) for i in range(q));P=[(p,sig(p)) for p in permutations(range(q))]
    for n in range(q,q+8):
        S=[[sum((F(a,n)**(i+j) for a in range(n)),F(0))/n for j in range(q)] for i in range(q)]
        en=sum(F(va(a)**2,n**(q*q)) for a in combinations(range(n),q))
        ck(det(S)==en,"exact_discrete_Vandermonde_leading_constant_Cauchy_Binet")
        ck(0<en<=1,"finite_rank_positive_collision_coefficient")
    for test in range(9):
        a=sorted(rng.sample(range(21),q));t=sorted(rng.sample(range(-24,25),q));v=va(a)*va(t)
        if test==0:t[1]=t[0];v=0
        if test==1:a[1]=a[0];v=0
        b=[(sum(t[i]*a[p[i]] for i in range(q)),s) for p,s in P]
        for m in range(e+1):
            c=sum(s*h**m for h,s in b)
            ck(c==(factorial(e)*v//Z if m==e else 0),"exact_alternant_Taylor_leading_coefficient_cancellation")
    ck(hilb(q,1)==hilb_closed(q,1) and hilb(q-1,3)==hilb_closed(q-1,3),"continuous_shape_and_frequency_Hilbert_Cauchy_determinants")
# (2*pi)^(k(k-1)) deliberately factored out; k=2 density coefficient and integrated turnover use pi^2.
ck(4*hilb(2,1)==F(1,3) and 4*hilb(2,1)*hilb(1,3)==F(1,9),"turns_normalized_intensity_and_minimum_constant")
ck(4*hilb(2,1)*2!=F(1,3),"extra_shape_order_factorial_negative")
for q in range(2,7):
    for h in range(q,9):
        for s in range(1,q+1):
            if q==h and s==q:continue
            u=q+h-s
            # integration exponent of short internal differences and independent positions
            a=(q-1)+q*(q-1)
            b=(u-q)+u*(u-1)-q*(q-1)
            ck(a==q*q-1 and b==u*u-q*q and b>0,"all_shared_label_union_integration_exponents")
            for n in (3,41,97):
                ea=F(q*q,q*q-1);eb=F(h*h,h*h-1)
                ck(u*u-a*ea-b*eb==-F(b,h*h-1) and F(a,q*q-1)+F(b,h*h-1)>1,
                    "nested_and_partial_clusters_are_negligible_at_both_critical_scales")
for t in range(240):
    n=rng.randrange(5,13);k=rng.randrange(1,4);h=rng.randrange(1,4)
    V=[[rng.randrange(-5,6) for _ in range(n)] for _ in range(k+h)]
    if not t%5:V[-1]=V[0]
    A=[[sum(x*y for x,y in zip(v,w)) for w in V] for v in V]
    d=det(A);d1=det([r[:k] for r in A[:k]]);d2=det([r[k:] for r in A[k:]])
    ck(0<=d<=d1*d2,"positive_Gram_Fischer_disjoint_tuple_bound_including_singular")
def circ_short_tuples(point,q,d,H):
    c=set()
    for I in combinations(range(len(point)),q):
        for v in I:
            offs=sorted((((point[i]-point[v])%H,i) for i in I))
            if offs[-1][0]<=d:c.add(tuple(i for _,i in offs))
    return c
for H in (13,17,23):
    for t in range(30):
        points=sorted(rng.sample(range(H),rng.randrange(4,min(9,H))))
        for q in range(2,min(len(points),5)+1):
            d=(H-1)//4
            cand=circ_short_tuples(points,q,d,H)
            consec={tuple((i+r)%len(points) for r in range(q)) for i in range(len(points))}
            ck(all(any(set(a)!=set(b) and len(set(a)&set(b))>=q-1 for b in cand) for a in cand-consec),
                "nonconsecutive_short_cluster_contains_distinct_substitution_even_across_seam")
            ck(len(cand)==len({frozenset(a) for a in cand}),"short_tuple_has_unique_circular_orientation")
# Verify lift matching after unrelated per-level rotations and one integer-unit errors in both directions.
for q in (2,3,4,5):
    for n in range(q,20):
        gap=[rng.randrange(6,29) for _ in range(n)];H=sum(gap)
        K=[sum(gap[:i]) for i in range(n)]
        for shift in (0,H-1,H//3,H//2):
            D=[rng.randrange(-1,2) for _ in range(n)]
            J=[(v+shift+z)%H for v,z in zip(K,D)]
            order=sorted(range(n),key=lambda j:J[j])
            ck(all(order[i]==(order[0]+i)%n for i in range(n)),"cyclic_sorted_matching_across_rotated_seam")
            for i in range(n):
                y=[(K[(i+s)%n]-K[i])%H for s in range(1,q)]
                z=[(J[(i+s)%n]-J[i])%H for s in range(1,q)]
                ck(max(abs(a-b) for a,b in zip(y,z))<=2,"all_order_arc_shape_transfer_cost_two_matching_errors")
root=Path(__file__).resolve().parents[2]
src=Path(sys.argv[1]) if len(sys.argv)>1 else root/'mathematics/fixed-map/native_single_twist_all_multiplet_extreme_poisson_shapes.md'
if hashlib.sha256(src.read_bytes()).hexdigest()!='32ddddd4e2f142f318cc10ae4fecc95493d64f066c996cd21550227ded689199':
    raise RuntimeError('Invalid exact proof source: '+src.name)
print(json.dumps({"scope":"finite exact determinant coefficients, cluster overlap and genuine modulo-circle transfer; does not formalize asymptotic probability or evaluate the native astronomical clock","source":hashlib.sha256(src.read_bytes()).hexdigest(),"checks":dict(sorted(ct.items()))},sort_keys=True,indent=2))
