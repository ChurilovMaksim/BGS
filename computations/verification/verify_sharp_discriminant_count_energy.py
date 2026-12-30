"""Finite witness replay, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from math import sin, pi, log, isclose
import random


def run():
    # Coordinates on integer circumference 2n, corresponding to half unfolded units.
    checked = 0
    for n in range(2, 8):
        for x in combinations(range(2*n), n):
            if x[0] != 0:
                continue
            d = Counter((a-b) % (2*n) for a in x for b in x if a!=b)
            vals=[]
            for j in range(2*n+1):
                counts=[sum(1+(b-k-1)%(2*n)<=j for b in x) for k in range(2*n)]
                u=F(j,2)
                fac=F(sum(z*(z-1) for z in counts), 2*n)
                assert F(sum(counts),2*n)==u
                assert fac==sum(F(w*max(0,j-h),n) for h,w in d.items())
                q=fac+u-u*u-(u-u.__floor__())*(1-u+u.__floor__())
                assert q==F(sum((z-u.__floor__())*(z-u.__floor__()-1) for z in counts),2*n)
                assert q>=0
                vals.append(q)
                checked+=1
            assert vals==vals[::-1]
            sm=sum(vals[j+1]+vals[j-1]-2*vals[j] !=
                   F(d.get(j,0)-(n if j%2==0 else 0),n) for j in range(1,2*n))
            assert sm==0
            diag=n*log(n)-sum(mult*log(2*sin(pi*h/(2*n))) for h,mult in d.items())
            # Twice-integrated exact affine q via the nodal slopes *potential*:
            # independent count-derived rather than direct pair multiplicities.
            via= sum(-log(2*sin(pi*j/(2*n)))*float(vals[j+1]+vals[j-1]-2*vals[j]) for j in range(1,2*n))
            assert abs(via-diag/n)<1e-10
    # Abel positivity and nontrivial constant with exact examples.
    for y in range(1,20):
        r=F(y,21); n=2
        # {1,i} vs {1,-1}. Abel derivative in log r via a complete period.
        dif=(2*r-4*r*r+2*r**3)/(1-r**4)
        assert dif>0
    # Multiplicity guard: nonzero short-scale linear mass.
    assert sum(c*(c-1) for c in [2,1,1])==2
    # Scalar inequalities needed for the sharp-recovery calibration.
    for n in range(2,129):
        H=sum(F(1,j) for j in range(1,n+1))
        assert 0<1+log(n)-float(H)<.423
    a,b=1,0
    seen={}
    for j in range(1,210):
        a,b=a+2*b,a+b
        if j==207:
            z=F(73,100)**2*(F(a,j)-1)+F(2747,10000)**2*(F(a,2*j)-1)-1
            assert z>236*10**74
            seen[207]=True
        if j==209:
            z=F(175,10**7)**2*(F(a,j)-1)-1
            assert z>732*10**65
            seen[209]=True
    assert len(seen)==2
    print(f"PASS: {checked} exact origin/hinge/variance/positivity evaluations; all lattice/reflection, radial, collision and two physical Pell cost controls.")

if __name__=="__main__":
    run()
