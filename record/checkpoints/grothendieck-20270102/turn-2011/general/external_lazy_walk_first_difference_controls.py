from fractions import Fraction as Q
from math import comb, exp, sqrt
from collections import defaultdict
import json

# Exact lazy convolution coefficients with numerical positive exponential weights.
P={(0,0):Q(3,4),(1,0):Q(1,16),(-1,0):Q(1,16),(0,1):Q(1,16),(0,-1):Q(1,16)}
law={(0,0):Q(1)}
checks=0
worst=0.
L=48
for s in range(L+1):
 for j in (0,1):
  d=[0,0];d[j]=1
  support=set(law)|{(x+d[0],y+d[1]) for x,y in law}
  for c in (.25,1.,2.):
   eta=c/sqrt(L)
   val=sum(exp(eta*(abs(x)+abs(y)))*abs(float(law.get((x,y),0)-law.get((x-d[0],y-d[1]),0))) for x,y in support)
   worst=max(worst,val*sqrt(s+1))
   assert val <= 100/sqrt(s+1)
   checks+=1
 if s==L:break
 nxt=defaultdict(Q)
 for x,w in law.items():
  for y,v in P.items():nxt[x[0]+y[0],x[1]+y[1]]+=w*v
 law=nxt

# Exact central-binomial first-difference telescope at eta=0.
tel=0
for m in range(129):
 p={k:Q(comb(2*m,m+k),4**m) for k in range(-m,m+1)}
 assert sum(abs(p.get(k,0)-p.get(k-1,0)) for k in range(-m,m+2))==2*p[0]
 tel+=1
print(json.dumps(dict(weighted_walk_checks=checks,binomial_telescope_exact=tel,worst_scaled=round(worst,10)),sort_keys=True))
