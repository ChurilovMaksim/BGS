#!/usr/bin/env python3
"""Native-theorem arithmetic controls, not a native tower simulation.
Exact rational Jacobi brackets/ground identities; double-scaling diagnostics
are explicitly separated floating cross-checks, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import math,json


def sturm(n,r,y):
    # y is a squared singular threshold. Scale each leading matrix by a
    # positive integer. Last pivot zero contributes a weak-count atom.
    p,q=r.numerator,r.denominator
    a,b=y.numerator,y.denominator
    off=p*p*q*q*b*b;lead=(p*p+q*q)*b-q*q*a;terminal=p*p*b-q*q*a
    prev,v=0,1;sgn=1;negative=0
    for j in range(n):
        diag=terminal if j+1==n else lead
        prev,v=v,diag*v-off*prev
        nz=(v>0)-(v<0)
        if nz:negative+=sgn!=nz;sgn=nz
    return negative,int(v==0)
def cheb_values(y,n):
    P=[F(1),2*y]
    while len(P)<=n:P.append(2*y*P[-1]-P[-2])
    return P
def bisection(n,r):
    # Bounds also at exponentially small eigenvalues (relative, not absolute).
    lo=r**(2*n)/(2*n*n);hi=r**(2*n)
    assert sum(sturm(n,r,lo))==0 and sum(sturm(n,r,hi))>=1
    for _ in range(50):
        mid=(lo+hi)/2
        if sum(sturm(n,r,mid))>=1:hi=mid
        else:lo=mid
    return lo,hi
def inverse_float(r,x):
    edge=1-r
    if abs(x-edge)<1e-16 and r<1:return r/(1-r)
    # Stable: 1-cos(theta)=(x²-(1-r)²)/(2r).
    if x>edge:
        th=2*math.asin(math.sqrt((x*x-edge*edge)/(4*r)))
        return math.atan2(r*math.sin(th),(1-r*r+x*x)/2)/th
    ga=2*math.asinh(math.sqrt((edge*edge-x*x)/(4*r)))
    return math.atanh(r*math.sinh(ga)/((1-r*r+x*x)/2))/ga
def robin(a,b):
    if not a:return math.pi/(2*b)
    if a==b:return 1/a
    if b>a:
        y=math.sqrt(b*b-a*a);return math.atan(y/a)/y
    y=math.sqrt(a*a-b*b);return math.atanh(y/a)/y
def main():
    cal=critical=brackets=hits=0
    for m in range(2,34):
        for y in [1-F(1,100*m*m),F(1),1+F(1,40*m*m),F(6,5)]:
            P=cheb_values(y,m)
            assert all(v>0 for v in P)
            r=P[m-1]/P[m];s=1/P[m]
            assert 0<r<=1
            u=[q/P[m-1] for q in P[:m]]
            assert u[-1]==1 and all(0<q<=1 for q in u)
            assert s*s==1+r*r-2*r*y
            assert P[-2]**2-P[-1]*P[-3]==1
            assert sum((a-r*b)**2 for a,b in zip([F(0)]+u[:-1],u))==s*s*sum(q*q for q in u)
            assert sturm(m,r,s*s)==(0,1) and sum(sturm(m-1,r,s*s))==0
            assert (r>F(m,m+1))==(y<1) and (r<F(m,m+1))==(y>1)
            if y==1:
                assert r==F(m,m+1) and s==F(1,m+1)
                critical+=1
            # At every calibrated equality the finite weak count is one,
            # while the strict one is zero; rounding down a noninteger
            # inverse threshold or omitting eigenvalue atoms is not correct.
            cal+=1
    for r in [F(1,10),F(1,2),F(4,5),F(7,8),F(19,20),F(99,100),F(1)]:
        last=bisection(1,r)
        for m in range(1,29):
            cur=bisection(m+1,r)
            assert cur[1]<=F(m,m+1)*last[0]
            brackets+=1;last=cur
    # Use a floating inverse only to propose the integer. Exact Sturm signs
    # certify the true hitting length, independently of the proposal.
    for r in [F(1,3),F(3,5),F(7,9),F(17,19),F(49,50),F(1)]:
        for x in [F(1,11),F(1,17),F(1,29),F(1,53)]:
            t=inverse_float(float(r),float(x))
            if abs(t-round(t))<1e-8:continue # equality handled exactly above
            n=math.ceil(t)
            assert sum(sturm(n,r,x*x))>=1 and (n==1 or sum(sturm(n-1,r,x*x))==0)
            hits+=1
    # As a separate diagnostic verify the bounded clock correction in
    # all asymptotic branches. It does not certify the limiting theorem.
    diags=0;worst=0
    for a,b in [(0,2),(1,3),(3,1),(2,2),(4,6),(4,2),(0.5,0.5)]:
        for L in [128,257,513,1024,2048,4096]:
            r=math.exp(-a/L);x=b/L
            diff=inverse_float(r,x)-L*robin(a,b)
            worst=max(worst,abs(diff));assert abs(diff)<3
            diags+=1
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction for Jacobi calibrations, Sturm and one-clock slope; double only for separately labeled crossover diagnostics/proposals","exact_rational_calibrations_including_atoms":cal,"exact_critical_equalities":critical,"certified_uniform_slope_pairs":brackets,"sturm_certified_inverse_clock_proposals":hits,"floating_robin_double_scaling_diagnostics":diags,"max_observed_abs_clock_correction":round(worst,9),"native_tower_simulated":False},sort_keys=True))
if __name__=="__main__":main()
