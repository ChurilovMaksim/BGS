from fractions import Fraction as Q
from collections import defaultdict
from itertools import product, combinations
from math import exp, comb, factorial
import json

# Ordinary Weyl alias parity: odd N, raw modular T periodic, W=(-1)^ab T.
aliases=0
for N in (3,5,7,9,13):
 for a,b in product(range(-(N//2),N//2+1),repeat=2):
  for u,v in product(range(-2,3),repeat=2):
   even=lambda x: (-1)**(x%2)
   s=even((a+N*u)*(b+N*v)-a*b)
   sm=even((-a-N*u)*(-b-N*v)-(-a)*(-b))
   assert s*sm==1
   assert s==even(a*v+b*u+u*v)
   aliases+=1

# Exact convolution probability of Fourier coefficients of F0.
step={(0,0):Q(3,4),(1,0):Q(1,16),(-1,0):Q(1,16),(0,1):Q(1,16),(0,-1):Q(1,16)}
law={(0,0):Q(1)}
power_checks=0
for j in range(1,41):
 nxt=defaultdict(Q)
 for x,w in law.items():
  for y,v in step.items(): nxt[x[0]+y[0],x[1]+y[1]]+=w*v
 law=nxt
 assert sum(law.values())==1
 assert all(law[x]==law[-x[0],-x[1]] for x in law)
 assert sum(w*x[0] for x,w in law.items())==0
 assert sum(w*x[0]**2 for x,w in law.items())==Q(j,8)
 for rho in (0.005,.02,.1,.3):
  actual=sum(float(w)*exp(rho*(abs(x[0])+abs(x[1]))) for x,w in law.items())
  bound=sum(sum(float(w)*exp(rho*(s*x[0]+t*x[1])) for x,w in step.items())**j
            for s,t in product((-1,1),repeat=2))
  assert actual <= bound + 1e-10
  power_checks+=1

# Subset tail product weights with genuinely inhomogeneous costs.
subset_checks=0
for n in range(1,15):
 bs=[Q((i*i+3*i+7)%17+1, 200) for i in range(n)]
 B=sum(bs)
 sums=[Q(0)]*(n+1)
 sums[0]=Q(1)
 for b in bs:
  for i in range(n,0,-1): sums[i]+=b*sums[i-1]
 for k in range(n+1):
  assert sums[k] <= B**k/factorial(k)
  assert float(sum(sums[k:])) <= exp(float(B))*float(B**k/factorial(k)) + 1e-12
  subset_checks+=1

print(json.dumps(dict(alias_pairs=aliases, symmetric_power_checks=power_checks,
                      heterogeneous_subset_tail_checks=subset_checks),sort_keys=True))
