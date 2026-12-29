"""Finite independent arithmetic controls; no native asymptotic/Lean promotion."""
from fractions import Fraction as F
from itertools import product
from math import prod,factorial,comb
from collections import Counter
import random

def need(b):
    if not b: raise ValueError('independent identity failed')
cnt=Counter()
# Dirichlet normalized monomial identity, recovered from telescoping simplex moment.
for N in range(2,25):
 for m in range(1,10):
  ratio=F(N**m,prod(N+j for j in range(m)))
  need(0<ratio<=1)
  need(1-ratio<=F(m*(m-1),2*N))
  cnt['dirichlet']+=1
# Exact uniform-origin integer-circle first intensity and deletion TV coupling.
rng=random.Random(20261229)
for N in range(3,22):
 for b in range(1,N):
  for _ in range(25):
   positions=[rng.randrange(N) for _ in range(N)]
   raw=[rng.randrange(0,100) for _ in range(N)]
   if sum(raw)==0: continue
   weights=[F(N*x,sum(raw)) for x in raw]
   hidden={i for i in range(N) if raw[i]%3==0}
   counts=[]; weighted=[]; lost=[]
   for x in range(N):
    active=[i for i,y in enumerate(positions) if (y-x)%N<b]
    counts.append(len(active)); weighted.append(sum(weights[i] for i in active)); lost.append(sum(i in hidden for i in active))
   need(sum(counts)==N*b and sum(weighted)==N*b)
   need(sum(lost)==len(hidden)*b)
   need(sum(x>0 for x in lost)<=len(hidden)*b)
   cnt['origin']+=1
# Relative trace-norm inequality on rational singular values (Cauchy).
for D in range(1,25):
 for _ in range(200):
  s=[F(rng.randrange(0,40),rng.randrange(1,15)) for _ in range(D)]
  need(sum(s)**2<=D*sum(x*x for x in s))
  cnt['trace_norm']+=1
# Exact singleton-table approximation. Each probability uses 2-6 date binary configurations.
for d in range(2,7):
 cfg=list(product((0,1), repeat=d))
 for _ in range(120):
  mass=[rng.randrange(0,100) for _ in cfg]; z=sum(mass)
  P={c:F(m,z) for c,m in zip(cfg,mass)}
  marginal=[sum(P[c] for c in cfg if c[i]) for i in range(d)]
  table={c:(1-sum(marginal) if sum(c)==0 else marginal[c.index(1)] if sum(c)==1 else 0) for c in cfg}
  fact=sum(P[c]*sum(c)*(sum(c)-1) for c in cfg)
  need(sum(table.values())==1)
  need(sum(abs(P[c]-table[c]) for c in cfg)<=2*fact)
  cnt['singleton']+=1
# Census collision identity and fixed-order Palm formula from enumerating ordered tuples.
for d in range(3,10):
 for N in range(2,10):
  for _ in range(50):
   z=[rng.randrange(N) for _ in range(d)]
   C=Counter(z); H=Counter(C[a] for a in range(N))
   need(sum(H.values())==N and sum(j*v for j,v in H.items())==d)
   for r in range(1,min(d,4)+1):
    # enumerate same-color subsets then order separately
    ordered=Counter()
    from itertools import combinations
    for idx in combinations(range(d),r):
     if len({z[i] for i in idx})==1: ordered[C[z[idx[0]]]-r]+=factorial(r)
    expected={j-r:prod(range(j-r+1,j+1))*v for j,v in H.items() if j>=r}
    need(dict(ordered)==expected)
    cnt['Palm']+=1
print('PASS independent finite controls',dict(cnt),'total',sum(cnt.values()))
