#!/usr/bin/env python3
"""Finite arithmetic, Fourier relator, word Taylor and slope tests only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
import cmath
from fractions import Fraction as Q
from itertools import product
import json
import math
import mpmath as mp
S=(-8,-7,-6,-1,0,1,6,7,8)
SUP=[(a,b) for a,b in product((-1,1),S)]
def modes(K):
    r=7 if K==9 else 1
    return [(1,b) for b in (-r,0,r)]
def chi(l,K):
    a,b=l
    return ((-3*a+4*b)%K,(-a)%K)
def convolution(d,e):
    y=Counter()
    for a,b in d.items():
        for c,h in e.items():y[a+c]+=b*h
    return y
def source():
    v=convolution({0:1,7:Q(1,2),-7:Q(1,2)},{0:1,1:Q(-1,2),-1:Q(-1,2)})
    assert sorted(v)==list(S)
    for k in (0,-1,1,7,-7):assert abs(v[k])/200>=Q(1,400)
    return v
def relator(K,t,s,u,v):
    # Independent translated-kick word expansion in left composition order.
    def A(t):return [("T",(-3*t,4*t))]
    def B(s):return [("H",1),("T",(-s,0)),("H",-1)]
    word=A(u)+B(v)+A(t)+B(s)+A(-t)+B(-s)+B(-v)+A(-u)
    c=Counter();x=y=0
    for op,val in word:
        if op=="T":x=(x+val[0])%K;y=(y+val[1])%K
        else:c[x,y]+=val
    assert (x,y)==(0,0)
    cx=(-3*u-v)%K;cy=4*u%K
    d=Counter()
    for i,j,z in ((1,0,1),(1,1,-1),(0,0,-1),(0,1,1)):
        d[(cx-3*t*i-s*j)%K,(cy+4*t*i)%K]+=z
    assert c==d
def finite():
    v=source()
    tests=0
    for K in range(9,1020,2):
        for l in modes(K):
            assert [k for k in SUP if chi(k,K)==chi(l,K)]==[l]
            m,n=chi(l,K)
            for x in (m,n):
                order=K//math.gcd(x,K)
                assert order>=3 and order%2==1
            tests+=1
    failed={K:[] for K in (3,5,7)}
    for K in failed:
        for l in [(1,b) for b in (-1,0,1)]:
            if [k for k in SUP if chi(k,K)==chi(l,K)]!=[l] or not all(chi(l,K)):
                failed[K].append(l)
        assert failed[K]
    # Direct word versus formal double-difference before Fourier analysis.
    nrel=0
    for k in (3,5,7,9,11,13,17,21,35,41):
        for t,s,u,vv in product(range(4),repeat=4):
            relator(k,t,s,u,vv);nrel+=1
    # Finite real Fourier projection onto exactly the expected positive/negative mode.
    dft_count=0;worst=0.
    for K in (9,11,15,21,41):
        root=cmath.exp(2j*math.pi/K)
        for l in modes(K):
            m,n=chi(l,K)
            s=max(range(K),key=lambda j:abs(root**(-n*j)-1))
            t=max(range(K),key=lambda j:abs(root**(-m*j)-1))
            def coeff(k):
                a,b=k
                c=(complex(-3,-4)/5 if a==1 else complex(-3,4)/5)*float(v[b])/200
                mx,nx=chi(k,K)
                return c*(root**((-t*mx)%K)-1)*(1-root**((-s*nx)%K))
            hl=coeff(l)
            assert abs(hl)>3/400-1e-14
            for phase in (1,1j):
                weights=[((phase/hl)*root**((m*u+n*w)%K)).real/(K*K)
                         for u,w in product(range(K),repeat=2)]
                assert sum(map(abs,weights))<134
                for k in SUP:
                    mx,nx=chi(k,K)
                    observed=coeff(k)*sum(wgt*root**((-mx*u-nx*w)%K) for (u,w),wgt in zip(product(range(K),repeat=2),weights))
                    expected=phase/2 if k==l else (phase.conjugate()/2 if k==(-l[0],-l[1]) else 0)
                    worst=max(worst,abs(observed-expected));dft_count+=1
    assert worst<1e-11
    return tests,nrel,dft_count,worst,failed
def margin():
    tau=Q(1,10**80);delta=Q(1,10**32);t=Q(3,1000);a=Q(1,100)
    assert 400<Q(134*3) and 8*134==1072
    assert 10**9*1072**2 < 2*10**15
    assert 19*8*10**4 < 2*10**6
    assert 2*10**6*tau < 10**15*(delta/2)**2
    assert 16*t*3*10**15*delta*(1+80000*t) < Q(1,10**12)
    assert a*a/16-3*a**4-3*Q(1,10**9)>Q(1,10**6)
    ndir=0
    for x,y in product(range(-25,26),repeat=2):
        if not (x or y):continue
        L=x*x+3*y*y
        u2=[Q(x*x),Q((x+3*y)**2,4),Q((x-3*y)**2,4)]
        assert sum(u2)==Q(3,2)*L
        assert sum(u*(L-u) for u in u2)==Q(3,8)*L*L
        ndir+=1
    # Finite quotient stopping test, genuinely state-dependent log-drift surrogate.
    # +/-1 equal probability, score increments 1 or 3 (expectation 2 at every state).
    qtests=0
    for g in range(2,12):
        surv={0:Q(1)};tot_increments=Q(0);et=Q(0);arrivals=Q(0);ev=Q(0)
        scores={0:Q(0)}
        for j in range(1,33):
            et+=sum(surv.values());ns=Counter();nscore=Counter()
            for u,p in surv.items():
                for step in (1,-1):
                    w=(u+step)%g;inc=2+(1 if u%2 else -1)*step
                    tot_increments+=p*inc/2
                    h=(scores[u]+p*inc)/2
                    if w==0:arrivals+=p/2;ev+=h
                    else:ns[w]+=p/2;nscore[w]+=h
            surv,scores=dict(ns),dict(nscore)
            assert arrivals+sum(surv.values())==1
            assert tot_increments==2*et==ev+sum(scores.values())
            qtests+=1
    return ndir,qtests
def literal():
    # 210-digit numerical crosscheck of actual underlying conjugations, not a certificate
    # of the C^1 gap. The time-tau RK4 flow itself is not a group generator.
    mp.mp.dps=210;pi2=2*mp.pi;tau=mp.mpf("1e-80");alpha=mp.atan2(4,-3)
    def X(z):
        p,q=z;t=pi2*q;u=pi2*p-alpha
        c,s=mp.cos(t),mp.sin(t);C,S7=mp.cos(7*t),mp.sin(7*t)
        r=(1-C)*(1+c);rp=7*S7*(1+c)-(1-C)*s
        D=(1+C)*(1-c)/100;Dp=(-7*S7*(1-c)+(1+C)*s)/100
        return (7*S7-rp/10-(rp*s+r*c)/100-Dp*mp.cos(u),-D*mp.sin(u))
    def add(a,b,h=1):return (a[0]+h*b[0],a[1]+h*b[1])
    def kick(z,h):
        k1=X(z);k2=X(add(z,k1,h/2));k3=X(add(z,k2,h/2));k4=X(add(z,k3,h))
        return add(z,tuple((a+2*b+2*c+d)/6 for a,b,c,d in zip(k1,k2,k3,k4)),h)
    def A(z,h):return add(z,(-3,4),h)
    def B(z,h):return kick(add(kick(z,-tau),(-1,0),h),tau)
    err=mp.mpf(0);peak=mp.mpf(0);num=0
    for K in (9,11,41):
        for i,j in ((1,5),(2,3),(7,1),(11,19)):
            z=(mp.mpf(i)/23,mp.mpf(j)/29);t=mp.mpf(i)/K;s=mp.mpf(j)/K
            actual=A(B(A(B(z,-s),-t),s),t)
            x1=X(A(z,-t));x2=X(add(A(z,-t),(-1,0),-s));x3=X(z);x4=X(add(z,(-1,0),-s))
            jet=[a-b-c+d for a,b,c,d in zip(x1,x2,x3,x4)]
            for a,x,d in zip(actual,z,jet):
                err=max(err,abs((a-x)/tau-d));peak=max(peak,abs(d))
            num+=1
    assert err<mp.mpf("1e-69") and peak>mp.mpf("1e-3")
    return num,mp.nstr(err,6),mp.nstr(peak,6)
if __name__=="__main__":
    n,w,d,e,bad=finite();a,b=margin();k,l,p=literal()
    print(json.dumps({"status":"PASS","isolated_mode_tests":n,"exact_relator_jet_tests":w,"DFT_mode_output_tests":d,"DFT_max_abs_error":e,"small_K_control_obstructions":bad,"exact_angle_identities":a,"finite_return_score_checks":b,"literal_RK4_spots":k,"max_literal_scaled_jet_error":l,"max_observed_jet_magnitude":p},sort_keys=True))
    print("Finite arithmetic and native word-jet checks only; surface ergodicity and global norm gap are analytic.")
