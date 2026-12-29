"""Exact finite derivative and saturation-edge controls independent of the author model."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json
C=Counter()
def ck(k,t):
 if not t:raise ArithmeticError(k)
 C[k]+=1
for n,k,P in ((30,5,50),(20,13,5),(100,7,300),(12,5,8)):
 for u in product((Q(-7),Q(-1,5),Q(1,2),Q(2),Q(10)),repeat=3):
  g=[1+t*t for t in u];S=sum(min(x,P) for x in g)
  dg=sum(x*t*t for x,t in zip(g,u) if x<P)
  df=sum(Q(1,4)*x*(1+3*t*t)**2 for x,t in zip(g,u) if x<P)
  ck('soft susceptibility single-site inverse Hessian',dg<=P*S)
  ck('odd cubic field inverse Hessian',df<=Q(9,4)*P**2*S)
  ck('centered cutoff Y derivative finite no n factor',Q(k,4*n*n*S)*2*dg/k<=Q(P,2*n*n))
for k in range(4,82,2):
 a=[Q(j,k**3) for j in range(k//2)]+[1-Q(j,k**3) for j in range(k//2)]
 S2=sum((x-y)**2 for i,x in enumerate(a) for y in a[i+1:]);S4=sum((x-y)**4 for i,x in enumerate(a) for y in a[i+1:]);v=sum(x*x for x in a)/k-(sum(a)/k)**2
 ck('exact chord quadratic collapse for distinct clustered witnesses',S2==k*k*v)
 ck('two-cluster quartic coefficient finite envelope',1-5*Q(1,k*k)<=4*S4/(k*k)<=1+Q(1,k*k))
print(json.dumps(dict(C),sort_keys=True))
