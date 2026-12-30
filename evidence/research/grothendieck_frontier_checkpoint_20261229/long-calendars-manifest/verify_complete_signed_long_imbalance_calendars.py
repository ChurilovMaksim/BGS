#!/usr/bin/env python3
"""Finite algebra and support checks; not verification of the dynamical limits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import json
from sympy import symbols, expand, I, conjugate, Rational, Poly

u,v,a2,b2,zp,zm,z2p,z2m=symbols('u v a2 b2 zp zm z2p z2m')
first=zp*u+zm*v
second=u*v+z2p*a2+z2m*b2
assert expand(second-first**2/2-((1-zp*zm)*u*v+z2p*a2-zp**2*u**2/2+z2m*b2-zm**2*v**2/2))==0
A,B,C,D,t=symbols('A B C D t')

def cut(f):
    p=Poly(expand(f),t)
    return expand(sum(c*t**m[0] for m,c in p.terms() if m[0]<=2))

def exp2(log):
    return cut(1+log+cut(log*log)/2)

def local(beta,d,marks):
    z1,z_1,z2,z_2=marks
    u=t*beta*(A**d-C**d); v=t*conjugate(beta)*(B**d-D**d)
    # exact rank-one Fredholm ratio coefficients through amplitude degree two.
    a=t**2*beta**2*A**d*(A**d-C**d)
    b=t**2*conjugate(beta)**2*B**d*(B**d-D**d)
    return cut(1+z1*u+z_1*v+u*v+z2*a+z_2*b),cut(1+u*v)

libs=[[3,4*I,5], [3,5*I,-4], [1,I,-1,-I], [5,-13*I,-12], [0,2,2*I]]
# First example intentionally fails signed square cancellation.
assert expand(sum(b*b for b in libs[0]))!=0
libs=libs[1:]
assert all(expand(sum(b*b for b in lib))==0 for lib in libs)
local_checks=0
for d in range(1,5):
    for lib in libs:
        full=marked=matched=1
        marks=(zp,zm,z2p,z2m)
        for beta in lib:
            x,g=local(beta,d,marks)
            q,_=local(beta,d,(1,1,1,1))
            full=cut(full*q); marked=cut(marked*x); matched=cut(matched*g)
        S=expand(sum(lib)); W=expand(sum(b*conjugate(b) for b in lib))
        Lp=t*S*(A**d-C**d); Lm=t*conjugate(S)*(B**d-D**d)
        R=t*t*W*(A**d-C**d)*(B**d-D**d)
        P=(zp-1)*Lp+(zm-1)*Lm+(1-zp*zm)*R
        P0=zp*Lp+zm*Lm-zp*zm*R
        assert cut(marked-cut(full*exp2(P)))==0
        assert cut(marked-cut(matched*exp2(P0)))==0
        assert not marked.has(z2p,z2m)
        local_checks+=3

# An explicit non-cancellation witness if the signed square input is discarded.
nonzero,_=local(1,2,(zp,zm,z2p,z2m))
assert nonzero.has(z2p,z2m)

# Exact source degree and triangular-calendar support on finite arrays, including seams.
checks=0
reflected=0
nonunit_discard=0
for n in range(3,36,2):
    cap=2*n
    for d in range(1,n):
        K=2*cap//d
        for k,l in product(range(cap//d+2),repeat=2):
            if k!=l:
                assert d*(k+l)>=d
                if abs(k-l)>cap//d:
                    assert max(d*k,d*l)>cap
                    nonunit_discard+=1
            if d*(k+l)<=2*cap:
                assert int(k!=l)<=K
            checks+=1
        for p in range(cap+1):
            for r in range(p+1):
                for s in (0,p//2,p):
                    if r+s<=n:
                        assert 0<=r*s<=n*n
                        checks+=1
                    if r+s<n:
                        out=p+n-r-s
                        assert out>p and 0<=n-s<=n and 0<=n-r<=n
                        assert 0<=(n-s)*(n-r)<=n*n
                        reflected+=1
print(json.dumps({'symbolic_signed_log_identity':1,'exact_grouped_quadratic_checks':local_checks,'noncancelling_square_adverse_control':1,'support_and_direct_checks':checks,'reflected_checks':reflected,'nonunit_above_degree_discard':nonunit_discard},sort_keys=True,indent=2))
