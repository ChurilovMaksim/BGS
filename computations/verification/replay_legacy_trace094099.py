if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from itertools import product,permutations,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import factorial,comb,prod
def rank(a,p):
 a=[[x%p for x in row] for row in a];r=0
 for j in range(len(a[0])):
  i=next((i for i in range(r,len(a)) if a[i][j]),None)
  if i is None:continue
  a[r],a[i]=a[i],a[r];z=pow(a[r][j],-1,p);a[r]=[(x*z)%p for x in a[r]]
  for i in range(r+1,len(a)):
   if a[i][j]:a[i]=[(x-a[i][j]*y)%p for x,y in zip(a[i],a[r])]
  r+=1
 return r
def typ(p):
 seen=set();t=[]
 for i in range(len(p)):
  if i in seen:continue
  s=0;j=i
  while j not in seen:seen.add(j);s+=1;j=p[j]
  t.append(s)
 return tuple(sorted(t))
def mat(p):
 n=len(p)
 return tuple(tuple(int(p[i]==j)-int(p[j]==i) for j in range(n)) for i in range(n))
def merge(a,i,j):
 a=[list(x) for x in a]
 for k in range(len(a)):a[i][k]+=a[j][k]
 for k in range(len(a)):a[k][i]+=a[k][j]
 return [[x for k,x in enumerate(row) if k!=j] for l,row in enumerate(a) if l!=j]
count=0;secular=[]
for n in range(1,8):
 ps=list(permutations(range(n)));g=defaultdict(Counter);signed=Counter()
 for p in ps:
  m=mat(p);t=typ(p);g[t][m]+=1
  signed[m]+=(-1)**(n-len(t))
 for t,cc in g.items():
  a=sum(x for x in t if x<3);D=factorial(a)*prod(x**v*factorial(v) for x,v in Counter(t).items() if x>=3)
  p0=next(p for p in ps if typ(p)==t);m0=mat(p0)
  for tt,dd in g.items():
   z=prod(x**v*factorial(v) for x,v in Counter(tt).items())
   target=D if Counter(x for x in tt if x>=3)==Counter(x for x in t if x>=3) else 0
   assert dd[m0]*z==target
  # exact rank and one-coordinate restrictions for one representative per long type
  if min(t)<3:continue
  for p in ps:
   if min(typ(p))<3:continue
   m=mat(p);a=[[x-y for x,y in zip(r,s)] for r,s in zip(m0,m)]
   for prime in (3,5):
    r=rank(a,prime);assert r%2==0
    support=[i for i,row in enumerate(a) if any(x%prime for x in row)]
    assert len(support)<=4*r
    assert (r==0)==(p==p0)
    for i,j in combinations(range(n),2):
     rr=rank(merge(a,i,j),prime)
     assert rr>=r-2
     if i not in support or j not in support:assert rr==r
    count+=1
 secular.append(F(sum(x*x for x in signed.values()),factorial(n)))
assert secular==[1,0,1,F(3,4),F(3,4),1,F(3,4)]
print("symplectic skew-rank/restriction cases and signed secular coefficients",count,secular)
# General bilinear seed b=2, A neither symmetric nor skew; direct Q blocks,
# rank constraint under one block identification and injectivity.
count=0
for L in range(2,6):
 sig=tuple((i+1)%L for i in range(L))
 for tau in permutations(range(L)):
  for p,A in ((3,((1,1),(0,1))),(5,((1,2),(1,1)))):
   R=[[int(sig[i]==j)-int(tau[i]==j) for j in range(L)] for i in range(L)]
   Q=[[R[i//2][j//2]*A[i%2][j%2]+R[j//2][i//2]*A[j%2][i%2] for j in range(2*L)] for i in range(2*L)]
   r=rank(Q,p);assert (r==0)==(sig==tau)
   support=[i for i in range(L) if any(x%p for row in Q[2*i:2*i+2] for x in row)]
   assert len(support)<=4*r
   for i,j in combinations(range(L),2):
    Q1=merge(Q,2*i+1,2*j+1);Q1=merge(Q1,2*i,2*j)
    rr=rank(Q1,p);assert rr>=r-4
    if i not in support or j not in support:assert rr==r
   count+=1
print("generic bilinear block rank cases",count)
# Exact Wick measure from literal words: all coefficient norms, factorial
# derivative moments and collision indicators, small N and m.
count=0
for N in (2,3,4):
 for m in range(2,7):
  c=Counter()
  for x in product(range(N),repeat=m):
   occ=Counter(x[i]*N+x[(i+1)%m] for i in range(m))
   key=tuple(sorted(occ.items()));c[key]+=1
  w={a:v*v*prod(factorial(n) for _,n in a) for a,v in c.items()}
  h=sum(w.values());b=sum(v*v for v in c.values())
  assert h==sum(prod(range(N-j,N+m-j)) for j in range(min(N,m)))
  # No triple: exact ratio factor; differentiate coefficients explicitly.
  err=abs(F(b,h)-sum(F(v,h*2**sum(comb(n,2) for _,n in a)) for a,v in w.items()))
  assert err<=F(sum(v for a,v in w.items() if max(n for _,n in a)>=3),h)
  for e in range(N*N):
   for q in (1,2,3):
    d=0;mom=0
    for a,v in c.items():
     z=dict(a);n=z.get(e,0)
     if n<q:continue
     fall=prod(range(n-q+1,n+1));mom+=w[a]*fall
     z[e]-=q;d+=v*v*fall**2*prod(factorial(i) for i in z.values())
    assert d==mom
    count+=1
print("direct Wick coefficient differentiation controls",count)
# Protected ordered marks prefix normalization, finite populations; exact.
count=0
for N in range(2,15):
 for d in range(1,min(5,N)+1):
  for v in range(d,N+1):
   fall=lambda a,b:prod(range(a-b+1,a+1))
   assert F(fall(v,d),fall(N,d)*fall(N-d,N-v))==F(1,fall(N,N-v))
   count+=1
print("protected ordered marks normalization",count)
# finite population sampling variance with actual values and mean
count=0
for r in range(2,8):
 for x in product(range(3),repeat=r):
  mean=F(sum(x),r)
  for q in (1,r-1,r):
   vals=[F(sum(x[i] for i in A),q) for A in combinations(range(r),q)]
   assert sum(vals)/len(vals)==mean
   assert sum((v-mean)**2 for v in vals)/len(vals)<=F(1,q)
   count+=1
print("exact finite-population current sampling checks",count)
# Transmission bounded-transform moments from independent circle residues
# with rational Pythagorean t, not an asymptotic law.
import sympy as sp
w=sp.Symbol('w')
for a,b in [(3,4),(5,12),(8,15),(7,24)]:
 s=sp.Rational(a,int((a*a+b*b)**.5));t=s*s;r=sp.Rational(b,int((a*a+b*b)**.5))
 Y=t/(2-r*(w+1/w))
 for k in range(1,6):
  fun=sp.cancel(Y**k/w)
  # small denominator root r/(1+s), origin only if actual pole.
  root=r/(1+s)
  val=sp.simplify(sp.residue(fun,w,root)+sp.residue(fun,w,0))
  assert val==sp.simplify(s**k*sp.legendre(k-1,1/s)/2**k)
print("transmission circle residue moment checks",20)
# Uniform t mixture moments by direct polynomial integration of Legendre formula.
s=sp.Symbol('s')
for k in range(1,13):
 val=sp.integrate(sp.expand(2*s*s**k*sp.legendre(k-1,1/s)/2**k),(s,0,1))
 assert val==sp.Rational(2,(k+1)*(k+2))
print("uniform transmission mixture moments",12)
