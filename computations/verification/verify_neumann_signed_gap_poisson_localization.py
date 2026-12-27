#!/usr/bin/env python3
"""Finite independent guards for native signed-gap/Poisson localization.
No BGS limit, native long-time trace estimate, or numerical literal tau claimed.
Adversarial repeated labels and antipodal atoms included deliberately.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter
from itertools import product
import math,cmath,random
import numpy as np
from scipy.integrate import quad
rng=random.Random(1791); counts=Counter();errors=Counter()
# Rational periodic gap measures and their odd primitive. Label coordinates are
# integer multiples of 1/q in unfolded circle; all group differences exact.
def gap(X,M):return Counter((x-y)%M for x in X for y in X)
def primitive(X,Y,N,q):
    M=N*q; assert M%2==0 and len(X)==len(Y)==N
    gx,gy=gap(X,M),gap(Y,M);nu={j:F(gx[j]-gy[j],N) for j in range(M)}
    assert sum(nu.values())==0 and all(nu[j]==nu[-j%M] for j in range(M))
    cuts=range(-M//2,M//2); P={}
    for j in cuts: # interval (j/q,(j+1)/q) avoids atoms; midpoint exact.
        t=F(2*j+1,2)
        z=sum(nu[k%M]for k in cuts if abs(k)<=abs(t));P[j]=z/2 if t>0 else -z/2
    for j in cuts:
        pre=j-1 if j>-M//2 else M//2-1
        assert P[j]-P[pre]==nu[j%M];counts['exact_BV_atoms']+=1
        assert P[j]==-P[-j-1]
    assert sum(P.values())==0 and sum(abs(P[j]-(P[j-1]if j>-M//2 else P[M//2-1]))for j in cuts)==sum(abs(t)for t in nu.values())<=2*N
    return nu,P
# Poisson cumulative integral on real lift t. Stable even at tiny a, with full periods.
def poiscum(t,a,N):
    r=math.exp(-a/N); d=(t+N/2)%N-N/2; k=round((t-d)/N)
    return k+math.atan2((1+r)*math.sin(math.pi*d/N),(1-r)*math.cos(math.pi*d/N))/math.pi

def smoothed(x,a,N,q,P):
    # K is even: integral over y in (j/q,(j+1)/q) K(x-y)dy
    vals=[float(v)*(poiscum((j+1)/q-x,a,N)-poiscum(j/q-x,a,N))for j,v in P.items()if v]
    return sum(vals)
def phase(x,a,N,q,nu):
    r=math.exp(-a/N);M=N*q
    # each adjoint eigenvalue is a gap root; nu coefficient=N^-1 signed multiplicity
    return sum(float(v)*N*cmath.phase(1-r*cmath.exp(2j*math.pi*(x/N+j/M)))for j,v in nu.items()if v)
def weight(s):return 16*max(0.,1-4*abs(s-1.5))**2
def clock_terms(N,q,nu):
    M=N*q;ret=[]
    for m in range(1,2*N+1):
        if weight(m/N):
            dt=N*sum(float(v)*math.cos(2*math.pi*m*j/M)for j,v in nu.items())
            ret.append((m,weight(m/N),dt))
    return ret
for N in (5,9,17,41):
    q=4;M=N*q
    fixtures=[([0]*N,[0]*(N-1)+[M//2]),([0]*(N//2)+[M//2]*(N-N//2),[0]*N),([rng.randrange(M)for _ in range(N)],[rng.randrange(M)for _ in range(N)]), (list(range(0,M,q)),[0]*N)]
    for X,Y in fixtures:
        nu,P=primitive(X,Y,N,q);terms=clock_terms(N,q,nu)
        for m in range(1,min(11,2*N)):
            lam=2*math.pi*m/N
            aP=sum(float(v)*(cmath.exp(-1j*lam*j/q)-cmath.exp(-1j*lam*(j+1)/q))/(1j*lam*N)for j,v in P.items())
            dt=N*sum(float(v)*cmath.exp(-2j*math.pi*m*j/M)for j,v in nu.items())
            e=abs(aP-dt/(2j*math.pi*m*N));errors['fourier']=max(errors['fourier'],e);assert e<1e-10;counts['primitive_fourier']+=1
        for a in (.013,.41,2.,N**-2):
            for k in range(-M//2,M//2, max(1,M//17)):
                x=(k+.317)/q;u=smoothed(x,a,N,q,P);im=phase(x,a,N,q,nu)
                err=abs(u+im/(math.pi*N));errors['phase']=max(errors['phase'],err);assert err<2e-8
                assert abs(u)<=N+1e-9;counts['exact_phase_normalization']+=1
        # All actual frequencies of canonical squared-tent test; synthetic N small
        # numerical independent quadrature of signed pairing and tail by parts.
        if N<=17:
            a=.57;want=sum(w*d for m,w,d in terms)/N**2
            def h(x):return sum(w*math.exp(a*m/N)*math.cos(2*math.pi*m*x/N)for m,w,d in terms)/N
            def hp(x):return -sum(2*math.pi*m/N**2*w*math.exp(a*m/N)*math.sin(2*math.pi*m*x/N)for m,w,d in terms)
            def K(x):
                r=math.exp(-a/N);return (1-r*r)/N/( (1-r)**2+4*r*math.sin(math.pi*x/N)**2 )
            def dp(x):return sum(float(v)*K(x-j/q)for j,v in nu.items()if v)
            def f(x):return -smoothed(x,a,N,q,P)*hp(x)
            body=quad(f,-N/2,N/2,epsabs=2e-8,limit=500)[0];e=abs(body-want);errors['weighted']=max(errors['weighted'],e);assert e<2e-6;counts['weighted_signed']+=1
            for R in (.23*N,.4*N):
                tail=quad(f,-N/2,-R,epsabs=2e-8,limit=500)[0]+quad(f,R,N/2,epsabs=2e-8,limit=500)[0]
                byparts=smoothed(R,a,N,q,P)*h(R)-smoothed(-R,a,N,q,P)*h(-R)+quad(lambda x:h(x)*dp(x),R,N/2,epsabs=2e-8,limit=500)[0]+quad(lambda x:h(x)*dp(x),-N/2,-R,epsabs=2e-8,limit=500)[0]
                err=abs(tail-byparts);errors['tail_parts']=max(errors['tail_parts'],err);assert err<2e-6
                # rigorous conservative analytic bound for tail using TV(f'), aliases, TV(nu).
                variation=math.exp(7*a/4)*(512+64*a+F(8,3)*a*a)
                assert abs(tail)<=4*N*variation/(math.pi**2*R*R);counts['clustered_tail']+=1
# Odd paired far Poisson kernel tail: independent tests including near antipode,
# quantitative d^{-3} derivative vs naive d^{-2} absolute kernel.
for N in (17,41,123,1009):
    for a in (.001,.3,2.):
        r=math.exp(-a/N)
        def K(t):return (1-r*r)/N/((1-r)**2+4*r*math.sin(math.pi*t/N)**2)
        for _ in range(500):
            y=1+(.5*N-1)*rng.random();x=(y/2)*rng.random()
            assert abs(K(y-x)-K(y+x))<=100*a*x/y**3+1e-12;counts['odd_far_derivative']+=1
# Exact rational positive Fejer coefficients and finite Weyl character multiplier
# tested with actual ordinary Weyls and arbitrary matrices; no semiclassical claim.
for N in (5,9,17):
    idx=np.arange(N)
    def W(k,c):
        out=np.zeros((N,N),complex);out[idx,(idx+c)%N]=np.exp(1j*np.pi*((k*(2*idx+c))%(2*N))/N);return out
    A=np.random.default_rng(N).normal(size=(N,N))+1j*np.random.default_rng(10*N).normal(size=(N,N))
    A/=math.sqrt(np.vdot(A,A).real/N)
    for J0 in (2,3,5):
        coeff={l:F(J0-abs(l[0]),J0**2)*F(J0-abs(l[1]),J0**2) for l in product(range(-J0+1,J0),repeat=2)};assert sum(coeff.values())==1
        P=sum(float(w)*(W(*l)@A@W(*l).conj().T)for l,w in coeff.items());v=np.vdot(A,P)/N
        assert abs(v.imag)<1e-12 and v.real+1e-12>=abs(np.trace(A)/N)**2
        for (u,vv) in product(range(N),repeat=2):
            c=sum(float(w)*cmath.exp(2j*math.pi*(l[1]*u-l[0]*vv)/N)for l,w in coeff.items())
            f=lambda x:abs(sum(cmath.exp(2j*math.pi*j*x/N)for j in range(J0))/J0)**2
            assert abs(c-f(u)*f(vv))<2e-12 and c.real>-1e-12
            counts['fejer_positive']+=1
print('PASS independent finite tests',dict(counts), 'max numerical errors',dict(errors))
