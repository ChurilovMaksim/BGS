#!/usr/bin/env python3
"""Finite arithmetic and hostile-spectrum tests for mean secular heat, not numerical BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp as cexp
from fractions import Fraction as Q
from math import atan2, comb, cos, cosh, exp, factorial, fsum, pi, sin, sinh, tan
from random import Random


def heat(p, s):
    out = [Q(0)] * len(p)
    for k, v in enumerate(p):
        for j in range(k // 2 + 1):
            c = Q(factorial(k), factorial(k-2*j)*factorial(j))
            out[k-2*j] += v * c * (-s/2)**j
    return out


def jet(a, n, f):
    return sum(comb(n,k) * a**(n-k) * f[k] for k in range(n+1))


def finite_algebra():
    nrad = npoly = 0
    for n in range(1,63):
        for j in range(n+1):
            assert -j*(n+1-j) + j == -j*(n-j)
            assert 4*(-j*(n-j)) == (2*j-n)**2 - n*n
            assert abs(2*j-n) <= n and j*(n-j) == (n-j)*(n-(n-j))
            nrad += 1
    rnd=Random(310026)
    for d in range(16):
        for s in map(Q, ('0','1/13','3/5','5','11/4')):
            for t in map(Q, ('0','3/11','-1/2')):
                p=[Q(rnd.randint(-19,19),rnd.randint(1,7)) for _ in range(d+1)]
                f=heat(p,s)
                assert heat(f,-s)==p and heat(f,t)==heat(p,s+t)
                for L in (d,d-1):
                    if L<0:
                        continue
                    b=[factorial(k)*factorial(L-2*k)*p[L-2*k] for k in range(L//2+1)]
                    for n in range(len(b)):
                        assert jet(-s/2,n,b)==factorial(n)*factorial(L-2*n)*f[L-2*n]
                npoly+=1
    # The incorrect choice of heat sign splits a double root off the real axis.
    assert heat([0,0,Q(1)],Q(1))==[-1,0,1]
    assert heat([0,0,Q(1)],Q(-1))==[1,0,1]
    return nrad,npoly


def coeffs(angles):
    a=[1+0j]
    for x in angles:
        v=-cexp(-1j*x)
        a=[(a[j] if j<len(a) else 0)+(v*a[j-1] if j else 0) for j in range(len(a)+1)]
    return a


def value(angles,t,z):
    n=len(angles); a=coeffs(angles)
    # The product convention is real; constant (-i)^n e^{-i sum angles/2} cancels.
    c=(-1j)**n*cexp(-.5j*sum(angles))
    terms=[v*exp(t*(j-n/2)**2/(2*n))*cexp(1j*(j-n/2)*z)/c for j,v in enumerate(a)]
    return sum(terms)


def native_normalization_checks():
    count=0; mx=0
    rng=Random(1362)
    for n in range(1,11):
        ang=sorted((j+.18*rng.uniform(-1,1))*2*pi/n for j in range(n))
        a=coeffs(ang)
        for t in (0.,.01,.57,1.3):
            for z in (-.43,.21,1.34,2.95):
                w=exp(t/(2*n))*cexp(1j*z)
                raw=sum(v*exp(-t*j*(n+1-j)/(2*n))*w**j for j,v in enumerate(a))
                resc=cexp(-.5j*n*z)*exp(n*t/8)*raw/((-1j)**n*cexp(-.5j*sum(ang)))
                assert abs(resc-value(ang,t,z))<3.e-10
                assert abs(resc.imag)<3.e-10
                count+=1
        for k,x in enumerate(ang):
            # Implicit derivative using elementary Fourier derivative and exact product ratio.
            jv=[v*cexp(1j*(j-n/2)*x) for j,v in enumerate(a)]
            deriv=sum(1j*(j-n/2)*v for j,v in enumerate(jv))
            second=sum(-(j-n/2)**2*v for j,v in enumerate(jv))
            speed=second/(2*n*deriv)
            drift=sum(1/tan((x-y)/2) for l,y in enumerate(ang) if l!=k)/(2*n)
            mx=max(mx,abs(speed-drift))
            assert abs(speed-drift)<2.e-10
    # N=1 immediately refutes a unit-circle statement for the uncorrected full-U mean.
    assert abs(exp(.4/2)-1)>.2
    return count,mx


def solve_inc(f,x,y,iterations=51):
    for _ in range(iterations):
        m=(x+y)/2
        if f(m)>0:
            y=m
        else:
            x=m
    return (x+y)/2


def saddle_free(phi,a):
    # Single-tooth saddle, equivalently a repeated q-clock rescaled by q.
    def b(u):
        return solve_inc(lambda h: h-(a/2)*sinh(h)/(cosh(h)-cos(u)),1.e-6,1+a)
    def theta(u):
        h=b(u)
        return u+(a/2)*sin(u)/(cosh(h)-cos(u))
    u=solve_inc(lambda v: theta(v)-phi,-pi,2*pi+pi,40)
    h=b(u)
    angle=atan2(cos(u/2)*sinh(h/2), sin(u/2)*cosh(h/2))
    return 2*h/a, (u-phi)*h/a + angle


def repeated_clock(r,a):
    # For q teeth of multiplicity r, N=qr and t=a/q. In phi=q theta all
    # coefficients below and the free-saddle density are independent of q.
    coeff=[(-1)**k*comb(r,k)*exp(-a*k*(r-k)/(2*r)) for k in range((r+1)//2)]
    def real_val(x):
        return fsum(v*sin((k-r/2)*x) for k,v in enumerate(coeff))
    K=64*r
    xs=[0.]; old_x=.001*2*pi/K; old_val=real_val(old_x)
    for i in range(1,K):
        x=2*pi*i/K; val=real_val(x)
        if old_val*val<0:
            sg=1 if old_val<0 else -1
            xs.append(solve_inc(lambda u: sg*real_val(u),old_x,x))
        old_x=x; old_val=val
    assert len(xs)==r, (r,a,len(xs))
    xs+=[2*pi]
    errs=[]; local=[]
    saddles=[saddle_free(x,a) for x in xs]
    ds,phases=zip(*saddles)
    for j in range(r):
        x,y=xs[j:j+2]
        # Exact primitive: imaginary action derivative is -d/2 (no quadrature).
        errs.append(abs(r*(phases[j]-phases[j+1])/pi-1))
        local.append(abs(r*(y-x)*ds[j]/(2*pi)-1))
    return max(errs),max(local),min(ds),max(ds)


def run():
    nrad,npoly=finite_algebra(); nr,mx=native_normalization_checks()
    print(f'{nrad} exact exterior/centering checks; {npoly} exact polynomial semigroup/inverse fixtures; {nr} radial determinant samples; cotangent drift max error={mx:.3g}')
    for a in (4.5,6.):
        prev=None
        for r in (9,17,31,49,65,81):
            er,el,lo,hi=repeated_clock(r,a)
            sqrt_r=r**.5
            assert 0<lo<1<hi and er*sqrt_r < 2.4 and el*sqrt_r < 2.6, (r,a,er,el,lo,hi)
            if prev is not None:
                assert el < prev[1],(r,a,prev,er,el)
                if a==6.:
                    assert er < prev[0]
            prev=er,el
            print(f'critical repeated-clock control a={a:g} r={r:2d} all={r} integral-gap err={er:.6g}, point-gap err={el:.6g}, density=[{lo:.5f},{hi:.5f}]')
    print('PASS: finite normalization, exact inverse, ODE sign, individual-gap and hostile pressure controls; not native BGS numerics.')

if __name__=='__main__':
    run()
