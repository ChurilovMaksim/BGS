"""One fixed double pole: coupled backgrounds; rational Stieltjes recovery for actual sites."""
if not __debug__: raise RuntimeError("optimized mode prohibited")
from fractions import Fraction as Q
from collections import Counter
import itertools, math,json
import numpy as np
from scipy.special import roots_laguerre,comb
counts=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 counts[k]+=1
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def inv(x):
 d=x[0]**2+x[1]**2
 return x[0]/d,-x[1]/d
def add(x,y):return x[0]+y[0],x[1]+y[1]
def C(z):return complex(*map(float,z))
u,w=roots_laguerre(64)
for n in (1,2,3,5):
 xx=[Q(i*i-i,3)+Q(i,2) for i in range(n)]
 for a in (Q(1,2),Q(1),Q(3,2)):
  c=1/(2*a)**2
  # Positively and negatively correlated hidden multiplicity profiles on the same support.
  for i in range(n):
   for j in range(1,6):
    prof=[[1+(h*k+j)%9 for h in range(n)] for k in (0,1,2,5)]
    def AB(p):
     var=sum((p[h]/((2*a)**2+(xx[h]-xx[i])**2)**2 for h in range(n) if h!=i),Q(0))
     return c*p[i],p[i]*var/4
    ABs=list(map(AB,prof))
    for s,t in [(Q(0),Q(1,2)),(Q(1,4),Q(1,2)),(Q(-1,4),Q(1,3))]:
     rho=s*s+t*t
     phi=0j
     for A,B in ABs:
      val=C(inv((1+rho*B,-s*A)))
      # integrate the conditional Gaussian-azimuth transform independently over |G|² with its real damping absorbed in nodes
      d=float(1+rho*B);quad=np.dot(w,np.exp(1j*float(s*A)*u/d))/d
      ck(abs(quad-val)<3e-7,'real-Laurent-characteristic-quadrature')
      phi+=val/4
     ck(abs(phi)<=1+1e-12,'conditional-mixture-positive-definite-bound')
    for l in (Q(1,2),Q(1),Q(3)):
     P=lambda r:sum((1/(1+l*A+r*B) for A,B in ABs),Q())/len(ABs)
     P0=sum((1/(1+l*c*p[i]) for p in prof),Q())/len(prof)
     ck(P(1)<=P(Q(1,100))<=P0 and P(0)==P0,'imaginary-axis-nuisance-intercept')
     for deg in range(1,8):
      ql=Q(5,4);f=lambda A:1/(1+ql*A);Qx=lambda A:1/(1+A)
      for A,B in ABs:
       q=Qx(A);b=(1-ql)*(1-q)
       ck(f(A)==q*sum(b**k for k in range(deg))+q*b**deg/(1-b),'finite-geometric-weighted-moment-remainder')
# Same support and equal marginal mean need not give the same diagonal Stieltjes info, even before adding nuisance.
for m in range(2,32):
 for l in (Q(1,13),Q(1),Q(3)):
  ck((1/(1+l*(m-1))+1/(1+l*(m+1)))/2>1/(1+l*m),'conditional-mean-only-mutant')
# Identical conditional one-site marginals do not by themselves fix a joint decoration.
for j in range(2,20):
 ck(sum(x*y for x,y in [(1,1),(j,j)])!=sum(x*y for x,y in [(1,j),(j,1)]),'one-site-not-joint')
print(json.dumps(dict(sorted(counts.items())),indent=2))
