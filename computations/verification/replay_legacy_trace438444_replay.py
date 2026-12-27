if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
import random, math
rng=random.Random(438444)
# Laurent moments for real symmetric zero-diagonal matrices.
moment_checks=0
for n in range(2,7):
 for trial in range(16):
  H=[[0]*n for _ in range(n)]
  for i,j in combinations(range(n),2):
   H[i][j]=H[j][i]=rng.randrange(-3,4)
  p=Counter()
  for i,j in product(range(n),repeat=2):
   if i!=j:
    e=tuple((k==j)-(k==i) for k in range(n));p[e]+=H[i][j]
  a=Counter({(0,)*n:1}); mom=[1]
  for power in range(1,5):
   b=Counter()
   for x,v in a.items():
    for y,w in p.items(): b[tuple(i+j for i,j in zip(x,y))]+=v*w
   a=b;mom.append(a[(0,)*n])
  H2=[[sum(H[i][k]*H[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
  tr2=sum(H2[i][i] for i in range(n))
  tr3=sum(H2[i][j]*H[j][i] for i,j in product(range(n), repeat=2))
  tr4=sum(x*x for row in H2 for x in row)
  assert mom[1]==0 and mom[2]==tr2 and mom[3]==2*tr3
  assert mom[4]-3*mom[2]**2==6*tr4-12*sum(H2[i][i]**2 for i in range(n))+3*sum(x**4 for row in H for x in row)
  moment_checks+=1
# Exhaustive affine arrangement inversion over small composite and prime rings;
# flats represented directly as their solution set of assignments.
poset_checks=0
for N in [3,4,5,6]:
 for seed in range(15):
  vertices=4
  universe=frozenset(product(range(N),repeat=vertices))
  tests=[(i,j,rng.randrange(N)) for i,j in combinations(range(vertices),2)]
  tests+= [(0,1,(tests[0][2]+1)%N),(1,3,(tests[-1][2]+1)%N)]
  A=[frozenset(x for x in universe if (x[j]-x[i])%N==d) for i,j,d in tests]
  flats={universe}
  for t in A: flats |= {x&t for x in flats if x&t}
  flats=sorted(flats,key=lambda f:-len(f)); hist=Counter()
  for y in flats:
   mu={y:1}
   for x in flats:
    if x<y:
     mu[x]=-sum(m for z,m in mu.items() if x<z)
   for x,m in mu.items():
    k=next(k for k in range(vertices+1) if N**k==len(x))
    hist[vertices-k]+=abs(m)
  for j,m in hist.items(): assert m<=2**j*math.comb(len(tests),j);poset_checks+=1
# Exact dimension-3 cyclic alphabet countermodel from Laurent coefficients.
coeff=Counter({-1:1,0:1,1:1}); powers={0:1}
for j in range(4):
 new=Counter()
 for x,v in powers.items():
  for y,w in coeff.items():new[x+y]+=v*w
 powers=new
assert powers[0]==19 and powers[3]==4 and powers[4]==1
assert sum(v for k,v in powers.items() if k%3==0)==27
assert sum(v for k,v in powers.items() if k%4==0)==21
assert sum(v for k,v in powers.items() if k%5==0)==19
# Exact character construction multiplicity and base-flatness threshold.
for m in range(1,9):
 K=2**m;N=5**K
 assert (N-1)%(3*K)==0
 assert 200**(2*K)>N
 a=Q(N-1,3*N);b=2*a
 p=[a/K+Q(1,N)]+[a/K]*(K-1)+[b/K]*K
 assert sum(p)==1 and sum(p[:K])==a+Q(1,N)
print(dict(exact_laurent_cumulants=moment_checks,exact_affine_mobius_rank_bounds=poset_checks,cyclic_mask_coefficients=dict(powers),character_multiplicity_dimensions=8))
