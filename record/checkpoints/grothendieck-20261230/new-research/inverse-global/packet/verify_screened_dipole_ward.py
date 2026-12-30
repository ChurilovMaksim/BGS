#!/usr/bin/env python3
"""Independent exact algebra and numerical controls for screened dipole Ward.
No simulation of the target local law is inferred from these finite cases.
The failure modes are deliberately incorrect formulae, rejected also with -O.
"""
import argparse
import itertools
import json
from fractions import Fraction as Q
import math
import random


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def w(u):
    return (u - 1)**2 * (2 - u)**2 if 1 < u < 2 else Q(0)


def wp(u):
    return 2*(u-1)*(2-u)*(3-2*u) if 1 < u < 2 else Q(0)


def b(u, v):
    return wp(u) if u == v else (w(u) - w(v))/(u-v)


def h(t, eps):
    z = t/eps
    return t*(1-z*z)**2 if abs(z) < 1 else Q(0)


def hp(t, eps):
    z = t/eps
    return (1-z*z)*(1-5*z*z) if abs(z) < 1 else Q(0)


def test_tail(rng):
    nm=0
    for _ in range(2500):
        n=rng.randrange(1,9)
        xs=[Q(rng.randrange(-40,41),10) for i in range(n)]
        fs=[Q(rng.randrange(-20,21),7) for i in range(n-1)]
        fs.append(-sum(fs))
        y=Q(rng.choice([-1,1])*rng.randrange(90,1000),10)
        raw=sum(f/(x-y) for x,f in zip(xs,fs))
        grouped=sum(f*(1/(x-y)+1/y) for x,f in zip(xs,fs))
        require(raw==grouped,'screened affine cancellation')
        bound=sum(abs(f*x) for x,f in zip(xs,fs))/(abs(y)*(abs(y)-4))
        require(abs(grouped)<=bound,'absolute reciprocal tail')
        nm += 1
    return nm


def test_dipoles(rng):
    nm=0
    for _ in range(1200):
        n=rng.randrange(2,12)
        fs=[Q(rng.randrange(-30,31),13) for i in range(n-1)]
        fs.append(-sum(fs))
        ws=[Q(1) if f else Q(rng.randrange(0,6),5) for f in fs]
        sw=sum(ws)
        if sw==0:
            require(not any(fs),'zero denominator permitted only for zero motion')
        else:
            for i in range(n):
                got=sum(fs[i]*ws[j]-ws[i]*fs[j] for j in range(n))/sw
                require(got==fs[i],'weighted dipole generation')
                nm += 1
    return nm


def test_reservoir(rng):
    nm=0
    for _ in range(1500):
        R=rng.randrange(2,20)
        us=[Q(rng.randrange(-20,41),10) for i in range(rng.randrange(1,16))]
        S=Q(rng.randrange(-50,51),9)
        chi=Q(rng.randrange(0,11),10)
        T=sum(map(w,us))
        if T==0:
            chi=Q(0)
            gs=[Q(0)]*len(us)
        else:
            gs=[-chi*S*w(u)/T for u in us]
        require(sum(gs)==-chi*S,'reservoir compensator exactly screened including T=0')
        if T==0:
            continue
        # 2 sum_{i<j}; at coincident locations use the derivative of the individual
        # reservoir weights with the common factor held at that configuration.
        raw=Q(0)
        for i,j in itertools.combinations(range(len(us)),2):
            if us[i]==us[j]:
                quotient=-chi*S*wp(us[i])/(T*R)
            else:
                quotient=(gs[i]-gs[j])/(R*(us[i]-us[j]))
            raw += 2*quotient
            nm += 1
        # Scaled empirical measure mass 1/R per true label.
        double=sum(b(u,v) for u in us for v in us)/R**2
        diag=sum(wp(u) for u in us)/R**2
        formula=-chi*S/(T/R)*(double-diag)
        require(raw==formula,'reservoir continuum formula excludes precisely one self-label per label')
        # Independent derivative by elementary quotient rule per-coordinate.
        slope=Q(rng.randrange(-5,6),11) # derivative of chi0 wrt T/R
        direct=Q(0)
        for i,u in enumerate(us):
            dwi=wp(u)/R
            # derivative of chi(T/R) * w_i/T; chain rule explicitly.
            direct -= S*((slope*dwi/R)*(w(u)/T)+chi*(dwi*T-w(u)*dwi)/T**2)
        aggregate=-S*(chi/T*sum(wp(u)/R for u in us)+(slope/(R*T)-chi/T**2)*sum(w(u)*wp(u)/R for u in us))
        require(direct==aggregate,'reservoir divergence chain rule')
    return nm


def test_collision():
    nm=0
    for k in range(1,7):
        for multiplicities in itertools.product(range(1,5),repeat=k):
            if sum(multiplicities)>16:
                continue
            xs=[Q(i,3) for i,n in enumerate(multiplicities) for j in range(n)]
            n=len(xs)
            eps=Q(1,10)
            fs=[sum(h(x-y,eps) for j,y in enumerate(xs) if i!=j) for i,x in enumerate(xs)]
            div=sum(hp(xs[i]-xs[j],eps) for i in range(n) for j in range(n) if i!=j)
            pair=Q(0)
            for i,j in itertools.combinations(range(n),2):
                if xs[i]==xs[j]:
                    quotient=2*hp(Q(0),eps)+sum(hp(xs[i]-xs[t],eps) for t in range(n) if t!=i and t!=j)
                else:
                    quotient=(fs[i]-fs[j])/(xs[i]-xs[j])
                pair+=2*quotient
            exact=sum(m*(m-1)*(m+1) for m in multiplicities)
            require(div+pair==exact,'collision test exact coefficient')
            require((exact>0)==any(m>1 for m in multiplicities),'collision test positivity iff collision')
            nm += 1
    return nm


def test_reciprocal(rng):
    nm=0
    for _ in range(1700):
        ys=[Q(rng.choice([-1,1])*rng.randrange(1,151),10) for i in range(rng.randrange(0,20))]
        R=Q(rng.randrange(1,40),10)+Q(1,30)
        L=R+Q(rng.randrange(1,100),10)+Q(1,30)
        def A(t):
            return sum((1 if y>0 else -1) for y in ys if abs(y)<=t)
        cuts=[R]+sorted(set(abs(y) for y in ys if R<abs(y)<L))+[L]
        integ=sum(A(a)*(1/a-1/c) for a,c in zip(cuts,cuts[1:]))
        rhs=A(L)/L-A(R)/R+integ
        lhs=sum(1/y for y in ys if R<abs(y)<=L)
        require(lhs==rhs,'Stieltjes symmetric reciprocal tail')
        nm+=1
    return nm


def test_continuum():
    import numpy as np
    import mpmath as mp
    mp.mp.dps=50
    wm=lambda u:(u-1)**2*(2-u)**2
    mass=mp.quad(wm,[1,2])
    require(abs(mass-mp.mpf(1)/30)<mp.mpf('1e-49'),'exact quartic mass')
    cases=[]
    for C in (4,8,16,32):
        exact=2*mp.quad(lambda u:wm(u)*mp.log((C+u)/(C-u)),[1,2])/mass
        require(abs(exact)<mp.mpf(12)/C,'continuum compensation vanishes at inverse cutoff scale')
        # Independent Riemann sum from the symmetric divided-difference kernel,
        # not from a discretized reciprocal PV, including the diagonal derivative.
        for R in (12,24,48):
            x=np.arange(-C*R,C*R,dtype=float)/R+0.5/R
            mask=(1<x)&(x<2)
            idx=np.flatnonzero(mask)
            wv=np.zeros(len(x)); wv[idx]=(x[idx]-1)**2*(2-x[idx])**2
            rows=x[idx,None]; d=rows-x[None,:]
            numer=wv[idx,None]-wv[None,:]
            out=np.divide(numer,d,out=np.zeros_like(numer),where=d!=0)
            for r,i in enumerate(idx):
                out[r,i]=2*(x[i]-1)*(2-x[i])*(3-2*x[i])
            total=(2*out.sum()-out[:,idx].sum())/(R*R)
            norm=wv.sum()/R
            got=total/norm
            err=abs(got-float(exact))
            require(err<20/R**2,'direct continuum kernel Riemann sum')
            cases.append({'C':C,'R':R,'value':got,'exact':str(exact),'error':err})
    return cases


def test_crystal():
    # eta(x)=(1-x²/4)² for |x|<2, zero elsewhere, C¹. Exact integral
    # via polynomial products; direct finite unit-clock sum on the phase cell.
    def poly_mul(a,b):
        c=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): c[i+j]+=x*y
        return c
    def shifted_eta(s):
        xx=[Q(s*s),Q(2*s),Q(1)]
        a=[Q(1)-xx[0]/4,-xx[1]/4,-xx[2]/4]
        return poly_mul(a,a)
    def integr(p,a,b):return sum(c*(Q(b)**(k+1)-Q(a)**(k+1))/(k+1) for k,c in enumerate(p))
    expected=2*integr(poly_mul(shifted_eta(0),shifted_eta(1)),-2,1)
    actual=Q(0)
    for j in range(-4,5):
        # points x=j+s, adjacent x+1, 0<s<1. Only j=-2,-1,0 fit.
        if j>=-2 and j+1<=1:
            actual+=2*integr(poly_mul(shifted_eta(j),shifted_eta(j+1)),0,1)
    require(expected==actual and expected>0,'nonzero screened crystal divergence')
    return str(actual)


def adverse(mode):
    if mode=='unscreened':
        x,y,f=Q(1),Q(5),Q(1)
        require(f/(x-y)==f*(1/(x-y)+1/y),'unscreened common term cannot disappear')
    elif mode=='drop_duplicate_label':
        us=[Q(5,4),Q(5,4)]; T=sum(map(w,us)); S=Q(1)
        raw=-2*S*wp(us[0])/T
        wrong=Q(0) # incorrectly deleting all geometrically equal ordered pairs
        require(raw==wrong,'coincident physical labels cannot be dropped as self-labels')
    elif mode=='half_collision':
        m=3; wrong=m*(m-1)+m*m*(m-1)//2
        require(wrong==m*(m-1)*(m+1),'lost beta-two factor')
    elif mode=='unnormalized_reservoir':
        S=Q(1); us=[Q(3,2),Q(5,4)]
        require(S-S*sum(map(w,us))==0,'uncompensated displacement')
    else:
        raise ValueError(mode)


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--adverse',choices=['unscreened','drop_duplicate_label','half_collision','unnormalized_reservoir']); args=ap.parse_args()
    if args.adverse:
        adverse(args.adverse)
        raise RuntimeError('invalid implementation was not rejected by its witness')
    rng=random.Random(741588)
    result={'tail':test_tail(rng),'dipole_rows':test_dipoles(rng),'reservoir_pairs':test_reservoir(rng),'collision_patterns':test_collision(),'reciprocal':test_reciprocal(rng),'continuum':test_continuum(),'crystal_divergence':test_crystal()}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':main()
