#!/usr/bin/env python3
"""Independent exact principal permanent checks for 4/6 true relative-cycle labels."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import permutations,combinations,product
from math import factorial,log,sqrt
import random,json
rng=random.Random(2740)
perms={k:list(permutations(range(k))) for k in (4,6)}
def p(c,A):
 z=Q(0)
 for s in perms[len(c)]:
  w=Q(1)
  for a,h in enumerate(s):
   w*=A[c[h]][c[a]]/A[c[a]][c[a]]
  z+=w
 return z/factorial(len(c))
def mixed(c,AA):
 z=Q(0)
 for s in perms[len(c)]:
  w=Q(1)
  for a,h in enumerate(s):
   w*=AA[a][c[h]][c[a]]/AA[a][c[a]][c[a]]
  z+=w
 return z/factorial(len(c))
def factor(a,b):
 return [[x*y for y in b] for x in a]
def rec(s):
 return [[Q(1),s,1/s],[1/s,Q(1),s],[s,1/s,Q(1)]]
counts=dict(pair=0,homogeneous_rankone=0,triangle_lower=0,sharp_obstruction=0,mixed=0,signed_negative=0,near_rank_one=0,reverse_pair=0)
for i in range(-10,11):
 for j in range(1,8):
  a,b=Q(i,j),Q(1+abs(i)+j)
  A=[[Q(1),a],[b,Q(1)]]
  r=a*b
  assert p((0,0,1,1),A)==(1+4*r+r*r)/6
  counts['pair']+=1
A=[[Q(1),Q(-5)],[Q(1),Q(1)]]
assert p((0,0,1,1),A)==1 and A[0][1]*A[1][0]!=1
counts['signed_negative']+=1
for n in (1,2,3,4,7):
 for trial in range(3):
  a=[Q(rng.randrange(1,50),rng.randrange(1,50)) for _ in range(n)]
  b=[Q(rng.randrange(1,50),rng.randrange(1,50)) for _ in range(n)]
  A=factor(a,b)
  for ij in combinations(range(n),2):
   c=tuple(x for x in ij for _ in range(2));assert p(c,A)==1;counts['homogeneous_rankone']+=1
  for ijk in combinations(range(n),3):
   c=tuple(x for x in ijk for _ in range(2));assert p(c,A)==1;counts['homogeneous_rankone']+=1
for rat in [Q(i,j) for i in range(1,7) for j in range(1,8)]:
 A=rec(rat)
 for (i,j) in combinations(range(3),2):
  assert p((i,i,j,j),A)==1;counts['reverse_pair']+=1
 q=rat**3;pp=p((0,0,1,1,2,2),A)
 assert pp>=1+(q+1/q-2)/90
 assert pp>1 or q==1
 counts['triangle_lower']+=1
for n in (5,20,100,1000,10000):
 rat=1+Q(1,n); A=rec(rat); pp=p((0,0,1,1,2,2),A)
 assert 0<pp-1<Q(100,n*n)
 assert abs(log(float(rat**3)))>1/n
 counts['sharp_obstruction']+=1
for trial in range(27):
 # Homogeneous rank one at an arbitrary reference length; other-length
 # transfer can have arbitrary diagonal and genuinely non-factorable entries.
 a=[Q(rng.randint(1,7),rng.randint(1,7)) for _ in range(4)]
 b=[Q(rng.randint(1,7),rng.randint(1,7)) for _ in range(4)]
 A=factor(a,b)
 E=[[Q(rng.randint(1,9),rng.randint(1,9)) for j in range(4)]for i in range(4)]
 for i,j in permutations(range(4),2):
  c=[i,i,j,j]
  v=E[i][j]/E[j][j]*a[j]/a[i]
  assert mixed(c,[A,A,A,E])==(1+v)/2
  counts['mixed']+=1
 E=factor(a,[v*2 for v in b])
 for i,j in permutations(range(4),2):
  assert mixed((i,i,j,j),[A,A,A,E])==1
  counts['mixed']+=1
for trial in range(18):
 A=[[Q(1000+rng.randint(-6,6),1000) for _ in range(3)]for _ in range(3)]
 eps=max([abs(p((i,i,j,j),A)-1)for i,j in combinations(range(3),2)]+[abs(p((0,0,1,1,2,2),A)-1)])
 if eps>Q(1,100):continue
 # Compute the explicit reciprocal base gauge up to one scalar, not a fit.
 W=[[A[i][j]/A[j][j] for j in range(3)]for i in range(3)]
 g=[sqrt(float(W[i][0]/W[0][i]))for i in range(3)]
 for i,j in product(range(3),repeat=2):
  assert abs(log(float(W[i][j])*g[j]/g[i]))<=28*sqrt(float(eps))+1e-14
  counts['near_rank_one']+=1
# Independently addressable rectangular endpoints, testing every ordered
# pair of positions against the same base. Exact tests first, then logs.
counts['rectangular']=0
for trial in range(10):
 K=[[Q(1000+rng.randint(-2,2),1000) for _ in range(4)]for _ in range(3)]
 for u0,s0,u,s in product(range(3),range(4),range(3),range(4)):
  A=[[K[u][s],K[u][s0]],[K[u0][s],K[u0][s0]]]
  eps=abs(p((0,0,1,1),A)-1)
  assert eps<=Q(1,100)
  assert abs(log(float(K[u][s]*K[u0][s0]/(K[u][s0]*K[u0][s]))))<=2*float(eps)+1e-14
  counts['rectangular']+=1
# Aggregate reciprocal test on finite colors with a nonuniform probability.
counts['aggregate']=0
for trial in range(11):
 n=4; U=[[Q(1)for _ in range(n)]for _ in range(n)]
 for i,j in combinations(range(n),2):
  U[i][j]=Q(rng.randint(1,7),rng.randint(1,7));U[j][i]=1/U[i][j]
 mu=[Q(i+1,10)for i in range(n)]
 ee={}
 for triple in combinations(range(n),3):
  cc=tuple(x for x in triple for _ in range(2));ee[triple]=p(cc,U)-1
 Ebar=sum(6*mu[i]*mu[j]*mu[k]*e for (i,j,k),e in ee.items())
 errs=[]
 for o in range(n):
  errs.append(sum(float(mu[i]*mu[j])*log(float(U[i][j]*U[j][o]*U[o][i]))**2 for i,j in product(range(n),repeat=2)))
 assert min(errs)<=90*float(Ebar)+1e-14
 counts['aggregate']+=1
assert all(counts.values())
print(json.dumps(dict(counts=counts,status='PASS',scope='positive scalar endpoint permanent algebra only'),sort_keys=True))
