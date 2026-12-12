#!/usr/bin/env python3
"""Finite arithmetic guard for common-spacing completed-cap assembly."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import comb, factorial
from itertools import product
import json

def main():
    np=0
    for m,L in product(range(8,201),range(1,15)):
        R=2*(m//(4*L))
        assert 2*R*L<=m<2*(R+2)*L
        for s in range(2,R+1,2):
            p=Q(1)
            for j in range(1,2*s):
                p*=Q(m-2*s*L+j,m)
            assert 0<p<=1
            lhs=Q(m*m*factorial(2*s-1)*comb(m-2*s*L+2*s-1,2*s-1),2**s*factorial(s+1))
            rhs=m*p*Q(m*m,2)**s/factorial(s+1)
            assert lhs==rhs
            np+=1
    # Finite exact model of a normalized area chart with changing base.
    # This checks the algebraic pullback of horizontal log ratios and
    # oriented area density, not regularity or estimates for the actual map.
    nr=0
    for u,v,u0,c,t in product((Q(-1,5),Q(1,7),Q(1,5)),(Q(-1,8),Q(1,9),Q(1,6)),
                              (Q(-1,6),Q(0),Q(1,8)),(Q(4,5),Q(1),Q(6,5)),(Q(1,3),Q(2,3))):
        def rho(x,y):
            return 1+t*x*y+t*x*x*y*y
        def primitive_y(x,y):
            return y+t*x*y*y/2+t*x*x*y*y*y/3
        vprime=primitive_y(u0,v)/c
        uprime=c*(u-u0)
        assert vprime*v>=0 and uprime*(u-u0)>=0
        jac=c*(rho(u0,v)/c)
        rho_new=rho(u,v)/rho(u0,v)
        assert jac*rho_new==rho(u,v) and rho_new>0
        a,b=(u+u0)/2,u0
        assert (rho(a,v)/rho(u0,v))/(rho(b,v)/rho(u0,v))==rho(a,v)/rho(b,v)
        # Exact rectangle-minus-strip action, and normalized axes.
        cint=lambda x,y: x*y+t*x*x*y*y/4+t*x*x*x*y*y*y/9
        dx=u-u0
        p1=primitive_y(u0,v)
        area=(cint(u,v)-cint(u0,v))-dx*p1
        check=t*dx*dx*v*v/4+t*(dx*dx*dx/3+u0*dx*dx)*v*v*v/3
        assert area==check
        assert rho(0,v)==rho(u,0)==1
        nr+=1
    gamma=Q(4,5)
    delta=Q(7,16)
    z=1+Q(1,8)-(2+gamma)*delta
    assert z==-Q(1,10) and 1+2*z==Q(4,5) and z-Q(1,2)==-Q(3,5)
    zcrit=1+Q(1,8)-3*delta
    assert zcrit==-Q(3,16) and 1+2*zcrit==Q(5,8)
    assert Q(1,5)+(4+gamma)/6==1
    assert gamma*(1+gamma)>1 and gamma+2*gamma-2>0
    print(json.dumps({"exact_packing_checks":np,"rational_area_pullbacks":nr,"completed_scale":"4/5","completed_critical_scale":"5/8","largest_order_log_coefficient":"-3/5"},sort_keys=True))

if __name__=="__main__":
    main()
