#!/usr/bin/env python3
"""Independent exact two-body product error and Bell identities; finite kernel only."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

def require(c,s):
 if not c:raise ArithmeticError(s)
rng=Random(61193);cases=0;bell=0;negative=0
for NX,NY in ((2,2),(4,7),(9,3)):
 for trial in range(120):
  x=[Q(rng.randrange(-9,10),11) for _ in range(NX)];y=[Q(rng.randrange(-9,10),13) for _ in range(NY)]
  a=[Q(rng.randrange(-9,10),100) for _ in range(NX)];b=[Q(rng.randrange(-9,10),100) for _ in range(NY)]
  g=[[Q(rng.randrange(-9,10),9) for j in range(NY)] for i in range(NX)]
  S=lambda xa,ya:sum(xa[i]*ya[j]*g[i][j] for i,j in product(range(NX),range(NY)))
  xx=[x[i]*a[i] for i in range(NX)];yy=[y[j]*b[j] for j in range(NY)]
  marked=S([u+v for u,v in zip(x,xx)],[u+v for u,v in zip(y,yy)])
  horizontal=S(xx,y);vertical=S(x,yy);cross=S(xx,yy);plain=S(x,y)
  require(marked==plain+horizontal+vertical+cross,'exact product vertical determinant error expansion')
  sy=max(abs(sum(y[j]*g[i][j] for j in range(NY))) for i in range(NX));sx=max(abs(sum(x[i]*g[i][j] for i in range(NX))) for j in range(NY))
  require(abs(horizontal)<=sum(map(abs,xx))*sy and abs(vertical)<=sum(map(abs,yy))*sx,'single error via signed slice first')
  require(abs(cross)<=sum(map(abs,xx))*sum(map(abs,yy)),'double error can use both absolute masses');cases+=1
# Rational real orthogonal Householder witnesses on vectorized identity, all sizes; diagonal masks ≤1 retaining diagonal.
for n in range(2,12):
 for _ in range(30):
  u=[Q(rng.randrange(-8,9),9) for i in range(n)];den=sum(z*z for z in u)
  if den==0:continue
  U=[[Q(i==j)-2*u[i]*u[j]/den for j in range(n)] for i in range(n)]
  require(all(sum(U[i][k]*U[j][k] for k in range(n))==Q(i==j) for i,j in product(range(n),repeat=2)),'rational orthogonal')
  for i,j in product(range(n),repeat=2):
   g=Q(1) if i==j else Q(rng.randrange(9),8)
   z=g*sum(U[i][k]*U[j][k] for k in range(n))
   require(z==Q(i==j),'actual tensor linear algebra Bell identity')
   bell+=1
# Direct scalar illustration that applying one vertical factor to two entropies need not decay.
require(Q(1,5)*Q(58,10)>1 and Q(1,25)*Q(58,10)<1,'single vs double raw mass threshold');negative+=1
print(json.dumps({'status':'PASS','signed_slice_expansions':cases,'Bell_coordinate_cases':bell,'negative_controls':negative,'scope':'finite arithmetic, not actual analytic FUP'},sort_keys=True))
