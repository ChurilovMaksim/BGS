from itertools import product, combinations, permutations
from fractions import Fraction as F
import math,sys,random
rng=random.Random(19271928)
count=0
def check(ok):
 global count
 if not ok:raise ArithmeticError(f'control {count} failed')
 count+=1

def perm(cycles):
 n=sum(cycles);p=list(range(n));rev=p.copy();j=0
 for k in cycles:
  for i in range(k):p[j+i]=j+(i+1)%k;rev[j+i]=j+(-i)%k
  j+=k
 return p,rev
for cycles in [(2,),(3,),(4,),(2,2),(5,),(2,3),(6,),(2,4),(3,3),(2,2,2)]:
 p,s=perm(cycles);r=len(p);inv=[p.index(i) for i in range(r)]
 for a in range(r):check(s[p[s[a]]]==inv[a])
 forbidden={tuple(sorted((a,inv[a]))) for a in range(r)}
 allowed=[e for e in combinations(range(r),2) if e not in forbidden]
 check(len(forbidden)==r-cycles.count(2))
 check(len(allowed)==r*(r-1)//2-r+cycles.count(2))
 for N in range(2,min(7, r+2)+1):
  same=[dict() for a in range(r)];tot=0;counts=[0]*len(allowed);intersect=0
  for x in product(range(N),repeat=r):
   if any(x[a]==x[inv[a]] for a in range(r)):continue
   tot+=1
   new=tuple(x[inv[s[a]]] for a in range(r))
   for a in range(r):check(new[inv[a]]==x[s[a]])
   check(all(new[a]!=new[inv[a]] for a in range(r)))
   # Trace-out injectivity and uniform ordered endpoint marginal.
   for a in range(r):
    key=(x[a],x[inv[a]])
    same[a][key]=same[a].get(key,0)+1
   hits=[x[a]==x[b] for a,b in allowed]
   for j,b in enumerate(hits):counts[j]+=b
   intersect+=sum(hits)>=2
  if tot:
   for marginal in same:
    check(len(marginal)==N*(N-1))
    check(len(set(marginal.values()))==1)
   for n in counts:
    check(n<=N**(r-1))
   check(intersect<=math.comb(len(allowed),2)*N**(r-2))
# exact independent uniform exterior pair counting and collision type overlaps
for q in range(1,4):
 r=2*q
 for N in range(max(2,r),8):
  C=0;types=[(a,b) for a,b in combinations(range(r),2) if a//2!=b//2]
  cnt=[0]*len(types)
  for x in product(range(N),repeat=r):
   if any(x[a]==x[a+1] for a in range(0,r,2)):continue
   hits=[x[a]==x[b] for a,b in types]
   for j,b in enumerate(hits):cnt[j]+=b
   C+=any(hits)
  den=(N*(N-1))**q
  check(C==den-math.prod(range(N-r+1,N+1)))
  check(len(types)==2*q*(q-1))
  check(all(n*N==den for n in cnt))
# exact trace of marked stochastic transition and closed path (destination marks once)
for d in (2,3,4):
 for _ in range(20):
  # convex mixture of permutation transitions, not native
  rows=[[F(0) for j in range(d)] for i in range(d)]
  for w in (1,2,3):
   p=rng.sample(range(d),d)
   for i,j in enumerate(p):rows[i][j]+=F(w,6)
  z=[F(rng.randint(-3,3),3) for _ in range(d)]
  mat=[[z[i]*rows[i][j] for j in range(d)] for i in range(d)]
  for m in (1,2,3,4):
   A=[[F(int(i==j)) for j in range(d)] for i in range(d)]
   for _ in range(m):A=[[sum(A[i][k]*mat[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
   tr=sum(A[i][i] for i in range(d))
   brute=sum(math.prod(z[x[(i+1)%m]]*rows[x[(i+1)%m]][x[i]] for i in range(m)) for x in product(range(d),repeat=m))
   check(tr==brute)
if '--negative' in sys.argv:check(False)
print(f'PASS {count} exact controls: cycle reversal, ordered pair marginals, rare collisions and signed marked trace; finite identities only.')
