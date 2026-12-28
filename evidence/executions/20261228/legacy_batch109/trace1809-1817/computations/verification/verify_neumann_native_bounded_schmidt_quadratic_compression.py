"""Independent exact finite algebra of quadratic square compression, exact
finite torsion maps, periodic DFT and fixed-rank gap. No native gap assumed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import permutations, product
from math import factorial
import random
import numpy as np
R=random.Random(1809)
rng=np.random.default_rng(1809)

def req(b,label):
    if not b: raise RuntimeError(label)

def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def tr(a):return list(map(list,zip(*a)))
def sub(a,b):return [[x-y for x,y in zip(u,v)] for u,v in zip(a,b)]
def gram(a):return mm(tr(a),a)
def f2(a):return sum(x*x for row in a for x in row)
def comp(a,d):return [row[:d] for row in a[:d]]
def fw(a,d):return [row[:d] for row in a[d:]]
def bw(a,d):return [row[d:] for row in a[:d]]
def rot(n,i,j,t):
    a=eye(n);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    a[i][i]=a[j][j]=c;a[i][j]=-s;a[j][i]=s;return a

def orth(n,d,t):
    a=eye(n)
    for _ in range(4):
      i=R.randrange(d);j=R.randrange(d,n)
      a=mm(a,rot(n,i,j,t*R.choice([-2,-1,1,2])))
      if d>1:a=mm(a,rot(n,R.randrange(d-1),d-1,F(R.randrange(-3,4),5)))
      if n-d>1:a=mm(a,rot(n,R.randrange(d,n-1),n-1,F(R.randrange(-3,4),7)))
    return a
checks=[0,0,0,0,0,0]
mxscale=0.
for n in range(3,8):
 for d in range(1,n):
  for denom in (8,32,128,512):
   t=F(1,denom)
   seq=[orth(n,d,t) for _ in range(4)]
   for u in seq:
    req(mm(tr(u),u)==eye(n),'rational unitary')
    tu=comp(u,d);lf=fw(u,d);lb=bw(u,d)
    req(sub(eye(d),gram(tu))==gram(lf),'forward leakage square')
    req(sub(eye(d),mm(tu,tr(tu)))==mm(lb,tr(lb)),'backward leakage square')
    req(f2(lf)==f2(lb),'forward/backward FS leakage equality')
    checks[0]+=1
   for u,v in product(seq,repeat=2):
    e=sub(comp(mm(u,v),d),mm(comp(u,d),comp(v,d)))
    req(e==mm(bw(u,d),fw(v,d)),'exact quadratic compression identity')
    req(f2(e)<=f2(bw(u,d))*f2(fw(v,d)),'Frobenius multiplicativity defect bound')
    checks[1]+=1
   up=eye(n);cp=eye(d);a2=max(f2(fw(u,d)) for u in seq)
   for m,u in enumerate(seq,1):
    up=mm(up,u);cp=mm(cp,comp(u,d));e=sub(comp(up,d),cp)
    b=F(m*(m-1),2)*a2
    req(f2(e)<=b*b,'fixed word accumulated quadratic budget')
    checks[2]+=1
    mxscale=max(mxscale,float(f2(e)/(t**4)))
# Exact cat-dual torsion set: F(x,y)=(3x+4y,2x+3y), L=F^-1.
Fmat=((3,4),(2,3));Lmat=((3,-4),(-2,3))
def act(a,x,m):return tuple(sum(aa*xx for aa,xx in zip(row,x))%m for row in a)
for m in range(2,42):
 seen=set()
 for x in product(range(m),repeat=2):
  req(act(Fmat,act(Lmat,x,m),m)==x,'exact torus inverse')
  if x in seen:continue
  orbit=[];y=x
  while y not in orbit:
   orbit.append(y);seen.add(y);y=act(Lmat,y,m)
  req(y==x,'cycle closes without preperiod')
  if len(orbit)<=10:
   for i,z in enumerate(orbit):
    req(act(Fmat,orbit[(i+1)%len(orbit)],m)==z,'character cycle orientation');checks[3]+=1
# Determinant permutation selection on arbitrary numeric unitary (not a
# native approximation): at least one product >=1/d!, implies all its entries.
for d in range(1,8):
 for _ in range(8):
  q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
  pp=max(permutations(range(d)),key=lambda p:np.prod([abs(q[p[j],j]) for j in range(d)]))
  req(np.prod([abs(q[pp[j],j]) for j in range(d)])>=1/factorial(d)-1e-12,'det permutation bound')
  req(min(abs(q[pp[j],j]) for j in range(d))>=1/factorial(d)-1e-12,'selected entry lower bound')
  k=d;Y=rng.normal(size=(k,d))+1j*rng.normal(size=(k,d));W=Y@q.T-np.roll(Y,-1,axis=0)
  for w in range(k):
   z=np.exp(2j*np.pi*w/k);p=z**(-np.arange(k));yh=p@Y/k
   req(np.linalg.norm(q@yh-z*yh-p@W/k)<1e-11,'cyclic DFT physical residual identity');checks[4]+=1
for d in range(1,20):
 for _ in range(100):
  a=sorted([R.randrange(1,1000) for i in range(d)],reverse=True)
  w=sum(a);a.append(0);g=max(a[j]-a[j+1] for j in range(d));req(w<=d*d*g,'rank spectral-gap pigeonhole');checks[5]+=1
print('PASS rational unitary/leakage, exact quadratic products, word sums, torsion cycles, cyclic DFT, rank bounds:',checks,'max finite error^2/t^4',mxscale)
