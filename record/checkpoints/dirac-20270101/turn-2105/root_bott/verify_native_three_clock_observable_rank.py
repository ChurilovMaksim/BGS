if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from collections import defaultdict
from pathlib import Path
import random,sympy as s,json
rng=random.Random(413708);ranks=entries=zero=0
for N in range(2,8):
 for repeat in range(4):
  while True:
   B=s.Matrix(N,N,lambda i,j:rng.randrange(1,30));
   if B.det()!=0 and all(B[i,j]*B[j,k]*B[k,i]!=B[i,k]*B[k,j]*B[j,i] for i,j,k in combinations(range(N),3)):break
  for m in (1,2,3):
   R=defaultdict(lambda:[0]*(N*N))
   for inds in product(range(N),repeat=m):
    edges=list(zip(inds,inds[1:]+inds[:1]));row=R[tuple(sorted(inds))]
    for ell,(a,b) in enumerate(edges):
     coeff=1
     for j,(u,v) in enumerate(edges):
      if j!=ell:coeff*=int(B[u,v])
     row[N*a+b]+=coeff;entries+=1
   D=s.Matrix(list(R.values()));rk=D.rank();expected={1:N,2:N*(N+1)//2,3:N*N-N+1}[m];assert rk==expected;ranks+=1
   if m==3:
    h=[rng.randrange(-9,10) for _ in range(N)];H=s.diag(*h);C=B.inv()*H*B-H;dot=B*C;assert D*s.Matrix(list(dot))==s.zeros(len(R),1);zero+=1
# Sharp adverse: symmetric nonzero matrix has every triangle orientation zero,
# hence at m3 the skew-edge kernel is strictly bigger than the gauge dimension for N≥3.
for N in (3,4,5):
 B=s.Matrix(N,N,lambda i,j:100+i if i==j else 1+i+j);assert B.det()!=0
 D=defaultdict(lambda:[0]*(N*N))
 for inds in product(range(N),repeat=3):
  ed=list(zip(inds,inds[1:]+inds[:1]));row=D[tuple(sorted(inds))]
  for ell,(a,b) in enumerate(ed):
   coeff=1
   for j,(u,v) in enumerate(ed):
    if j!=ell:coeff*=int(B[u,v])
   row[N*a+b]+=coeff
 assert s.Matrix(list(D.values())).rank()==N*(N+1)//2
out=dict(exact_rank_hierarchy_fixtures=ranks,exact_derivative_walk_coefficients=entries,exact_coboundary_null_checks=zero,symmetric_orientation_adverse=3,scope='finite exact rational matrix coefficient kernel; actual orientation/Sidon/LW analytic antecedents')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
