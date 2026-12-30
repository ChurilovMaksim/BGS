#!/usr/bin/env python3
"""Finite exact Gaussian-rational row and balanced count checks; no physical asymptotic inference."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import json
import math
import random
import sympy as sp
from functools import lru_cache
from sympy.polys.domains import QQ_I as K
def req(b, tag):
    if not b:
        raise RuntimeError(str(tag))
def det(a):
    a=[row[:] for row in a]
    v=K.one
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return K.zero
        if k!=i:
            a[i],a[k]=a[k],a[i]
            v=-v
        p=a[i][i];v*=p
        for k in range(i+1,len(a)):
            t=a[k][i]/p
            for j in range(i+1,len(a)):
                a[k][j]-=t*a[i][j]
    return v
def signed(v):
    return (-1)**sum(v[i]>v[j] for i in range(len(v)) for j in range(i+1,len(v)))
def expdet(n, m, E):
    s=set(range(n)); missing=sorted(s-set(m)); exterior=sorted(set(m)-s)
    row=list(range(n)); common=sorted(s.intersection(m))
    for k,i in enumerate(missing):row[i]=exterior[k]
    v=K.zero
    for j in range(len(common)+1):
        for js in it.combinations(common,j):
            ii=sorted(missing+list(js))
            v+=det([[E.get(row[i]-k,K.zero) for k in ii] for i in ii])
    return signed(row)*v
def rawdet(n,m,E):
    return det([[K(int(i==j))+E.get(i-j,K.zero) for j in range(n)] for i in m])
def norm2(x):
    return Q(x.x.numerator,x.x.denominator)**2+Q(x.y.numerator,x.y.denominator)**2
def exact_phi(factors):
    t=sp.Symbol("t"); f=sp.Integer(1); poles={}
    for side,a,c in factors:
        a,c=K.to_sympy(a),K.to_sympy(c)
        pole=1/a if side==1 else a
        pole=sp.expand_complex(sp.simplify(pole))
        poles[pole]=poles.get(pole,0)+1
        f*=((1-c*t)/(1-a*t)) if side==1 else ((t-c)/(t-a))
    f=sp.cancel(f,extension=sp.I); terms=[]
    for pole,d in poles.items():
        g=sp.cancel((t-pole)**d*f,extension=sp.I)
        req(sp.simplify(g.as_numer_denom()[1].subs(t,pole))!=0,"complex pole removal")
        for j in range(1,d+1):
            c=sp.simplify(sp.diff(g,t,d-j).subs(t,pole)/sp.factorial(d-j))
            terms.append((K.from_sympy(c),K.from_sympy(pole),j))
    inf=sp.limit(f,t,sp.oo)
    recon=inf+sum(K.to_sympy(c)/(t-K.to_sympy(r))**j for c,r,j in terms)
    req(sp.cancel(f-recon,extension=sp.I)==0,"complex partial fraction reconstruction")
    @lru_cache(None)
    def hat(n):
        v=K.from_sympy(sp.expand_complex(sp.simplify(inf))) if n==0 else K.zero
        for c,r,j in terms:
            if norm2(r)>1 and n>=0:
                v+=c*(-r)**(-j)*math.comb(n+j-1,j-1)*r**(-n)
            if norm2(r)<1 and n<=-j:
                v+=c*math.comb(-n-1,j-1)*r**(-n-j)
        return v
    return hat
def run():
    rng=random.Random(246071)
    cases=singular=balanced=nonneutral=wrong_row=counts=0
    E0={1:K(0,1),-1:K(0,-1)}
    req(rawdet(2,[0,1],E0)==K.zero,"sea singular")
    req(rawdet(2,[-1,2],E0)==K.one,"nonzero neutral minor over singular sea")
    req(expdet(2,[-1,2],E0)==K.one,"replacement on singular sea")
    singular+=1
    for n in range(1,8):
        for trial in range(5):
            support=range(-n-3,n+4)
            E={r:K(Q(rng.randrange(-3,4),2*n+3), Q(rng.randrange(-3,4),2*n+3)) for r in support}
            R=range(-3,n+3)
            probe=list(it.combinations(R,n));rng.shuffle(probe)
            selected=probe[:min(100,len(probe))]
            for m in selected:
                v=rawdet(n,m,E)
                req(v==expdet(n,m,E),("row expansion",n,m,trial))
                cases+=1
                if sum(m)==n*(n-1)//2:balanced+=1
                else:nonneutral+=1
                if v and m!=tuple(range(n)):
                    hole=sorted(set(range(n))-set(m));ext=sorted(set(m)-set(range(n)))
                    if len(hole)>=2:
                        ml=list(range(n))
                        for i,j in zip(hole,ext):ml[i]=j
                        if signed(ml)<0:wrong_row+=1
                        # compare omitting the sorting sign in the actual wrong-sign cases
                        req(rawdet(n,ml,E)==signed(ml)*v,"exact sorting sign")
        for d in range(1,5):
            for q in (Q(1,3),Q(2,3),Q(3,4)):
                lcounts={}
                for m in it.combinations(range(-d,n+d),n):
                    if sum(m)!=n*(n-1)//2:continue
                    upper=tuple(i-n+1 for i in m if i>=n)
                    lower=tuple(-i for i in m if i<0)
                    l=len(upper)+len(lower)
                    if not l:continue
                    req(upper and lower and l>=2,("balanced both shores",n,m))
                    # remove largest upper distance; it is recovered uniquely
                    holes=set(range(n))-set(m)
                    recover=sum(holes)-sum(n-1+x for x in upper[:-1])+sum(lower)-(n-1)
                    req(recover==upper[-1],"neutral distance reconstruction")
                    lcounts[l]=lcounts.get(l,Q(0))+q**(sum(upper)+sum(lower))
                for l,v in lcounts.items():
                    bound=Q(math.comb(n,l))*(q/(1-q))**(l-1)*Q(2**(l-1)-1,math.factorial(l-1))
                    req(v<=bound,("sorted balanced count",n,d,q,l,v,bound))
                    counts+=1
    families=[
        [(1,K(Q(1,3),Q(1,5)),K(Q(3,4),Q(1,7))),
         (-1,K(Q(1,4),Q(1,6)),K(Q(5,4),Q(-1,5)))],
        [(1,K(Q(1,3),Q(1,5)),K(Q(3,4),Q(1,7))),
         (1,K(Q(1,3),Q(1,5)),K(Q(4,5),Q(-1,3))),
         (-1,K(Q(1,4),Q(1,6)),K(Q(5,4),Q(-1,5)))],
        [(-1,K(Q(1,3),Q(1,5)),K(Q(3,4),Q(1,7))),
         (-1,K(Q(1,3),Q(1,5)),K(Q(4,5),Q(-1,3))),
         (1,K(Q(1,4),Q(1,6)),K(Q(5,4),Q(-1,5)))]]
    complex_tail=0
    for fac in families:
        hat=exact_phi(fac)
        for n in range(4,8):
            for side in (-1,1):
                p=sum(d==side for d,_,_ in fac)
                rows=range(n,n+p+3) if side==1 else range(-p-3,0)
                for rr in it.combinations(rows,p+1):
                    for cols in it.combinations(range(n),p+1):
                        req(det([[hat(i-j) for j in cols] for i in rr])==K.zero,
                            ("complex independent/repeated pole tail rank",n,side,rr,cols))
                        complex_tail+=1
    req(wrong_row>0,"nonvacuous sign control")
    print(json.dumps({"exact_gaussian_rational_row_expansion":cases,
                      "balanced":balanced,"nonneutral":nonneutral,
                      "singular_sea_nonzero_exterior_minor":singular,
                      "wrong_sign_controls":wrong_row,
                      "exact_weighted_sorted_count_bounds":counts,
                      "complex_independent_repeated_pole_forbidden_minors":complex_tail},
                     sort_keys=True))
if __name__=="__main__":run()
