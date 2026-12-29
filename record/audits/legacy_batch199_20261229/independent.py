from itertools import product
from fractions import Fraction as F
from random import Random
from collections import Counter
from math import prod
checks=0
def ck(x):
 global checks
 checks+=1
 if not x:raise RuntimeError(f'check {checks}')
def L(a,n):
 m=len(a);return tuple((6*a[j]-a[(j-1)%m]-a[(j+1)%m])%n for j in range(m))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def wt(a):return sum(x!=0 for x in a)
def sigma(a,p,n):return tuple(sum(a[i] for i in range(j,len(a),p))%n for j in range(p))
rng=Random(20792080)
# Complete image, annihilator, fold and recurrence controls incl composite,
# p=1 and p=2 where cyclic neighboring terms coincide.
for n,m in [(3,1),(3,2),(3,3),(3,4),(3,5),(5,1),(5,2),(5,3),(5,4),(9,1),(9,2),(9,3),(9,4),(15,2),(15,3)]:
 G=list(product(range(n),repeat=m)); counts=Counter(L(a,n) for a in G);ker=[a for a in G if not any(L(a,n))]
 ck(len(ker)<=n*n);ck(set(counts.values())=={len(ker)})
 for a in ker:
  ck(not any(a) or all(a[j] or a[(j+1)%m] for j in range(m)))
  ck(not any(a) or wt(a)*2>=m)
 for p in range(1,m+1):
  if m%p:continue
  k=m//p;im_p={L(a,n) for a in product(range(n),repeat=p)}
  fold=Counter(sigma(a,p,n) for a in counts)
  ck(set(fold)==im_p);ck(len(set(fold.values()))==1)
  for a in G:ck(sigma(L(a,n),p,n)==L(sigma(a,p,n),n))
  for u in product(range(n),repeat=p):ck(wt(L(u*k,n))==k*wt(L(u,n)))
# Arbitrary cyclic windows including seams/adjacent intervals, odd composite.
for n in [3,5,9,15,41,81]:
 for m in range(3,60):
  for _ in range(9):
   H=rng.randint(3,m)
   q=rng.randint(1,m//H)
   s=rng.randrange(m);b=[rng.randrange(n) for _ in range(q)]
   u=[0]*m
   for j in range(q):
    for i in range(H):u[(s+j*H+i)%m]=b[j]
   z=L(u,n)
   ck(wt(z)>=(H-2)*wt(b))
   for j in range(q):
    for i in range(1,H-1):ck(z[(s+j*H+i)%m]==4*b[j]%n)
# Even modulus negative: nonzero residue annihilated by 4, no product-whiteness guarantee.
ck(not any(L((3,)*9,6)))
# Exact primitive finite-field Fourier algebra: use finite field 31 with primitive
# root order 3 or 5. B symmetric (formal conjugate proxy: even coefficients).
for n,m,g in [(3,2,5),(3,3,5),(5,2,3)]:
 p=31;root=pow(g,(p-1)//n,p)
 ck(pow(root,n,p)==1 and root!=1)
 G=list(product(range(n),repeat=m));im={L(a,n) for a in G};ker=[a for a in G if not any(L(a,n))]
 for u in G:
  ck((u in ker)==all(dot(u,r)%n==0 for r in im))
 # finite group symmetric B, complete fibre sums from offset c.
 C={d:rng.randrange(p) for d in G}
 for d in G:
  e=tuple(-v%n for v in d);C[e]=C[d]
 B={r:0 for r in G}
 for d in G:B[L(d,n)]=(B[L(d,n)]+C[d])%p
 def fft(a,u):return sum(a[x]*pow(root,dot(x,u),p) for x in G)%p
 Fhat={v:fft(B,v) for v in G}
 for v in G:
  ck(Fhat[v]==fft(C,L(v,n)))
 for u in G:
  corr=sum(Fhat[v]*Fhat[tuple((a+b)%n for a,b in zip(v,u))] for v in G)*pow(len(G),-1,p)%p
  energy={r:B[r]**2%p for r in G}
  ck(corr==fft(energy,u))
  # closed gauge normalized indicator is SUM over ker (not average).
  ck((sum(pow(root,dot(h,u),p) for h in ker)%p)==(len(ker)%p if u in im else 0))
# Graded partial trace cancellation: exact integer entries, compare direct sliced
# trace to slice of reduced density for all modular local shifts.
for n in [3,5,9]:
 dims=range(n);pairs=list(product(dims,repeat=2))
 for trial in range(5):
  X={(a,b):rng.randrange(-5,6) for a in pairs for b in pairs}
  for ell in dims:
   red1={(i,j):sum(X[((i,s),(j,s))] for s in dims if (i+s-j-s)%n==ell) for i in dims for j in dims}
   red2={(i,j):sum(X[((i,s),(j,s))] for s in dims) if (i-j)%n==ell else 0 for i in dims for j in dims}
   ck(red1==red2)
# Fixed-local support slice zeros despite long cardinality; adjacent holes and
# commuting exact matching collars: chronology endpoint charging (path).
for m in range(1,14):
 for bits in product([0,1],repeat=m):
  covered=sum(bits[j] or bits[j+1] for j in range(m-1))
  ck(covered<=2*sum(bits))
  cyc=sum(bits[j] or bits[(j+1)%m] for j in range(m))
  ck(cyc<=2*sum(bits))
for m in range(3,14):
 for bits in product([0,1],repeat=m):
  active={j for j in range(m) if bits[j]};orig=len(active);chosen=[]
  while active:
   j=min(active);chosen.append(j);active-={j,(j-1)%m,(j+1)%m}
  ck(3*len(chosen)>=orig)
  ck(all((a-b)%m not in [1,m-1] for a in chosen for b in chosen if a!=b))
# bell overlap exact dimension budget, squared norm contraction
for N in range(3,60,2):
 for theta in [F(1,9),F(1,2),F(7,8),F(99,100)]:
  ck(F(1,3)+F(1,N*N-1)<=F(2,3))
  ck(1-(1-theta*theta)*F(5,9)<=1-(1-theta*theta)/9<1)
# Hamming enumerator exact, small values; no axis symmetry independence assumption.
for n,q in [(3,5),(5,5),(9,3),(15,3)]:
 for t in [F(1,2),F(1,7)]:
  ck(sum(t**wt(a) for a in product(range(n),repeat=q))==(1+(n-1)*t)**q)
# Geometric dyadic shell sum and bounded overlaps exact on finite samples.
for k in range(1,100):
 R=[2**j for j in range(k,k+50)];N=R[-1]*2**k
 ck(sum(F(1,r) for r in R)<F(2,R[0]))
 ck(sum(F(r*r,N*N) for r in R)<F(4*R[-1]**2,3*N*N))
 for w in R:
  ck(sum(F(1,4)<=F(w,r)<=4 for r in R)<=5)
# Negative alias guard: ignoring offsets merely because far from centered zero
# is not exact, their Fourier character may be zero mod N.
ck(81%9==0 and 81!=0)
print('PASS independent exact checks',checks)
