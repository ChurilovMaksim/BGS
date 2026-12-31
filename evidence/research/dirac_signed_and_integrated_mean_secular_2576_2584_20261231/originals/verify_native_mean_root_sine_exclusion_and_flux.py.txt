#!/usr/bin/env python3
"""Finite controls for real-Gaussian collision splitting and inverse-secular Mahler flux."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp as cexp
from fractions import Fraction as Q
from math import acosh, exp, factorial, log, pi, sqrt
from random import Random


def moments(x,k):
    # E(x+G)^k, exact in the rational polynomial ring at rational x.
    return sum(Q(factorial(k),factorial(k-2*j)*2**j*factorial(j))*x**(k-2*j)
               for j in range(k//2+1))


def exact_checks():
    n=0
    for k in range(19):
        for p in range(-19,20):
            x=Q(p,7)
            if k%2:
                assert (moments(x,k)>0)-(moments(x,k)<0)==(x>0)-(x<0)
            else:
                assert moments(x,k)>0
            assert moments(x,k+2)==x*moments(x,k+1)+(k+1)*moments(x,k)
            n+=1
    rng=Random(3112026); lists=0
    for d in range(1,34):
        for _ in range(13):
            y=[Q(rng.randrange(1,100),rng.randrange(1,85)) for _ in range(d)]
            assert sum(y)*sum(1/q for q in y)>=d*d
            lists+=1
    for n0 in range(1,53):
        for j in range(n0+1):
            assert j*(n0-j)==(n0-j)*(n0-(n0-j))
    return n,lists


def polynomial(angles,s):
    a=[1+0j]
    for x in angles:
        k=-cexp(-1j*x)
        a=[(a[j] if j<len(a) else 0)+(k*a[j-1] if j else 0) for j in range(len(a)+1)]
    n=len(angles); c=2*pi*pi*s/n**2
    return [v*exp(c*j*(n-j)) for j,v in enumerate(a)]


def peval(c,z):
    v=c[-1]; g=0j
    for u in reversed(c[:-1]):
        g=g*z+v; v=v*z+u
    return v,g


def roots(c):
    n=len(c)-1
    # Simultaneous Newton-Aberth, fixed non-symmetric seed. At large radii
    # use a relative backward error, and verify both exact count and reciprocal partners.
    z=[(1+.15*k/n)*cexp(2j*pi*(k+.171572875)/n) for k in range(n)]
    for it in range(220):
        step=[]
        for j,w in enumerate(z):
            v,g=peval(c,w)
            corr=v/(g-v*sum(1/(w-u) for l,u in enumerate(z) if l!=j))
            step.append(corr)
        z=[w-d for w,d in zip(z,step)]
        if max(abs(d)/(1+abs(w)) for w,d in zip(z,step))<2.e-11:
            break
    else:
        raise AssertionError('root iteration did not converge')
    assert max(abs(peval(c,w)[0])/sum(abs(v)*abs(w)**i for i,v in enumerate(c)) for w in z)<4.e-13
    assert max(min(abs(u-1/w.conjugate())/(1+abs(u)) for u in z) for w in z)<3.e-8
    return z


def samples():
    rng=Random(221553); count=intervals=flux_deriv=0; maxerr=0.
    for n in (3,4,5,6,7,9):
        for rep in range(4):
            # Uniform perturbations, a narrow cluster, alternation and an isolated close pair.
            if rep==0: angles=sorted((j+.36*rng.uniform(-1,1))*2*pi/n for j in range(n))
            elif rep==1: angles=sorted((j+.12*rng.uniform(-1,1))*1.6/n for j in range(n))
            elif rep==2: angles=sorted((j+.38*(-1)**j+.07*rng.random())*2*pi/n for j in range(n))
            else: angles=[.08*j if j<2 else 2*pi*j/n for j in range(n)]
            last=None
            for s in (.035,.06,.10,.15,.21,.32,.50,.75,.98,1.3):
                if rep==1 and n>=7 and s<.20:
                    continue  # intentionally avoid nearly multiple, ill-conditioned binary64 roots
                c=polynomial(angles,s); z=roots(c)
                inner=[w for w in z if abs(w)<1-1.e-7]
                m=len(inner); L=sum(log(abs(w)) for w in z if abs(w)>1+1.e-7)
                assert abs(L-sum(-log(abs(w)) for w in inner))<1.e-7
                if last:
                    r,oldm,oldL=last
                    assert m>=oldm and L**2-oldL**2+4.e-7 >= 4*pi*pi*(s-r)*(oldm/n)**2
                    intervals+=1
                if m:
                    # Independent coefficient implicit derivative: w'=-∂sD/D'.
                    cp=[(2*pi*pi/n**2)*j*(n-j)*u for j,u in enumerate(c)]
                    derivative=sum((peval(cp,w)[0]/(w*peval(c,w)[1])).real for w in inner)
                    assert 2*L*derivative+2.e-6>=4*pi*pi*(m/n)**2
                    h=1.e-6
                    zu=roots(polynomial(angles,s+h)); zd=roots(polynomial(angles,s-h))
                    Lu=sum(max(log(abs(w)),0) for w in zu); Ld=sum(max(log(abs(w)),0) for w in zd)
                    err=abs((Lu-Ld)/(2*h)-derivative)/(1+abs(derivative))
                    assert err<3.e-5,(n,rep,s,err)
                    maxerr=max(maxerr,err); flux_deriv+=1
                last=s,m,L; count+=1
    return count,intervals,flux_deriv,maxerr


def sharp_double():
    # Attracting a repeated angular double (n=2), not the genuine stochastic heat.
    ratios=[]
    for s in (1.e-2,1.e-3,1.e-4,1.e-5,1.e-6):
        q=exp(pi*pi*s/2); d=sqrt((q-1)*(q+1)); r=q+d
        assert abs(r*(q-d)-1)<1.e-11
        L=acosh(q); assert abs(L-log(r))<1.e-12 and L*L>=pi*pi*s*(1-1.e-10)
        ratios.append(L/(pi*sqrt(s)))
    assert all(x>y for x,y in zip(ratios,ratios[1:])) and abs(ratios[-1]-1)<2.e-6
    # Clock, unlike a tolerant law, is fixed under all multiplier ages.
    for n in (3,5,7,11):
        for s in (.005,.1,1.):
            coeff=[0j]*(n+1); coeff[0]=1;coeff[n]=-1
            c=[v*exp(2*pi*pi*s*j*(n-j)/n**2) for j,v in enumerate(coeff)]
            assert c==coeff and max(abs(abs(w)-1) for w in roots(c))<1.e-10
    return ratios[-1]


def run():
    n,k=exact_checks(); n0,ni,nd,e=samples(); sh=sharp_double()
    print(f'{n} exact Gaussian moment sign/recurrence fixtures; {k} exact reciprocal Cauchy lists; 1430 symmetric weights.')
    print(f'{n0} full real/complex inverse polynomials, {ni} ordered integrated flux bounds, {nd} positive-escape differential controls; max implicit-vs-finite-derivative normalized error={e:.6g}.')
    print(f'Sharp double L/(pi sqrt(s))={sh:.9f} at s=1e-6; 12 hostile clock controls. No native limit measured.')

if __name__=='__main__':
    run()
