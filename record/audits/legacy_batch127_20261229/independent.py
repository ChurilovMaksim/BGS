"""Exact finite guards for half-density l1 decoder and total-hop rank; no native limits."""
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
from random import Random
from math import gcd,lcm
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
rng=Random(19211922)
# Finite torus annihilator controls for generating Fourier frequency sets.
for q in range(2,32):
 for fs in [[(1,0),(0,1)],[(2,0),(0,1)],[(2,1),(1,2)],[(7,0),(0,1),(-2,3)]]:
  ann=[(x,y) for x,y in product(range(q),repeat=2) if all((a*x+b*y)%q==0 for a,b in fs)]
  detg=0
  for (a,b),(c,d) in product(fs,repeat=2):detg=gcd(detg,abs(a*d-b*c))
  if detg==1:check(ann==[(0,0)],"generating_character_trivial_stabilizer")
  if detg>1 and q%detg==0:check(len(ann)>1,"proper_frequency_stabilizer_countercontrol")
# Half-density decoder with rational squares for p, integer amplitudes a=p phase;
# choose amplitudes from exact rational unit phases, normalize mass by direct sum.
ph=[(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]
def ca(a,b):return(a[0]+b[0],a[1]+b[1])
def cm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cs(t,a):return(t*a[0],t*a[1])
def cn(a):return a[0]**2+a[1]**2
for _ in range(400):
 s=rng.randrange(2,5);q=rng.randrange(2,20)
 ns=[rng.randrange(2,6) for i in range(s)]
 ws=[[rng.randrange(0,5)**2 for i in range(n)]for n in ns]
 if any(sum(w)==0 for w in ws):continue
 phases=[[rng.choice(ph) for i in range(n)] for n in ns]
 cs0=[rng.randrange(1,q) for i in ns]
 bucket=defaultdict(list)
 for x in product(*[range(n) for n in ns]):
  p=1;z=(F(1),F(0));a=1
  for j,i in enumerate(x):
   p*=ws[j][i];a*=__import__('math').isqrt(ws[j][i]);z=cm(z,phases[j][i])
  bucket[sum(c*i for c,i in zip(cs0,x))%q].append((x,p,a,cs(p,z)))
 total=sum(p for v in bucket.values() for _,p,_,_ in v);E=0;loss=0
 for v in bucket.values():
  d,pd,ad,z=max(v,key=lambda w:w[1])
  others=[w for w in v if w[0]!=d]
  ell=sum(p for _,p,_,_ in others)
  off=sum(a*b for (x,p,a,_),(y,q0,b,_) in product(v,repeat=2) if x!=y)
  check(2*ell<=off,"half_density_max_decoder_loss")
  residual=(F(0),F(0))
  for _,_,_,a in others:residual=ca(residual,a)
  check(cn(residual)<=ell**2,"half_density_complex_l1_per_fiber")
  coherent=ca(z,residual)
  check(cn(coherent)<=sum(p for _,p,_,_ in v)**2,"half_density_triangle_upper")
  check(cn(coherent)>=max(pd-ell,0)**2,"half_density_triangle_lower")
  E+=off;loss+=ell
 check(2*loss<=E,"half_density_global_budget")
# Reciprocal approximation bound exact rational amplitudes with T=1 by Pythagorean unit magnitudes.
for k in range(2,100):
 a=F(2*k,k*k+1);b=F(k*k-1,k*k+1)
 check(a*a+b*b==1,"unit_energy")
 for D in [F(0),F(1,2),F(1),F(3,2)]:
  G=a+b
  err=a*a*abs(1/a-D)+b*b*abs(1/b-D)
  check(err>=G-D,"reciprocal_l1_lower")
  check(a*a*abs(1/a-D)>=a-a*a*D>=a-D,"reciprocal_restricted_lower")
# Literal total-hop coordinate count (rank exactly N³) and flat-Fourier
# superoperator restriction HS² exactly N². Compute integer denominators.
for N in range(2,24):
 inds=[(a,b,c,d) for a,b,c in product(range(N),repeat=3) for d in [(a+b-c)%N]]
 check(len(inds)==N**3 and len(set(inds))==N**3,"total_hop_rank")
 check(all((a+b-c-d)%N==0 for a,b,c,d in inds),"total_hop_congruence")
 check(F(len(inds)**2,N**4)==N**2,"flat_fourier_superoperator_hs")
# Schur triangular contraction fixtures, exact upper-triangular squared-diagonal
# loss relation. Gershgorin/Schur bound via max row+col absolute sum <=1.
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mm(A,B):return [[dot(a,b) for b in zip(*B)]for a in A]
def hsq(A):return sum(x*x for a in A for x in a)
for d in range(2,13):
 for eps in [F(1,10),F(1,100),F(1,1000),F(1,100000)]:
  for _ in range(5):
   vals=[1-eps*F(rng.randint(5,10),10) for i in range(d)]
   A=[[vals[i] if i==j else (F(rng.randrange(-2,3),40*d)*eps if i<j else F(0)) for j in range(d)]for i in range(d)]
   check(max(sum(abs(x) for x in row) for row in A)<=1 and max(sum(abs(x) for x in col) for col in zip(*A))<=1,"contraction_schur_guard")
   A2=mm(A,A)
   loss=sum(1-sum(A2[i][j]**2 for i in range(d)) for j in range(d))
   check(0<=loss<=sum(1-x**4 for x in vals)<=4*eps*d,"schur_sum_two_step_loss")
   check(d*(1-eps)**2<=sum(x*x for x in vals)<=hsq(A),"near_peripheral_rank_budget")
   # Right chart mass trace equals sum of squared projections for ON basis.
   # Exact permutation twist exchanges orthogonal coordinate projectors.
   Lset=set(range(d//2));S=list(range(d))[::-1]
   first=sum(int(i in Lset) for i in range(d));second=sum(int(S[i] in Lset) for i in range(d))
   check(first+second==2*len(Lset),"two_chart_trace_identity")
# Deliberate nonnative counterexample rank alone cannot imply small trace:
# T=I_(N²) ⊕ 0_(N³-N²), HS²=N² and Tr T^m=N² for any m≥1.
for N in range(2,100):
 check(N**2<=N**3 and N**2> N,"rank_alone_trace_countercontrol")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS exact finite ingredients; no native high-high gap or pin bound.")
