"""Independent arithmetic checks on gauge quotient and inverse secular surgery."""
from fractions import Fraction as F
from itertools import product,permutations
from math import gcd
from collections import Counter
def need(x):
 if not x:raise ValueError('finite control failed')
cnt=Counter()
def norm(x):return sum(v*v for v in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
for a,b in product(range(-9,10),range(1,11)):
 if a==0:continue
 t=F(a,b);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
 if abs(c)==1:continue
 def Q(x):return (c*x[0]-s*x[1],s*x[0]+c*x[1])
 def QT(x):return (c*x[0]+s*x[1],-s*x[0]+c*x[1])
 for X,Y in product(range(-4,5),repeat=2):
  D=(F(X),F(Y));x=Q(D)[0]/(1-c)
  gamma=norm(D)/2+D[0]*x
  v=Q((D[0]+x,D[1]))
  need(v[0]==x and gamma==v[1]**2/2 and gamma>=0)
  g=QT((F(1),F(0)));g=(g[0]-1,g[1])
  need(gamma>=F(1,2)*(norm(D)-dot(D,g)**2/norm(g)))
  if gamma==0:need(D[0]*g[1]-D[1]*g[0]==0)
  cnt['gauge']+=1
# Exact pairing overlap counting by equality constraints (no asymptotic inference).
for r in range(1,5):
 for sigma in permutations(range(r)):
  for pi in permutations(range(r)):
   inv={v:k for k,v in enumerate(pi)}; p=[inv[sigma[i]] for i in range(r)]
   visited=set();cycles=0
   for i in range(r):
    if i in visited:continue
    cycles+=1;j=i
    while j not in visited:visited.add(j);j=p[j]
   for N in [2,3,4]:
    count=sum(all(v[i]==v[p[i]] for i in range(r)) for v in product(range(N),repeat=r))
    need(count==N**cycles);cnt['pairing']+=1
# Exact complex rational circle pair surgery preserving product:
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def conj(a):return (a[0],-a[1])
def phase(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def der2(roots,i):
 sq=F(1)
 for j,z in enumerate(roots):
  if i!=j:sq*=norm(sub(roots[i],z))
 return sq
for b in range(4,23):
 for a in range(1,4):
  if a>=b:continue
  t=F(1,1000*b);v=phase(t);w=phase(a*t)
  nv=tuple(-x for x in w)
  roots=[v,conj(v),nv,conj(nv),(F(0),F(1)),(F(0),F(-1))]
  need(len(set(roots))==6 and all(norm(z)==1 for z in roots))
  need(mul(v,conj(v))==mul(nv,conj(nv))==(1,0))
  raw=[1/der2(roots,i) for i in range(6)];z=sum(raw)
  # near-pair 1 vs 2 gap ratio a, limiting mass ratio a² : 1
  q=(raw[0]+raw[1])/z
  need(abs(q-F(a*a,a*a+1))<F(1,1000))
  need((raw[4]+raw[5])/z<F(1,1000))
  cnt['surgery']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
