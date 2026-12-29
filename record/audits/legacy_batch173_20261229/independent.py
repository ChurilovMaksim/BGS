"""Independent finite checks for projection loss and passive spectral obstructions."""
from fractions import Fraction as F
from math import factorial,comb
from collections import Counter
from itertools import product
import random
def need(b):
 if not b: raise ValueError('control failed')
c=Counter()
# Rational orthogonal rank-one projections; common starting unit vector e1.
def direction(t):
 return [(1-t*t)/(1+t*t),2*t/(1+t*t)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
ts=[F(a,b) for a in range(-8,9) for b in range(1,10)]
for a,b in product(ts,repeat=2):
 x=direction(a); y=direction(b)
 va=x[0]**2; vb=y[0]**2; end=va*dot(x,y)**2
 need(3*end<=1+va+vb)
 need(1-va+1-vb<=3*(1-end))
 c['projection']+=1
# Fix parity mixture; finite binomial thinning exactly.
for m in range(2,24):
 even=[F(comb(m,j),2**(m-1)) if j%2==0 else F(0) for j in range(m+1)]
 odd=[F(comb(m,j),2**(m-1)) if j%2 else F(0) for j in range(m+1)]
 need(sum(even)==sum(odd)==1)
 need(sum(j*x for j,x in enumerate(even))==sum(j*x for j,x in enumerate(odd))==F(m,2))
 for p in [F(1,9),F(1,2),F(2,3),F(9,10)]:
  diff=[F(2,m)*(even[j]-odd[j]) for j in range(m+1)]
  thin=[sum(diff[j]*comb(j,k)*p**k*(1-p)**(j-k) for j in range(k,m+1)) for k in range(m+1)]
  need(all(thin[k]==p**m*diff[k] for k in range(m+1)))
  need(sum(abs(x) for x in thin)/2==2*p**m/m)
  c['thinning']+=1
# independently evaluate certified root bracket using rational Machin with longer sums,
# Taylor with rigorous next-term error after reduction to bounded real argument.
def arctan_bounds(q):
 s=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(18)),F(0))
 return s,s+F(1,37*q**37)
l5,h5=arctan_bounds(5); l239,h239=arctan_bounds(239)
lo,hi=16*l5-4*h239,16*h5-4*l239
def s_bounds(r):
 # center by exact symmetries; square makes sign irrelevant.
 r=abs(r)%1; r=min(r,1-r)
 mid=r*(lo+hi)/2
 s=sum(((-1)**j*mid**(2*j+1)/factorial(2*j+1) for j in range(15)),F(0))
 err=abs(mid)**31/factorial(31)+r*(hi-lo)/2
 return max(F(0),s-err),s+err
def plateau(a):
 low=F(0); high=F(0)
 for ell in range(52,72):
  w=16*(1-4*abs(F(ell,41)-F(3,2)))**2
  l,u=s_bounds(ell*a); L,U=s_bounds(F(ell,41)*a)
  need(L>0)
  low+=w*l*l/(41*U)**2; high+=w*u*u/(41*L)**2
  c['bracket']+=1
 return low, high
left,right=F(14157,10**6),F(14158,10**6)
vL=plateau(left);vR=plateau(right)
need(vL[0]>F(8,3)>vR[1])
need(F(40,41)*(1-right)>F(96,100))
print('Certified V(left) lower, V(right) upper:',float(vL[0]),float(vR[1]))
# Exact circle-gap identity and Laurent coefficient mass/symmetry.
for a in [F(1,2),F(1,16),left,right,F(1)]:
 gap=[a]*40+[41-40*a]
 need(sum(gap)==41 and sum(max(F(0),g-1) for g in gap)/41==F(40,41)*(1-a))
 c['void']+=1
coef=Counter()
for ell in range(52,72):
 w=16*(1-4*abs(F(ell,41)-F(3,2)))**2
 for i,j in product(range(41),repeat=2): coef[ell*(i-j)]+=w/F(41*41)
need(sum(coef.values())==F(183360,1681))
need(all(v==coef[-m] for m,v in coef.items()))
c['Laurent']=len(coef)
print('PASS independent exact controls',dict(c),'total',sum(c.values()))
