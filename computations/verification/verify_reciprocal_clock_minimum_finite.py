"""Finite real-linear and determinant-clock checks for reciprocal near-minimizers.
Analytic convergence and the weak microscopic conclusion are not finite tests.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import pi, exp, sin, cos, log, sqrt
from random import Random
import cmath
import json


def main():
    rng=Random(20261229); algebra=0; clock_cases=0; point_cases=0; derivative=0
    max_clock_error=0.;max_projection_error=0.;max_derivative_error=0.
    for i in range(-9,10):
        for j in range(-9,10):
            a=Q(i,10);b=Q(j,10);det=1-a*a-b*b
            if det<=0: continue
            assert (1-a)*(1+a)-b*b==det
            assert -b*(1+a)+(1+a)*b==0
            for _ in range(10):
                x=Q(rng.randrange(-30,31),13);y=Q(rng.randrange(-30,31),11)
                u=(1-a)*x-b*y;v=-b*x+(1+a)*y
                assert (1+a)*u+b*v==det*x
                assert b*u+(1-a)*v==det*y
                algebra+=1
    for N in (3,5,7,9,15,41):
        for a in (.25,1.2,3.):
            r=exp(-a/N)
            roots=[cmath.exp(2j*pi*rng.random()) for _ in range(N)]
            top=1+0j;det=1+0j
            for z in roots:top*=(-r*z.conjugate());det*=z
            expected=top/((-r)**N)
            assert abs(expected-det.conjugate())<1e-12
            # The root clock matching the determinant: product of the N-th
            # roots of unity is +1 for odd N.
            rot=cmath.exp(1j*cmath.phase(det)/N)
            clock=[rot*cmath.exp(2j*pi*j/N) for j in range(N)]
            clock_det=1+0j
            for z in clock:clock_det*=z
            err=abs(det-clock_det);max_clock_error=max(max_clock_error,err);assert err<2e-12
            clock_cases+=1
            for _ in range(20):
                t=2*pi*rng.random();z=cmath.exp(1j*t)
                def q(rs,roots):
                    out=1+0j
                    for w in roots:out*=1-rs*w.conjugate()*z
                    return out
                value=q(r,roots);clock_value=q(r,clock)
                zeta=top*z**N;c=1-abs(top)**2
                err=abs(clock_value-(1+zeta));assert err<4e-12
                max_clock_error=max(max_clock_error,err)
                # Exact Hardy defect equation at a finite sampled boundary point.
                beta=z**N*value.conjugate()/value
                f=1/value;k=1-top*beta
                lhs=value-zeta*value.conjugate()-c
                rhs=-c*value*(f-k/c)
                error=abs(lhs-rhs);max_projection_error=max(max_projection_error,error)
                assert error<1e-7*max(1.,abs(value)),(N,a,error)
                assert abs(value-clock_value)<=abs(lhs)/(1-abs(top))+1e-8*max(1.,abs(value))
                point_cases+=1
                rs=r*exp(-.6/N)
                eps=1e-6
                analytical=sum(-((rs*w.conjugate()*z)/(1-rs*w.conjugate()*z)).real for w in roots)
                numerical=(log(abs(q(rs*exp(eps),roots)))-log(abs(q(rs*exp(-eps),roots))))/(2*eps)
                error=abs(analytical-numerical);max_derivative_error=max(max_derivative_error,error)
                assert error<1e-5
                derivative+=1
    print(json.dumps(dict(status='PASS',real_linear_exact=algebra,matching_clock_cases=clock_cases,
                          boundary_projection_identities=point_cases,radial_derivative_cases=derivative,
                          max_clock_error=max_clock_error,max_projection_error=max_projection_error,
                          max_derivative_error=max_derivative_error),sort_keys=True))

if __name__=='__main__':
    main()
