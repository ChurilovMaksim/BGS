from fractions import Fraction as F
from itertools import product,permutations
import math,random,sys
rng=random.Random(19351936); count=0
def ck(q):
 global count
 if not q:raise ArithmeticError(f'control {count} failed')
 count+=1
# Enumerate binary cyclic runs and line endpoints; ascribe exact rational
# scalar/center blocks rather than assuming probabilistic independence.
for m in range(2,12):
 seen=set()
 for path in product((0,1),repeat=m):
  if len(set(path))==1:continue
  entries=tuple(i for i in range(m) if path[i] and not path[i-1])
  lens=[]
  for i in entries:
   h=1
   while path[(i+h)%m]:h+=1
   lens.append(h)
  key=(entries,tuple(lens))
  ck(key not in seen);seen.add(key)
  rebuilt={((i+j)%m) for i,h in zip(entries,lens) for j in range(h)}
  ck(rebuilt=={j for j,p in enumerate(path) if p})
  # endpoints exact classification
  starts=[j for j,p in enumerate(path) if p and (j==0 or not path[j-1])]
  ends=[j for j,p in enumerate(path) if p and (j==m-1 or not path[j+1])]
  ck(len(starts)==len(ends))
  ck(sum(e-s+1 for s,e in zip(starts,ends))==sum(path))
  ck(sum(s>0 and e<m-1 for s,e in zip(starts,ends))+int(path[0])+int(path[-1])==len(starts))
# Gaussian rationals on a non-diagonal complex unitary (2 x 2).
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def con(a):return (a[0],-a[1])
def g(x):return (F(x),F(0))
def total(xs):
 s=g(0)
 for x in xs:s=add(s,x)
 return s
def prod(xs):
 s=g(1)
 for x in xs:s=mul(s,x)
 return s
def matmul(a,b):return [[total(mul(a[i][k],b[k][j]) for k in range(2)) for j in range(2)] for i in range(2)]
u=[[(F(3,5),F(0)),(F(0),F(4,5))],[(F(4,5),F(0)),(F(0),F(-3,5))]]
ident=[[g(int(i==j)) for j in range(2)] for i in range(2)]
adj=lambda a:[[con(a[j][i]) for j in range(2)] for i in range(2)]
ck(matmul(u,adj(u))==ident)
powers={0:ident}
for k in range(1,5):powers[k]=matmul(powers[k-1],u);powers[-k]=adj(powers[k])
for r in range(2,6):
 shift=tuple((i+1)%r for i in range(r));sinv=tuple(shift.index(i) for i in range(r))
 for p in permutations(range(r)):
  if any(p[i]==i for i in range(r)):continue
  pinv=tuple(p.index(i) for i in range(r))
  pc=tuple(sinv[p[shift[i]]] for i in range(r));pcinv=tuple(pc.index(i) for i in range(r))
  commute=pc==p
  ls=[rng.randint(1,4) for _ in range(r)]
  # <R* e_bal, tensor Ad U^l e_bal>. R* moves pair matching to pc
  ad=total(prod(mul(powers[ls[a]][y[a]][x[a]],con(powers[ls[a]][y[pcinv[a]]][x[pinv[a]]])) for a in range(r))
           for x in product(range(2),repeat=r) for y in product(range(2),repeat=r))
  val=(ad[0]/2**r,ad[1]/2**r)
  if commute:
   exp=prod((powers[ls[a]-ls[p[a]]][0][0][0]/2+powers[ls[a]-ls[p[a]]][1][1][0]/2,
             powers[ls[a]-ls[p[a]]][0][0][1]/2+powers[ls[a]-ls[p[a]]][1][1][1]/2) for a in range(r))
   ck(val==exp)
  else:ck(val[0]**2+val[1]**2<=F(1,4))
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact cyclic/open run and complex rational seam graph controls; not a native asymptotic test.')
