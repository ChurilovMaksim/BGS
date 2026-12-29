from fractions import Fraction as F
from itertools import product,combinations
import math,random
from math import prod
from collections import defaultdict
rng=random.Random(19611962); ct=defaultdict(int)
def ck(x,k):
 if not x:raise ArithmeticError(k)
 ct[k]+=1
# Exact inertia by symmetric congruence (zero diagonal pivot use e_i+e_j).
def inertia(A):
 A=[list(map(F,row)) for row in A];p=q=z=0
 while A:
  n=len(A);u=next((i for i in range(n) if A[i][i]),None)
  if u is None:
   pair=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
   if pair is None: z+=n;break
   i,j=pair
   for k in range(n):A[i][k]+=A[j][k]
   for k in range(n):A[k][i]+=A[k][j]
   u=i
  order=[u]+[i for i in range(n) if i!=u];A=[[A[i][j] for j in order] for i in order]
  d=A[0][0];p+=int(d>0);q+=int(d<0)
  A=[[A[i][j]-A[i][0]*A[0][j]/d for j in range(1,n)] for i in range(1,n)]
 return p,q,z
def shift(A,t):return [[x-(t if i==j else 0) for j,x in enumerate(row)]for i,row in enumerate(A)]
for n in range(2,8):
 for _ in range(30):
  A=[[F(rng.randint(-4,4)) for j in range(n)]for i in range(n)]
  A=[[A[i][j]+A[j][i] for j in range(n)]for i in range(n)]
  V=[[F(rng.randint(-3,3)) for i in range(n)]for _ in range(rng.randrange(1,n))]
  signs=[rng.choice((-1,1)) for _ in V]
  C=[[sum(s*v[i]*v[j] for s,v in zip(signs,V)) for j in range(n)]for i in range(n)]
  B=[[A[i][j]+C[i][j] for j in range(n)]for i in range(n)]
  p,q,_=inertia(C);d=p+q;evals={}
  for t in range(-7,8):
   pa,qa,za=inertia(shift(A,t));pb,qb,zb=inertia(shift(B,t))
   for closed in (0,1):
    v=(qb+closed*zb)-(qa+closed*za)
    ck(-p <= v <= q,'signed cumulative inertia')
    evals[(t,closed)]=v
   ck(abs(za-zb)<=d,'singleton rank')
  for (u,x),(v,y) in combinations(evals,2):
   ck(abs(evals[(u,x)]-evals[(v,y)])<=d,'sharp interval rank')
# Rational orthogonal Schur and rank-one factor. Householder rational matrix.
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B)))for j in range(len(B[0]))]for i in range(len(A))]
def tr(A):return list(map(list,zip(*A)))
for v in [(1,2,3),(2,3,-1),(1,1,1),(5,-4,1),(1,7,3)]:
 Q=[[F(int(i==j))-F(2*v[i]*v[j],sum(x*x for x in v))for j in range(3)]for i in range(3)]
 a=Q[0][0];B=Q[0][1:];C=[Q[1][0],Q[2][0]];D=[Q[1][1:],Q[2][1:]]
 S=[[D[i][j]+C[i]*B[j]/(1-a)for j in range(2)]for i in range(2)]
 ck(mm(S,tr(S))==[[1,0],[0,1]],'Schur unitarity')
 W=[[F(1),F(),F()],[F(),*S[0]],[F(),*S[1]]]
 ck([[Q[i][j]-W[i][j] for j in range(3)]for i in range(3)]==mm([[a-1],[C[0]],[C[1]]],[[1,-B[0]/(1-a),-B[1]/(1-a)]]),'rank factor')
# Bare stationary multiplicity and kernel second variation exact rational.
for n in range(1,8):
 N=41**n;T=[5*41**j for j in range(n)]
 q=64*sum(math.gcd(t,u) for t,u in product(T,repeat=2))+16*n
 ck(q==F(42,5)*(N-1),'nested comb')
 if n<=2:
  atoms=[1]+[8*sum(t%((T[-1]//math.gcd(j,T[-1])))==0 for t in T) for j in range(1,T[-1])] # correction at zero
  atoms[0]=8*n+1
  ck(sum(atoms)==N and sum(a*a for a in atoms)-1==q,'bare grid brute multiplicity')
def w(t):return 16*max(F(),1-4*abs(t-F(3,2)))**2
for N in range(3,330,2):
 m=range(0,2*N+4);a=[w(F(j,N)) for j in m]
 dd=sum(abs(a[j+1]-2*a[j]+a[j-1]) for j in range(1,len(a)-1))
 ck(dd<=F(512,N),'kernel variation mesh')
 ck(abs(sum(a)/N-F(8,3))<=F(20,N),'kernel Riemann bound')
ck(F(72,5)-F(33280,5043)>F(77,10),'bare lower rational')
# Exact cyclic finite Fourier by small cyclotomic integer rings.
# Phi_3=x^2+x+1, Phi_4=x^2+1, Phi_5=x^4+x^3+x^2+x+1, Phi_6=x^2-x+1.
for n,P in [(3,[1,1,1]),(4,[1,0,1]),(5,[1,1,1,1,1]),(6,[1,-1,1])]:
 d=len(P)-1
 def red(a):
  a=list(a)+[0]*max(0,d-len(a))
  for i in range(len(a)-1,d-1,-1):
   for j in range(d):a[i-d+j]-=a[i]*P[j]
  return tuple(a[:d])
 def add(a,b):return tuple(x+y for x,y in zip(a,b))
 def mul(a,b):
  s=[0]*(2*d-1)
  for i,j in product(range(d),repeat=2):s[i+j]+=a[i]*b[j]
  return red(s)
 def Z(k):return red([k])
 def root(k):return red([0]*(k%n)+[1])
 def sumr(xs):
  s=Z(0)
  for a in xs:s=add(s,a)
  return s
 def prodr(xs):
  s=Z(1)
  for a in xs:s=mul(s,a)
  return s
 def conj(a):return sumr(mul(Z(v),root(-i)) for i,v in enumerate(a))
 def sq(a):return mul(a,conj(a))
 for r in (2,3,4):
  for _ in range(8):
   f=[[mul(Z(rng.randrange(1,8)),root(rng.randrange(n)))for x in range(n)]for j in range(r)]
   V=list(product(range(n),repeat=r-1))
   C={v:sumr(prodr(f[j][(x+(0,*v)[j])%n]for j in range(r))for x in range(n))for v in V}
   Fhat=[[sumr(mul(f[j][x],root(-k*x))for x in range(n))for k in range(n)]for j in range(r)]
   for k in V:
    X=sumr(mul(c,root(-sum(a*b for a,b in zip(k,v)))) for v,c in C.items())
    ref=prodr([Fhat[0][-sum(k)%n],*[Fhat[j][k[j-1]]for j in range(1,r)]])
    ck(X==ref,'exact displacement Fourier')
   # Rebase at arbitrary index a: swap root a with root 0 to fix order.
   a=rng.randrange(r);order=[a]+[j for j in range(r) if j!=a]
   seen=set()
   for v,c in C.items():
    old=(0,*v);new=tuple((old[j]-old[a])%n for j in order[1:]);seen.add(new)
    ref=sumr(prodr(f[j][(x+(0,*new)[i])%n]for i,j in enumerate(order))for x in range(n))
    ck(c==ref,'displacement rebase')
   ck(len(seen)==len(V),'rebase bijection')
   # Signed frozen feedback shifted coefficient at arbitrary charge.
   theta=[rng.randrange(n) for i in range(n)];delta=[rng.randrange(n) for i in range(n)]
   k0=rng.randrange(-n,n);ell=rng.randrange(-n,n)
   for s in range(-n,n):
    obs=sumr(root(k0*theta[x]+ell*delta[x]-s*theta[x])for x in range(n))
    if s==k0:
     ck(obs==sumr(root(ell*delta[x])for x in range(n)),'matched signed mode')
    else:ck(obs==sumr(root((k0-s)*theta[x]+ell*delta[x])for x in range(n)),'shifted signed mode')
# Primitive toy orbit partition and collision majorant with reroot weights
# exactly constant inside each cycle. Independent r-root coordinates.
for m in (2,3,4):
 n=3*m
 for _ in range(8):
  p=[rng.randrange(1,8)for j in range(3)];w=[p[x//m]for x in range(n)];B=sum(x*x for x in w);Z=sum(w)
  A=[sum(w[x]*w[(x+v)%n]for x in range(n)if x//m==((x+v)%n)//m)for v in range(n)]
  ck(max(A)<=B and sum(A)==m*B and sum(a*a for a in A)<=m*B*B,'same orbit norm')
  for r in (2,3):
   W=0;bad=0;union=0
   for xs in product(range(n),repeat=r):
    mass=prod(w[x]for x in xs);nco=sum(xs[i]//m==xs[j]//m for i,j in combinations(range(r),2))
    if nco:bad+=mass;union+=nco*mass
    else:W+=mass
   ck(W+bad==Z**r and bad<=union==math.comb(r,2)*m*B*Z**(r-2),'distinct mass union')
# Weighted coupling: exact hard-box table mismatch under signed weights
# transported unchanged; arbitrary masks do not increase table l1.
for J in (2,3,5,7):
 for _ in range(150):
  n=60;origin=rng.randrange(n);table=[[0,0]for _ in range(J)];soft=[[0,0]for _ in range(J)];bad=0
  for _ in range(45):
   x=rng.randrange(n);y=(x+rng.randint(-5,5))%n;weight=rng.randrange(1,8)
   a=((x-origin)%n)*J//n;b=((y-origin)%n)*J//n
   sg=rng.choice(((1,0),(-1,0),(0,1),(0,-1)))
   for k in range(2):table[a][k]+=weight*sg[k];soft[b][k]+=weight*sg[k]
   if a!=b:bad+=weight
  err=sum(abs(a-b)for x,y in zip(table,soft)for a,b in zip(x,y))
  ck(err<=2*bad,'complex signed transport hard bin')
  mask=[rng.randrange(2)for _ in range(J)]
  ck(sum(abs(sum(mask[j]*(table[j][k]-soft[j][k])for j in range(J)))for k in range(2))<=err,'bounded adaptive mask')
# Negative controls: signed raw sum can grow under l2-polynomial bound
# on huge support and need coherent cancellation. Normalized TV does not
# bound raw amplitude; actual nonstationary normalization uses N−1.
for n in (2,5,10,50):
 c=[F(1)for _ in range(n*n)]
 c=[x/n for x in c]
 ck(sum(x*x for x in c)==1 and sum(c)==n,'raw counting cost negative')
 ck(F(1,n*n)*(n*n)==1,'normalized mass scale negative')
ck(F(42,5)*40!=40,'stationary subtraction negative')
for k,v in sorted(ct.items()):print(k,v)
print('TOTAL',sum(ct.values()),'PASS')
