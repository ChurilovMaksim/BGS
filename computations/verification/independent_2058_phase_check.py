#!/usr/bin/env python3
"""Independent exact vertical second-jet phase table for TRACE2058."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F

R={0:F(1),1:F(1,2),-1:F(1,2),6:F(-1,4),-6:F(-1,4),7:F(-1,2),-7:F(-1,2),8:F(-1,4),-8:F(-1,4)}
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,c):return a[0]*c,a[1]*c

def hcoef(h):return F(int(abs(h)==7),2)+R.get(h,F(0))/10,-(R.get(h-1,F(0))-R.get(h+1,F(0)))/200

def vcoef(n):return scale((F(-3,1000),F(-4,1000)),R.get(n,F(0))*(-1 if n%2 else 1))

def ratio(n):
    p=(F(0),F(0))
    for h in range(-9,10):p=add(p,scale(mul(hcoef(h),vcoef(n-h)),h))
    x,y=vcoef(n);return scale(mul(p,(x,-y)),1/(x*x+y*y))

if __name__=='__main__':
    assert ratio(0)==(0,F(1,400)) and ratio(1)==(F(-1,20),F(1,400)) and ratio(6)==(7,F(21,400))
    t=F(1,10**80)
    assert 6*t*F(20,400)-2*10**35*t*t>t/4
    assert 12*10**35*t*t<t/100
    # Six horizontal additions preserve the determinant in the bare label lattice.
    for n in range(6):
        a=(3,-4);b=(3*n-2,-4*n+3);assert a[0]*b[1]-a[1]*b[0]==1
    print('PASS exact second-jet ratios C0,C1,C6, literal tiny-coupling margins and six unimodular brackets')
