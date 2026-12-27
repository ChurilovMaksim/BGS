if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from collections import Counter,defaultdict
from itertools import product,permutations
from math import factorial,prod
from fractions import Fraction
for p in (3,5):
 n=p*p; vec=list(product(range(p),repeat=2))
 for A in (((0,1),(-1,0)),((1,1),(0,1))):
  for L in range(2,5 if p==3 else 4):
   for lengths in ([(L,)] if L<4 else [(4,),(2,2),(1,3)]):
    if A[0][0]==0 and min(lengths)<3:continue
    sig=[]; k=0
    for l in lengths:sig.extend(list(range(k+1,k+l))+[k]);k+=l
    def phase(x,s):
     return sum(sum(vec[x[i]][a]*A[a][b]*vec[x[s[i]]][b] for a in range(2) for b in range(2)) for i in range(L))%p
    coeff=defaultdict(Counter); words=list(product(range(n),repeat=L))
    for x in words:coeff[tuple(sorted(x))][phase(x,sig)]+=1
    gd=Counter(); d=Counter(); w=Counter()
    for key,co in coeff.items():
     occ=Counter(key); f=prod(factorial(v) for v in occ.values()); c=sum(v*(v-1)//2 for v in occ.values())
     for a,u in co.items():
      for b,v in co.items():
       d[(a-b)%p]+=u*v;gd[(a-b)%p]+=u*v*f;w[(a-b)%p]+=u*v*f*c
    def canon(c):return tuple(c[r]-c[p-1] for r in range(p-1))
    # exact Wick permutation replay, not rank surrogate
    g2=Counter();w2=Counter()
    for perm in permutations(range(L)):
     tau=[0]*L
     for j in range(L):tau[perm[j]]=perm[sig[j]]
     for x in words:
      e=(phase(x,sig)-phase(x,tau))%p;g2[e]+=1
      w2[e]+=sum(x[i]==x[j] for i in range(L) for j in range(i))
    assert canon(gd)==canon(g2) and canon(w)==canon(w2)
    print(p,A,lengths,'words',len(words),'D/G/W cyclotomic',canon(d),canon(gd),canon(w))
