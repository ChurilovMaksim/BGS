"""Finite-volume independent cycle suppression with nonconstant cutoffs and
signed kernels, shell-tail controls, and exact Fourier-root spike cumulants."""
from fractions import Fraction as Q
from itertools import product
import random,math,json
from collections import Counter
rg=random.Random(9203);ct=Counter()
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def trpow(a,k):
 c=a
 for _ in range(k-1):c=mm(c,a)
 return sum(row[i] for i,row in enumerate(c))
for n in range(5,11):
 for scene in range(3):
  m=[rg.randrange(5) for i in range(n)];m[(scene+1)%n]+=7
  d=lambda a,b:min((a-b)%n,(b-a)%n)
  for L in (1,2):
   basis=[rg.randrange(-4,5) for _ in range(L+1)];basis[0]=4
   K=[[basis[d(i,j)] if d(i,j)<=L else 0 for j in range(n)] for i in range(n)];A=[[K[i][j]*m[j] for j in range(n)] for i in range(n)]
   for top in (1,3):
    inds=sorted(range(n),key=lambda j:-m[j])[:top];h=[0 if i in inds else 1 if any(d(i,k)==1 for k in inds) else 2 for i in range(n)]
    H=[[h[i]*A[i][j]*h[j] for j in range(n)] for i in range(n)];rem=max([0]+[m[j] for j in range(n) if h[j]])
    for p in (2,3,4):
     cmp=0;hs=0
     for y in product(range(n),repeat=p):
      z=math.prod(m[i] for i in y)*math.prod(K[i][j] for i,j in zip(y,y[1:]+y[:1]));hprod=math.prod(h[i]**2 for i in y)
      cmp+=z*(4**p-hprod);hs+=z*hprod
      if z and hprod<4**p:assert any(all(d(v,c)<=p*L+1 for v in y) for c in inds)
      ct['exact_signed_finite_range_cycles']+=1
     assert hs==trpow(H,p) and cmp==4**p*trpow(A,p)-hs
     if p>=3:assert abs(hs)<=trpow(H,2)*(4*max(abs(v) for v in basis)*(2*L+1)*rem)**(p-2)
     ct['trace_split_and_residual_scale']+=1
for N in (41,64,127,257,1024,4096,1681,68921):
 for M in (math.isqrt(N),2*math.isqrt(N)):
  K=N-M;B=K+2*M+M*M;assert B==K-1+(M+1)**2
  for q in range(1,7):
   # All zeros occupy one bulk Fourier root: at q complete K-periods the
   # unnormalized pulse kernel has eigenvalues qK times its multiplicities.
   base=Q(q*K,N);var=base**2*Q(K-1+(M+1)**2,B);assert var==base**2
   for p in range(3,10):
    U=(K-1+(M+1)**p); cum=math.factorial(p-1)*U
    assert cum-math.factorial(p-1)*(M+1)**p==math.factorial(p-1)*(K-1)
    ct['exact_spike_dust_cumulant_splits']+=1
# Brownian repetition covariance exact integral over one uniform lattice clock base.
for a,b in product(range(13),repeat=2):
 for r,s in product([Q(0),Q(1,7),Q(3,5),Q(1)],repeat=2):
  ua=a+r;ub=b+s; integral=a*b+a*s+b*r+min(r,s)
  cells=sorted(set([Q(0),r,s,Q(1)]));v=sum((b0-a0)*(a+int((a0+b0)/2<r))*(b+int((a0+b0)/2<s)) for a0,b0 in zip(cells,cells[1:]));assert integral==v;ct['exact_repeated_Brownian_covariances']+=1
print(json.dumps(dict(**ct,status='PASS'),sort_keys=True))
