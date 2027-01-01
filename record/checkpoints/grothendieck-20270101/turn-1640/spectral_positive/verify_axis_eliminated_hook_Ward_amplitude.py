#!/usr/bin/env python3
import json,random
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path
rng=random.Random(27)

def M(N,m,p,a,b):
 if p>m:return 0
 L=a+b
 return min(m-p,max(N-L,0))+a*b*(int(L==N)+int(p==m and L<N))
def Lambda(c,a,b):return max(c-a-b,0)-max(c-a,0)-max(c-b,0)+max(c,0)
rect=0;anti=0
for N in (11,23,41):
 for m in range(1,2*N+1):
  for p in (1,max(1,m//2),m):
   for _ in range(10):
    a=rng.randint(1,p);b=rng.randint(1,p)
    lhs=M(N,m,p,a,b)-M(N,m,p,a,0)-M(N,m,p,0,b)+M(N,m,p,0,0)
    rhs=Lambda(N,a,b)-Lambda(N+p-m,a,b)+a*b*(int(a+b==N)+int(p==m and a+b<N))
    assert lhs==rhs;rect+=1
 # Test entire anti-diagonal B,H clock formula for arbitrary quotient D coefficients.
 D={(p,a,b):Q(rng.randint(-5,5),rng.randint(1,7)) for p in range(1,2*N+1) for a,b in [(rng.randrange(p),rng.randrange(p)) for _ in range(5)]}
 B=defaultdict(Q);H=defaultdict(Q)
 for (p,a,b),v in D.items():B[p,a+b]+=v;H[p,a+b]+=a*b*v
 for m in range(1,2*N+1):
  lhs=sum(v*(M(N,m,p,a+1,b+1)-M(N,m,p,a+1,b)-M(N,m,p,a,b+1)+M(N,m,p,a,b)) for (p,a,b),v in D.items() if p<=m)
  rhs=sum(B[p,N-1]-B[p,N+p-m-1]+H[p,N-2]+(N-1)*B[p,N-2]-2*H[p,N-1]-(N-1)*B[p,N-1]+H[p,N] for p in range(1,m))
  rhs+=sum(B[m,L] for L in range(N-1))-H[m,N-1]-(N-1)*B[m,N-1]+H[m,N]
  assert lhs==rhs,(N,m,lhs,rhs);anti+=1
# Exact rational Rdiag inverse series via convolution.
K=12
R=defaultdict(Q);R[0,0]=Q(1)
Ri={(0,0):Q(1)}
for m in range(1,K+1):
 for j in range(m):
  R[m,2*j]+=1;R[m,2*j+1]-=2;R[m,2*j+2]+=1
 Ri[m,m]=Q(2*m);Ri[m,m-1]=Ri[m,m+1]=Q(-m)
conv=defaultdict(Q)
for (p,a),v in R.items():
 for (q,b),u in Ri.items():
  if p+q<=K:conv[p+q,a+b]+=v*u
assert all(v==(k==(0,0)) for k,v in conv.items())
out={'status':'PASS','axis_eliminated_kernel_controls':rect,'full_anti_diagonal_clock_controls':anti,'exact_Rdiag_inverse_degree':K,'scope':'finite algebraic Ward amplitudes only; no actual native smallness'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
