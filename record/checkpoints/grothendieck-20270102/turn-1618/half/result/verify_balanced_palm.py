from itertools import permutations, product, combinations
from fractions import Fraction
import math, json
counts=dict(gaps=0, prefix=0, hist=0, soft=0, likelihood=0)
for m in (2,3):
    allm=[tuple((i,p[i]) for i in range(m)) for p in permutations(range(m))]
    orders=[xs for xs in permutations(allm,m) if len(set(sum(xs,())))==m*m]
    for p in range(1,m+1):
        for prefix in set(x[:p] for x in orders):
            seq=Fraction(1); avail=set(allm)
            for x in prefix:
                seq/=len(avail); avail={y for y in avail if set(x).isdisjoint(y)}
            completed=Fraction(sum(x[:p]==prefix for x in orders),len(orders))
            # Integer power upper bound avoiding algebraic rounding (m=2,3 l,u known).
            envelope=math.prod(float(math.factorial(d))**(m/d)/(math.factorial(m)*(d/m)**m) for d in range(1,m+1))
            if float(completed/seq)>envelope+1e-10: raise ValueError('likelihood')
            counts['likelihood']+=1
    for blocks in orders:
        order=sum(blocks,()); L=m*m
        for k in range(1,L):
            for i in range(L):
                a=[order[(i+j)%L] for j in range(1,k+1)]
                if max(sum(z[s]==v for z in a) for s in (0,1) for v in range(m))>math.ceil(k/m)+1: raise ValueError('degree')
                counts['prefix']+=1
        for mask in range(1,1<<L):
            indices=[i for i in range(L) if (mask>>i)&1]
            gaps=[((indices[(i+1)%len(indices)]-j)%L or L) for i,j in enumerate(indices)]
            if sum(gaps)!=L: raise ValueError('sum')
            for K in range(1,L+1):
                for i,j in enumerate(indices):
                    total=sum(all(not(mask>>((j+r)%L)&1) for r in range(1,k+1)) for k in range(K))
                    if total!=min(gaps[i],K): raise ValueError('truncation')
                    counts['gaps']+=1
# exact conditional prefix no-contact law depends only on histograms
for m in (2,3,4):
    hist={}
    for x in product(range(3),repeat=m):
      for y in product(range(3),repeat=m):
       cx=tuple(x.count(i) for i in range(3)); cy=tuple(y.count(i) for i in range(3))
       for k in range(1,m+1):
        a=tuple(range(k)); # average over permutations of both shores
        # exact independence of order of x colors follows from averaging all subsets
        v=sum(all(x[ai]!=y[bi] or x[ai]==0 for ai,bi in zip(aa,bb)) for aa in combinations(range(m),k) for bb in permutations(range(m),k))
        key=(m,k,cx,cy)
        if key in hist and hist[key]!=v: raise ValueError('hist')
        hist[key]=v; counts['hist']+=1
# all possible Bernoulli sets exactly integrate anchored successor product
for vals in product((Fraction(0),Fraction(1,3),Fraction(1)),repeat=4):
 for K in range(1,5):
  for j in range(4):
   a=Fraction(0)
   for b in product((0,1),repeat=4):
    prob=math.prod(v if flag else 1-v for v,flag in zip(vals,b))
    a+=prob*b[j]*sum(all(not b[(j+r)%4] for r in range(1,k+1)) for k in range(K))
   b=vals[j]*sum(math.prod(1-vals[(j+r)%4] for r in range(1,k+1)) for k in range(K))
   if a!=b: raise ValueError('bernoulli')
   counts['soft']+=1
print(json.dumps(counts,sort_keys=True))
