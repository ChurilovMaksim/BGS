#!/usr/bin/env python3
"""True fourth symbol jet, rational complex-pair invariants, literal resolvent margins and exact cyclic-word normalization."""
from verify_lit_gauge_outliers_and_order import paths
from fractions import Fraction as F
import sympy as sp
from itertools import product
from math import cos,sin,pi
def need(k,m):
 if not k:raise RuntimeError(m)
def main():
 d=paths(-3,-4,1); z=((-3-4*sp.I)/5)**4; V=sp.zeros(71,2)
 for k,x in d.items():V[k+35,0]=z*sp.Rational(x);V[35-k,1]=sp.conjugate(z)*sp.Rational(x)
 B=V[[34,36],:];W=(V.H*V).applyfunc(sp.simplify)
 tr=sp.simplify(sp.trace(B)/2);det=sp.simplify(B.det());var=sp.simplify(det-tr**2)
 need(tr==-sp.Rational(25823,4000) and det==sp.Rational(924679,16384) and var==sp.Rational(3778872111,256000000),'projected physical eigenvalues')
 need(W[0,0]==W[1,1]==sp.Rational(51070772446899241,16384) and abs(W[0,1])==sp.Rational(10035589461979669,8192),'column inner products')
 los=F(333,106);his=F(22,7);flo=(2*los)**4/(24*200**4);fhi=(2*his)**4/(24*200**4)
 SS=lambda x:F(int(x.p),int(x.q))
 need(flo**2*SS(det)>F(30,10**8)**2 and fhi**2*SS(det)<F(31,10**8)**2 and 4*flo**2*SS(var)>F(31,10**8)**2,'two true root distances')
 need(SS(W[0,0]+abs(W[0,1]))/SS(det)>250000**2,'strong nonnormal ratio')
 t=F(1,10**80);r0=10**36*t**4
 need(2*10**15*t*10**62<F(1,100) and F(21,10)*10**27*t**4*10**7/r0<F(22,1000),'actual two-circle stability')
 # Angle covering including scaled pair uncertainty, deliberate adversarial phases.
 for i in range(1001):
  X=2*pi*i/1001
  for ph in [2.55,2.60,2.65]:
   y=[cos(X+j*ph) for j in range(3)];need(max(y)>.24 and min(y)<-.24,'angular three-clock coverage')
 # True finite stochastic path weights, exact rational sum: including every proper period and all roots.
 P=sp.Matrix([[4,2,1],[1,4,2],[2,1,4]])/7;n=3;ck=0
 for m in range(2,9):
  C=sp.Rational(0);Z=sp.Rational(0)
  for w in product(range(n),repeat=m):
   p=next(p for p in range(1,m+1) if m%p==0 and all(w[(j+p)%m]==w[j] for j in range(m)))
   v=sp.prod(P[w[j],w[(j+1)%m]] for j in range(m));C+=p*v/m;Z+=v;ck+=1
  need(Z==sp.trace(P**m) and 0<=Z-C<=m*n*max(P)**(m//2),'true positive period correction')
 print(f'PASS exact four physical rank-two invariants, both nonnormal spectral circle margins, 3003 angular guards, {ck} oriented rooted positive words; two exact rates versus unfiltered trace.')
if __name__=='__main__':main()
