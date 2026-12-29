from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import Counter,defaultdict
from math import gcd,lcm,prod,factorial,comb
counts=Counter()
def ck(v,k):
 if not v:raise ArithmeticError(k)
 counts[k]+=1
def phi(n):return sum(gcd(n,j)==1 for j in range(n))
# exact once-counted subgroup union / divisor order count and density finite-period comparison.
for m in range(2,170):
 for K in range(2,30):
  ts=[t for t in range(2,K+1) if m%t==0]
  k=lcm(*ts) if ts else 1
  got=sum(any(j%(k//t)==0 for t in ts) for j in range(1,k))
  ck(got==sum(phi(t) for t in ts),'2081_order_union')
for primes in ((2,3),(3,5,7),(2,3,5,7),(5,7,11)):
 p=prod(primes);hits=sum(all(j%q for q in primes) for j in range(p))
 ck(F(hits,p)==prod(F(q-1,q) for q in primes),'2081_CRT')
# Weighted equal-slope permutations; exact zero of intercept outsider diagonal by roots of unity, and cyclic greedy independent dates.
for slopes,probes in [((1,1,1,2),(0,0,1,2)),((1,1,-1,-1,2),(0,1,2,2,3)),((1,1,1,1,1,1),(0,0,1,1,2,2))]:
 n=len(slopes);inside=[p for p in permutations(range(n)) if all(probes[p[i]]==probes[i] for i in range(n))]
 W=[p for p in permutations(range(n)) if all(slopes[p[i]]==slopes[i] for i in range(n))]
 ck(len(inside)==prod(factorial(v) for v in Counter(probes).values()),'2082_probe_match_count')
 for N in (3,5,9,15):
  for p in W:
   diffs=[(probes[p[i]]-probes[i])%N for i in range(n)]
   # probe index distinct modulo N only for equal-slope classes; restrict separating.
   sep=all((probes[i]-probes[j])%N!=0 for i,j in combinations(range(n),2) if slopes[i]==slopes[j] and probes[i]!=probes[j])
   if sep:ck((all(d==0 for d in diffs))==(p in inside),'2082_phase_diagonal')
for m in range(3,14):
 for bits in product((0,1),repeat=m):
  inds={i for i,x in enumerate(bits) if x};sel=[]
  while inds:
   i=min(inds);sel.append(i);inds-={i,(i-1)%m,(i+1)%m}
  ck(len(sel)*3>=sum(bits) and all((i-j)%m not in (1,m-1) for i,j in combinations(sel,2)),'2082_greedy')
# Exact complex-square Fourier identity finite field (not conjugated), affine restriction cost.
for N,m,p in ((3,2,109),(5,2,101),(9,2,109)):
 G=list(product(range(N),repeat=m));g=next(g for g in range(2,p) if pow(g,N,p)==1 and len({pow(g,i,p) for i in range(N)})==N)
 vals={r:sum((i+2)*a*a for i,a in enumerate(r))-m for r in G}
 def ft(u):return sum(v*pow(g,sum(a*b for a,b in zip(u,r))%N,p) for r,v in vals.items())%p
 ff={u:ft(u) for u in G}
 for u in G:
  lhs=sum(v*v*pow(g,sum(a*b for a,b in zip(u,r))%N,p) for r,v in vals.items())%p
  rhs=sum(ff[v]*ff[tuple((a-b)%N for a,b in zip(u,v))] for v in G)*pow(len(G),-1,p)%p
  ck(lhs==rhs,'2082_complex_square')
# Native exchange geometry (toy moduli) exact no-wrap force, primitive via sparse support, deck and hist.
def sh(d,q):return d[q:]+d[:q]
def L(d,N=None):
 v=tuple(6*x-y-z for x,y,z in zip(d,sh(d,1),sh(d,-1)))
 return tuple(x%N for x in v) if N else v
for m in (60,61,100,101,200):
 dates=[3+6*i for i in range(2*min(5,m//48))]
 k=len(dates)//2
 for N in (9,15,41):
  for a in product(range(-2,3),repeat=k):
   if not any(a):continue
   d=[0]*m
   for i,h in enumerate(a):d[dates[2*i]]=h;d[dates[2*i+1]]=-h
   r=L(tuple(d));rm=L(tuple(d),N)
   ck(sum(r)==0,'2083_zero_total')
   h=gcd(4,3**m-1);ck(sum(pow(3,m-j,h)*x for j,x in enumerate(r))%h==0,'2083_deck')
   ck(all(sh(rm,q)!=rm for q in range(1,m) if m%q==0),'2083_primitive')
# actual rational integer orthogonal Walsh toy and local phase cells signs exactly.
for N in (2,4):
 U=tuple(tuple(F((-1)**((i&j).bit_count()),1 if N==2 else 2) for j in range(N)) for i in range(N))
 # N2 use scaled integer H; tests cancellation exact, N4 normalized.
 P=[[x*x for x in row] for row in U]
 total=0;matched=0
 for a,b in permutations(range(N),2):
  ks=[U[u][a]*U[u][b]*U[a][v]*U[b][v] for u,v in product(range(N),repeat=2)]
  ck(sum(ks)==0,'2083_unrestricted_swap')
  for x,y in product(ks,repeat=2):
   total+=x*y
   if x*y>0:matched+=x*y;ck(x*y>=0,'2083_positive_match')
 ck(total==0 and matched>0,'2083_opposite')
# Bridge expansion combinatorial coefficients; exact binomial budget.
for k in range(1,10):
 eps=F(1,1000)
 ck(sum(comb(2*k,s)*(4*eps)**s for s in range(1,2*k+1))==(1+4*eps)**(2*k)-1,'2083_bridge')
# Sparse coordinate mask Frobenius bounds on exact rational physical matrix.
for N in (3,4,5):
 U=tuple(tuple(F(int(i==j))-F(2,N) for j in range(N)) for i in range(N))
 b=max(x*x for row in U for x in row)
 K=[(i,j) for i,j in product(range(N),repeat=2) if i!=j]
 for i,j in K:
  ck(sum(U[i][k]**2*U[j][k]**2 for k in range(N))<=b,'2084_diagonal_offdiag')
  ck(sum(U[k][i]**2*U[k][j]**2 for k in range(N))<=b,'2084_offdiag_diagonal')
 for e in range(1,min(4,len(K))+1):
  for a in combinations(K,e):
   for c in (K[:e],K[-e:]):
    ck(sum((U[i][k]*U[j][l])**2 for i,j in a for k,l in c)<=b*b*len(a)*len(c),'2084_offdiag_block')
# no-wrap / zero force and modular deck test primitive sieve in small toy integer ranges.
for m in range(2,8):
 for d in product(range(-1,2),repeat=m):
  r=L(d);h=gcd(4,3**m-1)
  ck(max(map(abs,r))<=8,'2084_no_wrap')
  ck((not any(r))==(not any(d)),'2084_zero_force')
  ck(sum(pow(3,m-j,h)*x for j,x in enumerate(r))%h==0,'2084_deck')
print(dict(sorted(counts.items())),sum(counts.values()))
