#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import combinations
from math import comb
import json

def casimir_checks():
    n=0
    for N in [3,5,7,10,20,30]:
        for p in range(1,2*N+1):
            for L in range(N-1):
                for r in range(p):
                    s=L-r
                    if not 0<=s<p:continue
                    nu=[p-r]+[1]*r+[0]*(N-r-s-2)+[-1]*s+[-(p-s)]
                    assert len(nu)==N and sum(nu)==0
                    c=sum(v*(v+N+1-2*(i+1))for i,v in enumerate(nu))
                    assert c==2*p*(p+N-1-L)
                    n+=1
    return n

# Bivariate rational polynomials keyed by (t-power,l-power).
def padd(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,Q(0))+v
    return {k:v for k,v in c.items()if v}
def pscale(a,r):return{k:v*r for k,v in a.items()if v*r}
def pmul(a,b):
    c={}
    for (i,j),v in a.items():
        for (u,w),z in b.items():c[i+u,j+w]=c.get((i+u,j+w),Q(0))+v*z
    return {k:v for k,v in c.items()if v}
T={(1,0):Q(1)};ZL={(0,1):Q(1)}; ONE={(0,0):Q(1)}
def tent(poly,mid):
    if Q(5,4)<mid<Q(3,2):g=padd(pscale(poly,4),pscale(ONE,-5))
    elif Q(3,2)<mid<Q(7,4):g=padd(pscale(ONE,7),pscale(poly,-4))
    else:return {}
    return pscale(pmul(g,g),16)
def lineval(line,t):return line[0]*t+line[1]
def integ(poly,L,R,lo,hi):
    n=Q(0)
    for (i,j),v in poly.items():
        k=j+1
        for m in range(k+1):
            c=comb(k,m)*(R[0]**m*R[1]**(k-m)-L[0]**m*L[1]**(k-m))
            n+=v*c*Q(1,k)*Q(hi**(i+m+1)-lo**(i+m+1),i+m+1)
    return n

def integrals():
    lines=[(0,Q(0)),(0,Q(1)),(1,Q(0)),(2,Q(0)),(1,Q(-1,4)),(1,Q(-1,2)),(1,Q(-3,4))]
    breaks={Q(1,4),Q(7,4),Q(5,4),Q(3,2)}
    for L,R in combinations(lines,2):
        if L[0]==R[0]:continue
        t=Q(R[1]-L[1],L[0]-R[0])
        if Q(1,4)<t<Q(7,4):breaks.add(t)
    B=sorted(breaks);var=Q(0);hs=Q(0);dirichlet=Q(0);cells=0
    for lo,hi in zip(B,B[1:]):
        t=(lo+hi)/2
        lines0=sorted(set(z for z in lines if 0<=lineval(z,t)<=1),key=lambda z:lineval(z,t))
        for L,R in zip(lines0,lines0[1:]):
            l=(lineval(L,t)+lineval(R,t))/2
            b=ZL if l<t else padd(pscale(T,2),pscale(ZL,-1)) if l<2*t else {}
            if not b:continue
            hs+=integ(b,L,R,lo,hi)
            w=padd(tent(T,t),pscale(tent(padd(padd(T,ONE),pscale(ZL,-1)),t+1-l),-1))
            if w:
                vpoly=pmul(b,pmul(w,w))
                var+=integ(vpoly,L,R,lo,hi)
                cas=pscale(pmul(T,padd(padd(T,ONE),pscale(ZL,-1))),2)
                dirichlet+=integ(pmul(vpoly,cas),L,R,lo,hi);cells+=1
    assert hs==Q(119,192)
    assert var==Q(2008,105) and cells==12
    assert dirichlet==Q(15517,180)
    return cells,str(hs),str(var),str(dirichlet)

a=casimir_checks();b,hs,var,di=integrals()
print(json.dumps({'exact_mixed_hook_casimir_checks':a,'exact_polynomial_cells':b,'hs_limit':hs,'variance_limit':var,'dirichlet_limit':di},sort_keys=True))
