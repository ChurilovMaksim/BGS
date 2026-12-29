#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Assertions disabled')
from itertools import permutations,combinations,product
from fractions import Fraction as Q
import math,collections,json
ct=collections.Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    ct[s]+=1
def sgn(p):return (-1)**sum(p[j]<p[i] for i in range(len(p)) for j in range(i+1,len(p)))
def add(P,Q0):
    z=P.copy()
    for k,v in Q0.items():z[k]=z.get(k,0)+v
    return {k:v for k,v in z.items() if v}
def multiply(P,Q0):
    z={}
    for i,a in P.items():
        for j,b in Q0.items():z[i+j]=z.get(i+j,0)+a*b
    return {k:v for k,v in z.items() if v}
def det(X):
    a=[[Q(z) for z in row] for row in X]; n=len(a); d=Q(1)
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None:return Q(0)
        if k!=i:a[k],a[i]=a[i],a[k];d=-d
        t=a[i][i];d*=t
        for k in range(i+1,n):
            u=a[k][i]/t
            for j in range(i+1,n):a[k][j]-=u*a[i][j]
    return d
# Compare complete raw leading coefficient to the product of ordered time-block minors.
for profile in [(1,2),(2,2),(1,3),(2,1,1),(3,2),(1,1,3)]:
    q=sum(profile);K=len(profile);rows=[(i,u) for i,r in enumerate(profile) for u in range(r)]
    for clocks in combinations((-3,-2,-1,0,1,2,4),q):
        for a in (tuple(range(K,0,-1)),tuple([17,5,-11][:K])):
            # Source determinant is finite Laurent polynomial in exp(s).
            poly={}
            for perm in permutations(range(q)):
                b=sgn(perm)
                for k,((i,u),j) in enumerate(zip(rows,perm)):
                    m=clocks[j];b*=m**u*((-1)**((i+1)*(m%3)))*(i+j+2)
                if b:
                    E=sum(a[i]*clocks[j] for (i,u),j in zip(rows,perm))
                    poly[E]=poly.get(E,0)+b
            poly={k:v for k,v in poly.items() if v}
            groups=[];e=q;desc=[]
            for r in profile:
                groups.append(list(range(e-r,e)));e-=r;desc+=groups[-1]
            val=sgn(desc);E=0
            for i,grp in enumerate(groups):
                val*=det([[clocks[j]**u*(-1)**((i+1)*(clocks[j]%3))*(i+j+2) for j in grp] for u in range(profile[i])])
                E+=a[i]*sum(clocks[j] for j in grp)
            ck(bool(val) and max(poly)==E and poly[E]==val,"signed_tied_laplace_leader")
# An ordinary all-date full-spark countermodel with both nodes unitary,
# but its (2,2) confluent minor vanishes. Use exact polynomial arithmetic.
m=(0,1,2,5);P={}
for p in permutations(range(4)):
    coeff=sgn(p)*m[p[1]]*m[p[3]]
    if coeff:P=add(P,{m[p[2]]+m[p[3]]:coeff})
q={0:1}
for j in range(4):q=multiply(q,{1:1,0:-1})
ck(P==multiply(q,{3:3,2:4,1:3}),"ordinary_not_confluent_unitary")
# z+1/z=-4/3 not an algebraic integer; |z|²=(4+5)/9=1.
ck(Q(4,9)+Q(5,9)==1 and Q(-4,3).denominator>1,"two_unit_nodes_not_torsion")
# Actual Laurent signed dates checked via exact falling/Euler change of basis and masks.
for yy in (Q(2,3),Q(-3,4),Q(5,2)):
    for power in (-3,-1,1,2,4):
        for m0 in range(-7,8):
            for degree in range(5):
                stir=[1]
                for h in range(degree):
                    tab=[0]*(h+2)
                    for k,u in enumerate(stir):tab[k]+=k*u;tab[k+1]+=u
                    stir=tab
                z=yy**power
                lhs=m0**degree*z**m0
                rhs=sum(t*math.prod(m0-l for l in range(k))*z**(m0-k)*z**k for k,t in enumerate(stir))
                ck(lhs==rhs,"exact_euler_laurent_jet")
# Finite model dimensions meet at componentwise max, recovering correct sample budget.
for a in product(range(4),repeat=3):
    for b in product(range(4),repeat=3):
        av={(i,k) for i,s in enumerate(a) for k in range(s)}
        bv={(i,k) for i,s in enumerate(b) for k in range(s)}
        ck(len(av|bv)==sum(max(x,y) for x,y in zip(a,b)),"profile_union_capacity")
print(json.dumps({"checks":dict(sorted(ct.items())),"status":"PASS"},sort_keys=True))
