#!/usr/bin/env python3
"""Exact native bare-action coefficients and finite noncommuting/control replays.
No sampling of an eigenbasis is asserted to prove quantum ergodicity or microscopic limits.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction
from math import sqrt,pi
import numpy as np
import sympy as sp


def area_coefficients():
    z=sp.sqrt(2); ph=(-3+4*sp.I)/5; Q=sp.Rational; r={0:1,1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4)}
    g={}
    for a in range(-9,10):
        for b in (-1,0,1):
            v=(Q(int(abs(a)==7),2)+Q(1,10)*r.get(a,0)-Q(int(a==0),10)+(r.get(a-1,0)-r.get(a+1,0))/(200*sp.I) if not b else sp.sympify(r.get(a,0))*ph**(-b)/200)
            if v: g[a,b]=sp.simplify((-1 if (a*b)%2 else 1)*v)  # ordinary midpoint coefficient, not raw gamma
    assert len(g)==32 and g[9,0]==sp.I/800
    H={t:{u:sp.I*(u[0]+t*u[1]/z)*v for u,v in g.items()} for t in (1,-1)}
    def d(t): return sp.simplify(sum(v*sp.conjugate(v) for v in H[t].values()))
    def c(t,u): return sp.simplify(sum(v*sp.conjugate(H[u].get((3*a+2*b,4*a+3*b),0)) for (a,b),v in H[t].items()))
    assert d(-1)==d(1)==Q(1598289,80000)
    assert c(-1,-1)==c(1,1)==Q(-7,4000000)
    assert c(-1,1)==Q(-21,4000000)-7*z/2000000
    T=lambda u,t:(3*u[0]+2*t*u[1],4*t*u[0]+3*u[1]); overlaps=[]
    for n in range(1,41):
        matched=[]
        for u in g:
            v=u
            for _ in range(n): v=T(v,1)
            if v in g: matched.append((u,v))
        overlaps.append(matched)
    assert set(overlaps[0])=={((-1,1),(-1,-1)),((1,-1),(1,1))} and all(not row for row in overlaps[1:])
    h=3-2*z; targets=(Q(7,125000)+Q(29967903,250000)*z,Q(9989301,2000000)*z)
    for (bm,bp),target in zip(((2*z,2*z),(z-1,z+1)),targets):
        closed=sp.simplify((bm**2*(d(-1)+2*h*c(-1,-1))+bp**2*h**2*(d(1)+2*h*c(1,1)))/(1-h*h)+2*bm*bp*h*c(-1,1))
        assert sp.simplify(closed-target)==0
        # Independently sum every physical Fourier coefficient through +19/-20,
        # without replacing by the 2-lag formula or using a torus numerical grid.
        ff=defaultdict(complex)
        for (a,b),v in g.items():
            for sig,amp,grad in ((1,float(bm),a-b/sqrt(2)),(-1,float(bp),a+b/sqrt(2))):
                uv=(a,b)
                for l in range(21):
                    if (sig==1 and l<20) or (sig==-1 and l>0): ff[uv]+=2j*pi*amp*float(h)**l*grad*complex(v)
                    uv=T(uv,sig)
        variance=sum(abs(v)**2 for u,v in ff.items() if u!=(0,0)); exact=float(4*sp.pi**2*closed)
        assert abs(variance-exact)<2e-9 and abs(ff[9,0])>.029
        print('PASS native 32-mode, exact quadratic-field two-lag variance; numerical direct 40-date sum %.12f (difference %.2g)'%(exact,abs(variance-exact)))
    assert Fraction(5*(10**7+20000*3000*8**20),10**80)+Fraction(2000,5**20)<Fraction(1,10**10)
    assert Fraction(4000,10**10)<Fraction(5,10**7)
    print('PASS exact axis witness, lag-one inventory, 40-lag double check and rational finite-strength/tail margins (no floating subtraction of 10^-160 from one)')


def endpoint_test():
    la=3+2*sqrt(2); N=41; vp=np.array([1.,1/sqrt(2)]); vm=np.array([1.,-1/sqrt(2)])
    X=np.array([[0,1],[1,0]],complex); Z=np.diag([1.,-1.]); I=np.eye(2,dtype=complex)
    U=(I+1j*X)/sqrt(2)@np.diag(np.exp(1j*np.array([.8,-.4])))
    def B(theta):
        a,b=np.sin(2*pi*theta/N); w=.13*np.hypot(a,b)
        return (np.cos(w)*I+1j*.13*np.sinc(w/pi)*(a*X+b*Z))@U
    def prod(xs):
        M=I
        for x in xs:M=M@x
        return M
    worst=0.
    for m in range(8,28):
        k=m//2; bm,bp=(2*sqrt(2),2*sqrt(2)) if m%2==0 else (sqrt(2)-1,sqrt(2)+1)
        q=(la**k-la**(-k))/(4*sqrt(2)) if m%2==0 else la**(k+1)*(1-la**(-m))/(la-1)
        j=3; the=[]
        for l in range(m):
            t=j*(bm*la**(-l)*vm+bp*la**(l-m)*vp)/(1-la**(-m)); the.append(t)
            assert np.linalg.norm(t-j*(la**(l-k)*vp+la**(k-l)*vm)/(2*q))<8e-15
        K=50; L=prod(B(j*bm*la**(-l)*vm) for l in range(K))@np.linalg.matrix_power(U,-K)
        R=np.linalg.matrix_power(U,-K)@prod(B(j*bp*la**(-l)*vp) for l in range(K,0,-1))
        F=prod(B(t) for t in the); err=np.linalg.norm(F-L@np.linalg.matrix_power(U,m)@R,2)
        assert err<12*la**(-m/2)+3e-13; worst=max(worst,float(err*la**(m/2)))
    # The shifted triangular Fourier series, evaluated at several sub-Nyquist shifts.
    j=np.r_[np.arange(-50000,0),np.arange(1,50001)]; w=(-1.)**(j+1)*np.sinc(j/16)**2
    for u in (-2.4,-1.7,-.3,0,.25,1.8,2.4):
        assert abs(w@np.cos(j*u)-1)<2*256/(pi*pi*50000)
    print('PASS 20 genuinely noncommuting synthetic endpoint-ordering controls (max rescaled discrepancy %.3g), 7 shifted-triangle checks; no microscopic QE claim'%worst)


if __name__=='__main__':
    area_coefficients(); endpoint_test()
