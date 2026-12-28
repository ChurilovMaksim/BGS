#!/usr/bin/env python3
"""Exact Gaussian-rational controls for the near-native scalar information gap.
These are finite algebra controls, not physical amplitudes/spectral predictions.
The rational unit rotation is a surrogate testing the same first-order
identity and elementary remainder bound as the exponential phase in the proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import gcd
import json


ZERO=(Q(0),Q(0));ONE=(Q(1),Q(0))
ROOT=(ONE,(Q(0),Q(1)),(-Q(1),Q(0)),(Q(0),-Q(1)))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def scale(a,c):return (a[0]*c,a[1]*c)
def sq(a):return a[0]*a[0]+a[1]*a[1]
def summ(xs):return sumg(list(xs))
def sumg(xs):return sum(a for a,b in xs),sum(b for a,b in xs)
G=list(product(range(4),repeat=2));D=len(G);zero=(0,0)
def gp(x,y):return tuple((a+b)%4 for a,b in zip(x,y))
def gn(x):return tuple(-a%4 for a in x)
def gs(x,y):return gp(x,gn(y))
def chi(k,x):return ROOT[sum(a*b for a,b in zip(k,x))%4]
def transform(v):return {k:summ(mul(v[x],chi(gn(k),x)) for x in G) for k in G}
def corr(v,w):return {a:summ(mul(v[gp(x,a)],conj(w[x])) for x in G) for a in G}
def en(v):return sum(sq(v[x]) for x in v)
def L(x):return (3*x[0]%4,(2*x[0]+3*x[1])%4)
assert all(L(L(x))==x for x in G)
I={x for x in G if L(x)==x};P=set(G)-I;Dp=len(P)
def spectrum():
    b={}
    for x in G:
        o=min(x,L(x));a=1+int((o[0]+o[1])%2);c=(2*o[0]+o[1])%3-1
        b[x]=(Q(a,5),Q(c,7))
    return b
def masked_corr(v,allowed,distinct=False):
    return {a:summ(mul(v[gp(x,a)],conj(v[x])) for x in allowed
                   if gp(x,a) in allowed and (not distinct or gp(x,a) not in {x,L(x)})) for a in G}
def check_additive():
    b=spectrum();p=transform(b);C=corr(b,b)
    total=0;zdiffs=[]
    for q in [(Q(0),Q(0)),(Q(2),Q(3)),(Q(-5),Q(1))]:
        z=sub(q,p[zero]);u0={x:scale(z,Q(1,D)) for x in G};a={x:add(b[x],u0[x]) for x in G}
        pnew=transform(a)
        assert pnew[zero]==q
        assert all(pnew[k]==p[k] for k in G if k!=zero)
        Delta=sq(q)-sq(p[zero])
        Cnew=corr(a,a)
        assert all(sub(Cnew[x],C[x])==(Delta/D,0) for x in G)
        assert en(u0)==sq(z)/D
        assert en({x:sub(Cnew[x],C[x]) for x in G})==Delta**2/D
        # Exact primitive-only correction, including unchanged improper roots.
        u={x:scale(z,Q(1,Dp)) if x in P else ZERO for x in G}
        v={x:sub(u[x],u0[x]) for x in G}
        assert summ(v.values())==ZERO and en(v)==sq(z)*len(I)/(D*Dp)
        assert en(u)>=en(u0)
        c={x:add(b[x],u[x]) for x in G};pc=transform(c)
        assert pc[zero]==q and all(c[x]==b[x] for x in I)
        vp=transform(v)
        assert all(vp[k]==sub(pc[k],pnew[k]) for k in G)
        Cc=corr(c,c);cv={x:add(sub(Cc[x],C[x]),(-Delta/D,Q(0))) for x in G}
        d1=corr(v,b);d2=corr(b,v);d3=corr(v,v)
        assert all(cv[x]==add(add(d1[x],d2[x]),d3[x]) for x in G)
        for f in [d1,d2]:
            assert en(f)<=max(sq(p[k]) for k in G)*en(v)
        # Exact masked primitive correlations (distinct geometric roots)
        Cp=masked_corr(b,P,True);Cp_new=masked_corr(c,P,True)
        samep=masked_corr(b,P);samep_new=masked_corr(c,P)
        for x in G:
            # At every nonzero displacement the missing same-orbit pairs obey
            # the ordinary exclusion identity, not a phase-dependent mark.
            excluded=summ(mul(b[gp(y,x)],conj(b[y])) for y in P
                          if gp(y,x) in P and gp(y,x) in {y,L(y)})
            assert sub(samep[x],Cp[x])==excluded
        total+=1;zdiffs.append(str(Delta))
    return dict(additive_exact_cases=total,primitive_root_count=Dp,imprimitive_root_count=len(I),exact_intensity_changes=zdiffs)

def unit_rotation(theta):
    # Rationally parameterized unit phase with same Taylor linear term.
    h=theta/2
    rot=( (1-h*h)/(1+h*h),2*h/(1+h*h))
    assert sq(rot)==1
    assert sq(sub(rot,ONE))<=theta*theta
    assert sq(sub(sub(rot,ONE),(Q(0),theta)))<=theta**4/4
    return rot

def phase_first_order(b,s,eligible):
    d=len(eligible)
    B0=scale(summ(scale(mul(b[x],b[x]),1/sq(b[x])) for x in eligible),Q(1,d))
    theta={x:(2*mul(s,conj(b[x]))[1]/(d*sq(b[x])) if x in eligible else Q(0)) for x in G}
    first={x:mul(b[x],(Q(0),theta[x])) for x in G}
    assert summ(first.values())==sub(s,mul(B0,conj(s)))
    assert all(sq(first[x])<=4*sq(s)/(d*d) for x in eligible)
    c={x:mul(b[x],unit_rotation(theta[x])) for x in G}
    w={x:sub(c[x],b[x]) for x in G}
    assert all(sq(c[x])==sq(b[x]) for x in G) # exact true-modulus surrogate
    assert all(c[x]==b[x] for x in G if x not in eligible)
    assert en(w)<=4*sq(s)/d
    return B0,theta,c,w

def exact_phase_checks():
    arrays=[spectrum()]
    # Flat collinear, alternating collinear and imaginary collinear examples.
    for factor in [ONE,ROOT[1]]:
        arrays.append({x:scale(factor,Q(1 if min(x,L(x))[0]%2 else -1,3)) for x in G})
    # Balanced axis model, B0 not necessarily real in the primitive subset.
    arrays.append({x:scale(ROOT[(min(x,L(x))[0]+sum(min(x,L(x))))%4],Q(2,7)) for x in G})
    n=0;extreme=0
    for b in arrays:
        base=transform(b);baseC=corr(b,b)
        assert all(b[x]==b[L(x)] for x in G)
        for eligible in [set(G),P]:
            for s in [(Q(1,17),Q(2,17)),(Q(-2,31),Q(0)),(Q(0),Q(3,29))]:
                B0,theta,c,w=phase_first_order(b,s,eligible)
                assert all(c[x]==c[L(x)] for x in G)
                change={x:sub(corr(c,c)[x],baseC[x]) for x in G}
                FT=transform(c)
                direct=scale((sum((sq(FT[k])-sq(base[k]))**2 for k in G),Q(0)),Q(1,D))[0]
                assert en(change)==direct
                # Cauchy/Parseval with actual cap of the synthetic finite vector.
                # |new intensity-old|² <= 2(|new p|²+|old p|²)|delta p|².
                assert en(change)<=2*(max(sq(y) for y in FT.values())+
                                      max(sq(y) for y in base.values()))*en(w)
                n+=1;extreme+=int(sq(B0)==1)
    assert extreme
    # Finite collinear cancellation with saturated baseline:
    # phase-only increase cannot promise the old exact cap.
    b={x:(Q(1,4) if x[0]<3 else -Q(1,4),Q(0)) for x in G}
    p=transform(b)
    B0,theta,c,_=phase_first_order(b,(Q(0),Q(1,3)),set(G))
    assert B0==ONE
    old=sq(p[zero]);new=sq(transform(c)[zero]);assert new>old
    return dict(phase_rational_controls=n,rank_one_cases=extreme,
                saturated_baseline_intensity=str(old),phase_steered_intensity=str(new))

def band_values():
    def w(N,m):return 16*max(Q(0),1-4*abs(Q(m,N)-Q(3,2)))**2
    vals=[]
    for N in [41,101,401,1001]:
        k=(N-1)//2;band=range((5*N+3)//4,7*N//4+1)
        plain=sum(w(N,m)*(N if m%N==0 else 0)**2/N**2 for m in band)
        doubled=sum(w(N,m)*(2*k*(m%k==0)+1)**2/N**2 for m in band)
        assert plain==0
        assert 0<doubled<=17
        vals.append(dict(N=N,regular=str(plain),double_grid=str(doubled),decimal=float(doubled)))
    assert Q(vals[-1]["double_grid"])>Q(79,5)
    return vals
if __name__=="__main__":
    print(json.dumps({**check_additive(),**exact_phase_checks(),"band_spectral_examples":band_values()},sort_keys=True,indent=2))
