"""Finite arithmetic and numerical controls for reciprocal-energy count discrepancy.
This verifies normalizations, the pointwise real/imaginary derivative identity,
Cauchy periodization, and finite variance controls; not the Hardy/Herglotz or
weak Sine-two asymptotic theorems themselves.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import cos, exp, log, pi, sin, sqrt
import cmath
import json
from random import Random


def main():
    radial=0; rational=0; sector=0
    for N in range(3,62,2):
        for m in range(101):
            assert Q(4,N+2*m)**2 / 4 == 1/(Q(N,2)+m)**2
            radial+=1
    for d in range(1,21):
        for j in range(1,d):
            r=Q(j,d)
            for k in range(-9,10):
                t=Q(k,5); c=(1-t*t)/(1+t*t); s=2*t/(1+t*t)
                assert c*c+s*s==1
                den=1-2*r*c+r*r
                assert den>0
                re=(r*c-r*r)/den
                poisson=(1-r*r)/den
                assert 1+2*re==poisson
                assert -re==(1-poisson)/2
                rational+=1
    for p in range(-12,13):
        for q in range(-12,13):
            x=Q(p,7);y=Q(q,9)
            if x*x-y*y>=0:
                assert x*x+y*y<=2*x*x
                sector+=1
    positive_two_cauchy=0
    for a0 in range(1,16):
        a=Q(a0,7)
        for t0 in range(101):
            t=Q(t0,13)
            two=4*a/(a*a+t)-4*a/(4*a*a+t)
            exact=12*a*a*a/((a*a+t)*(4*a*a+t))
            assert two==exact and exact>0
            positive_two_cauchy+=1
    rng=Random(20261229); derivative=0; periodization=0; shell=0
    max_derivative=0.; max_periodization=0.
    for N in (3,5,11,41):
        y=sorted(rng.random()*N for _ in range(N))
        assert len(set(y))==N
        for a in (.17,1.,2.5):
            r=exp(-a/N)
            def phase(x):
                return sum(cmath.log(1-r*cmath.exp(2j*pi*(x-v)/N)).imag for v in y)
            def poisson_density(x):
                return sum((1-r*r)/(1-2*r*cos(2*pi*(x-v)/N)+r*r) for v in y)/N
            def cauchy(t): return 2*a/(a*a+4*pi*pi*t*t)
            for _ in range(5):
                x=N*rng.random()
                u=poisson_density(x)
                derivative_value=(phase(x+1e-6)-phase(x-1e-6))/2e-6
                err=abs(derivative_value-pi*(1-u))
                assert err<1e-6
                max_derivative=max(max_derivative,err); derivative+=1
                # The exact expression is an infinite periodization; compare
                # a symmetric finite cutoff with an explicit positive tail.
                K=1500
                t=[(x-v+N/2)%N-N/2 for v in y]
                finite=sum(cauchy(v+k*N) for v in t for k in range(-K,K+1))
                tail_bound=a/(pi*pi*N*(K-.5))
                error=u-finite
                assert -1e-9<error<tail_bound+1e-9
                max_periodization=max(max_periodization,abs(error)); periodization+=1
            for L in (.25,1,3,20,90):
                for j in range(1,100):
                    xi=10**(-4+j/20)
                    ahat=abs(sin(pi*L*xi)/(pi*xi))
                    actual=abs(1-exp(-a*xi))*ahat
                    assert actual<=min(a/pi,1/(pi*xi))+1e-13
                    shell+=1
    # Midpoint quadrature over ordinary unit cells, plus a bounded tail.
    # This is only an independent finite check of the coefficient of log L.
    variances=[]
    def sinc2(x): return (sin(pi*x)/(pi*x))**2 if x else 1.
    for L in (8,16,32,64,128,256):
        step=1/32
        inner=sum(2*(j+.5)*step*sinc2((j+.5)*step)*step for j in range(32*L))
        tail=sum(2*L*sinc2((j+.5)*step)*step for j in range(32*L,32*8*L))
        # True omitted tail is 0..1/(4*pi²), independent of L.
        variance=inner+tail
        assert abs(variance-log(L)/pi**2)<1.
        variances.append((L,variance))
    assert all(variances[i][1]<variances[i+1][1] for i in range(len(variances)-1))
    print(json.dumps(dict(status='PASS',radial_normalizations=radial,rational_poisson=rational,
                          square_root_sector=sector,two_cauchy_positive=positive_two_cauchy,phase_derivatives=derivative,cauchy_periodization=periodization,
                          smoothing_fourier_bounds=shell,max_derivative_error=max_derivative,
                          max_cauchy_tail_error=max_periodization,variance_quadratures=variances),sort_keys=True))

if __name__=='__main__':
    main()
