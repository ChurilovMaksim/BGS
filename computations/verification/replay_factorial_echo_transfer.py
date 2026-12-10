#!/usr/bin/env python3
"""Exact finite combinatorics in the sharp factorial echo proof; one optional floating trigonometric cross-check."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, isqrt
import json, random


def ck(z):
    if not z: raise ArithmeticError('factorial echo replay failed')


def compositions(total,n):
    if n==1:
        yield (total,)
    else:
        for i in range(total+1):
            for x in compositions(total-i,n-1):yield (i,)+x


def maxi(v):
    n=len(v);m=[Q(0)]*n
    for j in range(n):
        S=0
        for k in range(n):
            S+=v[(j+k)%n];q=Q(S,k+1)
            for s in range(k+1):m[(j+s)%n]=max(m[(j+s)%n],q)
    return m


def cp():
    c=0;worst=Q(0);w3=Q(0)
    for n in range(1,8):
        for v in compositions(n,n):
            M=maxi(v);ratio=sum(x**4 for x in M)/sum(x**4 for x in v)
            ck(ratio<=64 and min(M)>=1)
            worst=max(ratio,worst);r3=sum(x**3 for x in M)/sum(x**3 for x in v);w3=max(w3,r3)
            ck(r3<=36 and sum(x*y*y for x,y in zip(v,M))**3<=sum(x**3 for x in v)*sum(x**3 for x in M)**2);c+=1
    return c,str(worst),str(w3)


def local(n,a,b,R,mg=None):
    # Locations in microscopic units on circle length n. Each pair is a labeled movement.
    A=Q(n,R); v=[0]*n
    for x in a:v[int(x%n)]+=1
    M=maxi(v) if mg is None else mg
    near=[0]*n;far=[0]*n;S=[Q(0)]*n;cost=Q(0);bad=[[] for i in range(n)]
    for x,y in zip(a,b):
        e=min((x-y)%n,(y-x)%n);idx=int(y%n)
        cost+=min(A*A,e*e)
        if 1<e<=A:bad[idx].append((e,x))
        if e<=A:near[idx]+=1;S[idx]+=e*e
        else:far[idx]+=1
    ck(sum(S)<=cost and sum(far)*A**2<=cost and sum(x*x for x in far)<=sum(far)**2)
    for group in bad:
        group.sort()
        for j,(e,x) in enumerate(group):
            ck(j<=8*(1+e)*M[int(x%n)])
            for _,y in group[:j]:ck(min((x-y)%n,(y-x)%n)<=2*e+1)
    ck(sum(len(g)**2 for g in bad)<=sum(1+16*(1+e)*M[int(x%n)] for g in bad for e,x in g))
    counter=0
    for i,k in enumerate(near):
        M0=M[i]
        for s in (Q(1,4),Q(1,2),Q(1),Q(2),Q(7,2)):
            ck(k<=(2*ceil(s)+3)*M0+S[i]/s**2)
        lhs=max(0,k*k-50*M0**2)
        ck(lhs**3<=72**3*M0**4*S[i]**2)
        if lhs:counter+=1
    return counter


def movement():
    total=0;active=0
    for n in (1,2,3):
        for a in product(range(n),repeat=n):
            v=tuple(a.count(i) for i in range(n));M=maxi(v)
            for b in product(range(n),repeat=n):
                for R in range(1,n+1):
                    active+=local(n,a,b,R,M);total+=1
    rng=random.Random(631)
    for n in (5,9,13):
        for _ in range(30):
            a=[Q(rng.randrange(6*n),6) for i in range(n)]
            b=[Q(rng.randrange(6*n),6) for i in range(n)]
            active+=local(n,a,b,rng.randrange(1,n+1));total+=1
    for n in (31,63,127,255):
        m=isqrt(n)
        active+=local(n,list(range(n)),[0]*m+list(range(m,n)),1,[Q(1)]*n);total+=1
    return total,active


def sharp():
    # Physical positions are integer bins, so for a compact half-spacing test
    # (continuous tent of value one at zero) P=sum_i n_i(n_i-1)/N exactly.
    import numpy as np
    rows=[];err=0.
    for n in (15,63,255,1001,2047):
        a=list(range(n));D=[2*(j//2) for j in a];b=isqrt(n);S=[0]*b+a[b:]
        def pairs(x):
            v=[0]*n
            for z in x:v[z]+=1
            return Q(sum(k*(k-1) for k in v),n)
        ref,dimer,spike=map(pairs,(a,D,S))
        ck(ref==0 and dimer==Q(n-1,n) and spike==Q(b*(b-1),n))
        x=[]
        for R in (1,isqrt(n),int(n**.75),int(n**.9),n):
            for name,moved in (('dimer',D),('spike',S)):
                ds=[min((j-k)%n,(k-j)%n) for j,k in zip(a,moved)]
                cost=sum(min(1,Q(R*e,n)**2) for e in ds)/n
                # Do not evaluate trigonometric arrays larger than the support of nonzero labels.
                arr,cnt=np.unique(np.array(ds),return_counts=True)
                er2=float(np.sum(cnt[:,None]*(4*np.sin(np.pi*arr[:,None]*np.arange(1,R+1)[None,:]/n)**2))/(R*n))
                ck(er2+1e-14>=16/81*float(cost) and er2<=4*np.pi**2*float(cost)+1e-13)
                if name=='spike':ck(er2<=4*b/n+1e-13)
                x.append([R,name,str(cost),round(er2,12)])
        rows.append(dict(N=n,sqrt_floor=b,exact_dimer=str(dimer),exact_spike=str(spike),budgets=x))
    return rows

def sharp_reference():
    # N=k^10, b=k^5, w=k^2. First w bins contain l=k^3 points apiece.
    # This is an exact p=5/2 sharpness control (k an odd perfect square).
    rows=[]
    for k in (9,25,49,81,121):
        n=k**10;b=k**5;w=k**2;l=k**3;L=(l-1)//2
        d=L*(L+1)//2;d2=L*(L+1)*(2*L+1)//6
        moment=Q(n-b+w*l*l*isqrt(l),n)
        ck(moment==1-Q(b,n)+Q(1,isqrt(k)))
        displacement=Q((b-1)*b*(2*b-1),6*l*l*n)
        before=Q(2,n)*(b*L-d-Q(2,l)*(b*d-d2));after=Q(b*(b-1),n)
        ck(before<=Q(2,w) and after>Q(99,100) and displacement<Q(1,3*k))
        rows.append([k,str(moment),str(displacement),str(before),str(after)])
    return rows

if __name__=='__main__':
    a,b,b3=cp();c,d=movement()
    print(json.dumps(dict(exhaustive_reference_occupancies=a,max_finite_L4_ratio=b,max_finite_L3_ratio=b3,
        labeled_transport_budget_fixtures=c,nontrivial_positive_local_excess_fixtures=d,sharp_regimes=sharp(),cubic_reference_sharpness=sharp_reference()),indent=2))
