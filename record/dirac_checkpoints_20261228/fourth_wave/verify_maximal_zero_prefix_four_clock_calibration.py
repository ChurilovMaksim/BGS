#!/usr/bin/env python3
"""BGS-TRACE-2021 finite checks: exact Newton against plateau and arithmetic
clock boundaries; independent Blaschke inversion and perturbed-matrix roots.
These passive fixtures are not experiments on the literal kicked propagator."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp, phase
from fractions import Fraction as F
from math import asin, ceil, pi
import numpy as np


class G(tuple):
    """Gaussian rationals with exact arithmetic, not floating complex."""
    def __new__(cls,re=0,im=0):
        return tuple.__new__(cls,(F(re),F(im)))
    def __add__(a,b):
        if not isinstance(b,G): b=G(b)
        return G(a[0]+b[0],a[1]+b[1])
    __radd__=__add__
    def __neg__(a): return G(-a[0],-a[1])
    def __sub__(a,b): return a+(-b)
    def __mul__(a,b):
        if not isinstance(b,G): b=G(b)
        return G(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    __rmul__=__mul__
    def bar(a): return G(a[0],-a[1])
    def sq(a): return a[0]*a[0]+a[1]*a[1]
    def comp(a): return complex(float(a[0]),float(a[1]))


def w(t): return 16*max(0,1-4*abs(t-F(3,2)))**2


def coeffs(d,a,lam,early=()):
    N=2*d+1
    co={0:G(1),d:-a,d+1:lam*a.bar(),N:-lam}
    for j,z in early:
        assert 0<j<d
        co[j]=z;co[N-j]=-lam*z.bar()
    return co


def newton(d,cs):
    N=2*d+1;K=7*N//4
    p=[G(0)]*(K+1)
    for k in range(1,K+1):
        p[k]=-k*cs.get(k,G())-sum((c*p[k-j] for j,c in cs.items() if 1<=j<k),G())
    return p


def F_n(N,u):
    # u=a^2
    sn=F(1,N)
    return 8*(1-6*sn)**2*(1+sn**2)*u**3+8*(1-2*sn)**2*(9+sn**2)*u*(1-u)**2


def exact_newton():
    tests=0
    for d in [4,5,7,10,20,24,41]:
        N=2*d+1
        for a in [G(),G(F(1,3)),G(F(1,5),F(1,6)),G(F(-2,7),F(1,9))]:
            for lam in [G(1),G(0,1),G(F(3,5),F(4,5))]:
                cs=coeffs(d,a,lam)
                p=newton(d,cs)
                assert p[d]==d*a and all(t==G() for t in p[1:d])
                m=[k for k in range(1,len(p)) if w(F(k,N))]
                assert all(k in range(3*d,3*d+4) or p[k]==G() for k in m)
                exact=sum((w(F(k,N))*p[k].sq()/N**2 for k in m),F(0))
                assert exact==F_n(N,a.sq())
                pred=[a*a*a*F(1,3),lam*a*(1-a.sq()),-lam*lam*a.bar()*(1-a.sq()),
                      -lam*lam*lam*a.bar()*a.bar()*a.bar()*F(1,3)]
                assert all(p[3*d+j]==(3*d+j)*z for j,z in enumerate(pred))
                tests+=1
        assert F_n(N,F(1,9))>F(8,3)>F_n(N,F(0))
    # Boundary mutant: at N=7 a fourth-order term intrudes at m=12.
    d=3;a=G(F(1,3));p=newton(d,coeffs(d,a,G(1)))
    assert w(F(12,7))>0 and p[12] != -4*a*a*a
    assert p[12]==-4*a*a*a+3*a*a*a*a
    return tests


def alpha_bracket(N):
    l,r=F(0),F(1,3)
    for _ in range(46):
        m=(l+r)/2
        if F_n(N,m*m)<F(8,3): l=m
        else: r=m
    assert F_n(N,l*l)<F(8,3)<=F_n(N,r*r)
    return l,r


def blas_roots(d,a,lam):
    N=2*d+1
    def H(t):
        return phase(lam)+N*t-2*phase(1-a*exp(1j*d*t))
    roots=[]
    # Restrict to half-open [0,2pi), pinning root 0 if necessary.
    k0=ceil(H(0)/(2*pi)-1e-12)
    for i in range(k0,k0+N):
        l,r=0.,2*pi
        for _ in range(60):
            m=(l+r)/2
            if H(m)<2*pi*i: l=m
            else: r=m
        roots.append((l+r)/2)
    return np.array(roots)


def numerical_controls():
    cnt=0
    for d in (4,5,9,20,36):
        N=2*d+1
        l,r=alpha_bracket(N)
        for ac,lam in [(complex(float((l+r)/2)),1+0j),(.15+.1j,.6+.8j)]:
            roots=blas_roots(d,ac,lam)
            z=np.exp(1j*roots)
            vals=1-ac*z**d+lam*ac.conjugate()*z**(d+1)-lam*z**N
            assert np.max(np.abs(vals))<1e-11
            gaps=np.diff(np.append(roots,roots[0]+2*pi))*N/(2*pi)
            a=abs(ac)
            assert np.min(gaps)>=(N*(1-a)/(N-a))-1e-11
            assert np.max(gaps)<=(N*(1+a)/(N+a))+1e-11
            if lam==1:
                assert np.min(gaps)>F(2,3) and np.max(gaps)<F(4,3)
            # Direct spectral powers, not the four-coefficient formula.
            v=sum(float(w(F(m,N)))*abs(np.exp(-1j*m*roots).sum()/N)**2
                  for m in range(1,7*N//4+1))
            sn=1./N
            ref=8*(1-6*sn)**2*(1+sn**2)*a**6+8*(1-2*sn)**2*(9+sn**2)*a**2*(1-a**2)**2
            assert abs(v-ref)<2e-10
            if lam==1: assert abs(v-8/3)<1e-10
            cnt+=1
    return cnt


def nearflat_controls():
    cases=0
    for d in (4,5,8,12,20):
        N=2*d+1
        for a in (G(F(1,7)),G(F(1,3))):
            lam=G(1);early=[(1,G(F(1,10000))),(d-1,G(F(-1,50000)))]
            base=coeffs(d,a,lam);true=coeffs(d,a,lam,early)
            eps=sum(abs(z[0]) for _,z in early)
            L=sum((2*F(1,3)+1)**j for j in range(4))
            assert 2*eps*L<=F(1,2)
            p0,p1=newton(d,base),newton(d,true)
            drift=sum((abs((p1[k]-p0[k])[0])/k for k in range(1,len(p0))),F(0))
            assert drift<=4*eps*L
            # Dense companion eigenvalues, independent from the sign-bracketing argument.
            rr=np.roots([true.get(i,G()).comp() for i in range(N,-1,-1)])
            assert np.max(abs(abs(rr)-1))<5e-10
            actual=(np.angle(rr)%(2*pi))*N/(2*pi)
            ref=blas_roots(d,a.comp(),1+0j)*N/(2*pi)
            cost=abs(((actual[:,None]-ref[None,:]+N/2)%N)-N/2)
            near=np.argmin(cost,axis=1)
            assert len(set(map(int,near)))==N
            bound=(1+1/3)*2*asin(float(2*eps/(1-F(1,3))))/(2*pi)
            assert np.max(np.min(cost,axis=1))<bound+1e-10
            cases+=1
    return cases


def main():
    print("PASS exact complex Newton/four-clock/weight fixtures:",exact_newton())
    print("PASS direct Blaschke phase inversion, microscopic gaps and numeric spectral sums:",numerical_controls())
    print("PASS exact near-flat truncated log plus independently diagonalized perturbed roots:",nearflat_controls())
    for N in (41,1681,41**3): alpha_bracket(N)
    print("PASS strict N=7 boundary mutant and rational 46-step root brackets at three tower levels")
    eps=F(1,10**9)
    assert 8*F(35,41)**2*F(9,10)**6>F(151,50)
    assert F(41,20)*(1+eps)<3 and sum(7**j for j in range(4))==400
    assert 49*(132*1600*eps+(1600*eps)**2)<F(1,50)
    assert F(1,10)-160*eps>F(9,100)
    for n in (41,43,83,1681,68921):
        for a in (F(9,10),F(1),F(4,3)):
            assert F_n(n,a*a)>F(151,50)
    print("PASS exact uniform 10^-9 secular budget and 15 all-class gap cutoff fixtures")
    print("Scope: true numerical spectral computations for nonnative fixtures, not a result about the fixed map.")


if __name__=="__main__":
    main()
