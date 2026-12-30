#!/usr/bin/env python3
"""Finite exact hinge, dual and lower-sum controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json
from itertools import product

def Hcanonical(t):
    if t<=Q(5,4): return 4-Q(8,3)*t
    if t>=Q(3,2): return Q(64,3)*(Q(7,4)-t)**4
    x=t-Q(5,4); y=Q(1,4)
    return 256*((y**4-x**4)/4-x*(y**3-x**3)/3+(Q(7,4)-t)*y**3/3-y**4/4)
L=Q(1); R=Q(7,4); h=(R-L)/4096
canonical_lower=sum(h*Hcanonical(L+(i+1)*h)*(L+i*h-1)/(L+i*h)**2 for i in range(4096))
assert canonical_lower>Q(191,5000)

# Exact min response and no isolated/seam pieces for nonzero numerator shifts at d>N.
hinge_checks=0
for n in range(3,52,2):
    for d in range(n+1,4*n+1):
        for m in range(1,4*n+1):
            value=sum((-1)**(e+E)*min(max(0,m-d),max(0,n-(e+E)*d)) for e,E in product((0,1),repeat=2))
            assert value==min(max(0,m-d),n)
            hinge_checks+=1

# Three rational piecewise-linear weights, including support longer than one,
# disconnected support, and a narrow plateau probe. Exact Simpson integration
# of quadratic products on the breakpoints of both w and the capped hinge.
class Weight:
    def __init__(self,vertices): self.v=[(Q(x),Q(y)) for x,y in vertices]
    def value(self,x):
        for (l,u),(r,v) in zip(self.v,self.v[1:]):
            if l<=x<=r: return (u*(r-x)+v*(x-l))/(r-l)
        return Q(0)
    def integ(self,phi,extra=()):
        lo=self.v[0][0]; hi=self.v[-1][0]
        pts=sorted({*(x for x,y in self.v),*(p for p in extra if lo<=p<=hi)})
        return sum((r-l)*(self.value(l)*phi(l)+4*self.value((l+r)/2)*phi((l+r)/2)+self.value(r)*phi(r))/6 for l,r in zip(pts,pts[1:]))
    def W(self):return self.integ(lambda t:Q(1))
    def TW(self):return self.integ(lambda t:t)
    def H(self,t):return self.integ(lambda u:min(max(0,u-t),1),[t,t+1])
    def qlower(self,F,n):
        lo=self.v[0][0]; hi=self.v[-1][0]; dx=(hi-lo)/n
        pts=sorted({*(lo+i*dx for i in range(n+1)),*(x for x,y in self.v)})
        return sum((r-l)*min(F*self.H(r)/r,l*min(self.value(l),self.value(r))) for l,r in zip(pts,pts[1:]))
weights=[Weight([('5/4',0),('3/2',2),('7/4',0)]), Weight([('11/10',0),(2,2),(4,1),(5,0)]), Weight([('3/2',0),(2,1),('5/2',0),(3,0),(4,2),(5,0)])]
qlower_checks=[]
for w in weights:
    assert w.TW()>w.W()>0
    qvals=[w.qlower(F,128) for F in (2,10,100,1000,10000)]
    assert all(x<=y for x,y in zip(qvals,qvals[1:]))
    assert qvals[-1]>w.W()
    qlower_checks.append({'W':float(w.W()),'TW':float(w.TW()),'Q_lower_at_10000':float(qvals[-1])})
print(json.dumps({'canonical_exact_lower_intervals':4096,'canonical_negative_mass_lower':float(canonical_lower),'cap_response_finite_checks':hinge_checks,'general_nonnegative_weight_examples':qlower_checks},indent=2,sort_keys=True))
