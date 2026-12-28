#!/usr/bin/env python3
"""Exact finite exterior Jacobi checks (integer Sturm and rational vectors).
Floating calculations are only proposals for exact witnesses or labelled
bounded-clock diagnostics; no native quantum tower is simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import math,json


def sturm(n,r,y):
    # y is a squared singular level.
    p,q=r.numerator,r.denominator;a,b=y.numerator,y.denominator
    off=p*p*q*q*b*b;lead=(p*p+q*q)*b-q*q*a;end=p*p*b-q*q*a
    prev,v=0,1;sgn=1;negative=0
    for j in range(n):
        diag=end if j+1==n else lead
        prev,v=v,diag*v-off*prev
        nz=(v>0)-(v<0)
        if nz:negative+=sgn!=nz;sgn=nz
    return negative,int(v==0)
def bracket(n,r):
    lo=(r-1)**2;hi=r*r
    assert sum(sturm(n,r,lo))==0 and sum(sturm(n,r,hi))>=1
    for _ in range(50):
        mid=(lo+hi)/2
        if sum(sturm(n,r,mid))>=1:hi=mid
        else:lo=mid
    return lo,hi
def cheb_values(y,n):
    P=[F(1),2*y]
    while len(P)<=n:P.append(2*y*P[-1]-P[-2])
    return P
def inv(r,x):
    th=2*math.asin(math.sqrt((x*x-(r-1)**2)/(4*r)))
    angle=math.atan2(r*math.sin(th),(1-r*r+x*x)/2)
    return angle/th,angle
def main():
    eigen=slopes=quads=crit=0
    for m in range(4,36):
        for d in [2,3,4]:
            # Rationalizing a trigonometric seed proposes a positive
            # vector; its exact rational eigen-recurrence and Sturm level
            # are then checked with no floating arithmetic.
            y=F(round(math.cos(math.pi/(m+d))*10**9),10**9)
            P=cheb_values(y,m)
            if min(P)<=0:continue
            r=P[m-1]/P[m];s=1/P[m]
            if not 1<=r<=4:continue
            u=[q/P[m-1] for q in P[:m]];B=sum(a*a for a in u)
            assert all(a>0 for a in u) and u[-1]==1
            assert sum((a-r*b)**2 for a,b in zip([F(0)]+u[:-1],u))==s*s*B
            assert sturm(m,r,s*s)==(0,1) and sum(sturm(m-1,r,s*s))==0
            assert r-1<s<=r and F(1,1000)*m**3*s**2<B<4*m**3*s**2
            eigen+=1
    # Uniform relative 1/m gap from r<=1 is false for exterior matrices;
    # exact rational Sturm brackets certify a true absolute lower instead.
    invalid_relative=False
    for r in [F(1),F(101,100),F(6,5),F(2),F(4),F(11,2)]:
        last=bracket(2,r)
        for m in range(2,44):
            cur=bracket(m+1,r)
            assert last[0]-cur[1]>F(1,1000*m**3)
            if r==2 and m>=25 and cur[0]>F(m,m+1)*last[1]:invalid_relative=True
            slopes+=1;last=cur
    assert invalid_relative
    for r in [F(6,5),F(4,3),F(3,2),F(2),F(4)]:
        for delta in [F(1,20),F(1,40),F(1,70),F(1,200)]:
            x=r-1+delta;t,angle=inv(float(r),float(x))
            if abs(t-round(t))<1e-8:continue
            n=math.ceil(t)
            assert (1-r*r+x*x)/2<0 and angle>math.pi/2
            assert sum(sturm(n,r,x*x))>=1 and (n==1 or sum(sturm(n-1,r,x*x))==0)
            quads+=1
    # Exact negative control: a contraction cannot have a singular value
    # below r-1. Finite shifts are even strictly above it.
    for r in [F(11,10),F(2),F(4)]:
        for m in range(1,41):
            assert sum(sturm(m,r,(r-1)**2))==0
            crit+=1
    diag=0;worst=0
    for r,b in [(1.2,2),(1.5,4),(2.,1.),(4.,2.)]:
        for L in [128,257,513,1024,2048]:
            x=r-1+b/L**2;t,_=inv(r,x);scaled=math.pi*math.sqrt(r/(2*(r-1)*b))
            worst=max(worst,abs(t-L*scaled));assert abs(t-L*scaled)<8;diag+=1
    for a,b in [(-1.,2.),(-1.,4.),(-2.,3.),(-3.,4.)]:
        y=math.sqrt(b*b-a*a);scaled=math.atan2(y,a)/y
        for L in [129,257,513,1024,2048]:
            r=math.exp(-a/L);x=b/L;t,angle=inv(r,x)
            worst=max(worst,abs(t-L*scaled));assert abs(t-L*scaled)<8
            assert angle>math.pi/2 and -a/L<r-1;diag+=1
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction for Sturm, parameterized eigenvectors, floor and absolute slope; explicitly floating crossover diagnostics","exterior_exact_jacobi_vectors":eigen,"certified_absolute_clock_drops":slopes,"certified_quadrant_II_hitting_lengths":quads,"finite_strict_floor_controls":crit,"interior_relative_gap_fails_outside":invalid_relative,"separate_floating_bounded_clock_diagnostics":diag,"largest_observed_absolute_clock_correction":round(worst,8),"native_tower_simulated":False},sort_keys=True))
if __name__=="__main__":main()
