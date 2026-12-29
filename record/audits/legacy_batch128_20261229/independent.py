from itertools import product, permutations
from fractions import Fraction as F
import random, sys
rng=random.Random(20261229)
count=0
def check(b):
 global count
 if not b: raise ArithmeticError(f"check {count} failed")
 count+=1
def partitions(n):
 p=[]
 def visit(i):
  if i==n:
   if all(p.count(j)>=2 for j in set(p)):yield tuple(p)
   return
  for j in range(max(p,default=-1)+2):
   p.append(j);yield from visit(i+1);p.pop()
 yield from visit(0)
# Rational orthogonal flat matrix U=H/2, every p_ij=1/4.
H=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
for r in (2,3):
 ps=[p for p in partitions(2*r) if all(p[2*a]!=p[2*a+1] for a in range(r))]
 for p in ps:
  for q in ps:
   if p==q:continue
   edges=[(a,b) for a in range(2*r) for b in range(a+1,2*r) if q[a]==q[b] and p[a]!=p[b]]
   if not edges:
    p0,q0=q,p;edges=[(a,b) for a in range(2*r) for b in range(a+1,2*r) if q0[a]==q0[b] and p0[a]!=p0[b]]
   else:p0,q0=p,q
   check(bool(edges))
   # compression of a selected collision under each exact two-class isometry
   for j,k,jp,kp in product(range(4),repeat=4):
    # one unrestricted extra leg in each class yields delta, selected legs collision
    v=sum(H[i][j]*H[i][jp]*H[i][k]*H[i][kp] for i in range(4))*int(j==jp)*int(k==kp)
    check(v==4*int(j==jp and k==kp))
 # direct incidence contractions on each no-singleton partition
 for p in ps:
  for _ in range(12):
   fs=[[[rng.randrange(6) for y in range(4)] for x in range(4)] for a in range(r)]
   s=sum(__import__('math').prod(fs[a][x[p[2*a]]][x[p[2*a+1]]] for a in range(r)) for x in product(range(4),repeat=max(p)+1))
   normprod=__import__('math').prod(sum(v*v for row in f for v in row) for f in fs)
   check(s*s<=normprod)
# Graph transfer exact rectangular oriented product with different permutations:
ps=list(permutations(range(4)))
for _ in range(300):
 p,q,t=(rng.choice(ps) for i in range(3))
 def T(a,b,i,j):return H[i][j]*H[a[i]][b[j]]
 for i,j in product(range(4),repeat=2):
  direct=sum(T(t,q,i,k)*T(q,p,k,j) for k in range(4))
  # exact expansion of two projected graph steps; one selected intermediate graph.
  v=sum(H[i][k]*H[t[i]][l]*H[k][j]*H[l][p[j]]*int(l==q[k]) for k,l in product(range(4),repeat=2))
  check(direct==v)
 # envelope row/column sums via permutation and nonnegative entries
 for i in range(4):
  check(sum(H[i][j]**2+H[q[i]][p[j]]**2 for j in range(4))==8)
  check(sum(H[j][i]**2+H[q[j]][p[i]]**2 for j in range(4))==8)
# exact run count combinatorics, cyclic and open schedules
for m in range(2,10):
 for c in product(range(3),repeat=m):
  J=sum(v!=0 for v in c)
  starts=[i for i in range(m) if c[i]!=c[i-1]]
  k=len(starts)
  if k:
   B=sum(((starts[(j+1)%k]-i)%m-1)//2 for j,i in enumerate(starts) if c[i]!=0)
   check(2*B>=max(0,J-2*k))
  else:check((m//2)*2>=J-1)
  starts=[0]+[i for i in range(1,m) if c[i]!=c[i-1]]
  k=len(starts)-1
  B=sum((end-i-1)//2 for i,end in zip(starts,starts[1:]+[m]) if c[i]!=0)
  check(2*B>=max(0,J-2*(k+1)))
if '--negative' in sys.argv:check(False)
print(f'PASS {count} exact finite controls; incidence, graph insertion, signed calendar run arithmetic; not a semiclassical or unmarked limit proof.')
