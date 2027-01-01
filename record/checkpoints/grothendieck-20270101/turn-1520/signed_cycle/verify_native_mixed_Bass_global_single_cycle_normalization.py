from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter
from math import comb,factorial
import random,json

def require(c,lab):
 if not c:raise RuntimeError(lab)
def zero(n,m):return [[F(0) for _ in range(m)] for _ in range(n)]
def eye(n):a=zero(n,n);[a[i].__setitem__(i,F(1)) for i in range(n)];return a
def add(a,b):return [[x+y for x,y in zip(A,B)] for A,B in zip(a,b)]
def sub(a,b):return [[x-y for x,y in zip(A,B)] for A,B in zip(a,b)]
def scale(a,s):return [[s*x for x in A] for A in a]
def mm(a,b):return [[sum(x*y for x,y in zip(A,B)) for B in zip(*b)] for A in a]
def trace(a):return sum(a[i][i] for i in range(len(a)))
def det(a):
 b=[A[:] for A in a];d=F(1);n=len(a)
 for i in range(n):
  j=next((j for j in range(i,n) if b[j][i]),None)
  if j is None:return F(0)
  if j!=i:b[i],b[j]=b[j],b[i];d=-d
  p=b[i][i];d*=p
  for j in range(i+1,n):
   t=b[j][i]/p
   for k in range(i,n):b[j][k]-=t*b[i][k]
 return d

def inv(a):
 n=len(a);b=[A+I for A,I in zip(a,eye(n))]
 for i in range(n):
  j=next(j for j in range(i,n) if b[j][i]);b[i],b[j]=b[j],b[i];p=b[i][i];b[i]=[x/p for x in b[i]]
  for j in range(n):
   if j!=i:
    t=b[j][i];b[j]=[x-t*y for x,y in zip(b[j],b[i])]
 return [A[n:] for A in b]

def nb(Fp,G):
 n=len(Fp);m=len(Fp[0]);ne=2*n*m;nv=n+m
 S=zero(ne,nv);T=zero(nv,ne);J=zero(ne,ne)
 for a,b in product(range(n),range(m)):
  x=a*m+b; y=n*m+x
  S[x][n+b]=Fp[a][b];S[y][a]=G[b][a];T[a][x]=1;T[n+b][y]=1;J[x][y]=Fp[a][b];J[y][x]=G[b][a]
 return S,T,J,sub(mm(S,T),J)

def loop(Fp,G,l):
 if l==1:return F(0)
 n=len(Fp);m=len(Fp[0]);z=F(0)
 for aa in product(range(n),repeat=l):
  if any(aa[i]==aa[(i+1)%l] for i in range(l)):continue
  for bb in product(range(m),repeat=l):
   if any(bb[i]==bb[(i+1)%l] for i in range(l)):continue
   v=F(1)
   for i in range(l): v*=Fp[aa[i]][bb[i]]*G[bb[i]][aa[(i+1)%l]]
   z+=v
 return z

def cycle_lengths(p):
 n=len(p);seen=set();out=[]
 for i in range(n):
  if i not in seen:
   v=i;l=0
   while v not in seen:seen.add(v);l+=1;v=p[v]
   out.append(l)
 return out

def inverse(p): q=[0]*len(p);[q.__setitem__(j,i) for i,j in enumerate(p)];return q
def compose(p,q):return tuple(p[i] for i in q)
def hook_char(lengths,r):
 # coefficient of det(I+zP_pi)/(1+z) exact
 a=[1]
 for l in lengths:
  b=a+[0]*l
  for i,v in enumerate(a):b[i+l]-=(-1)**l*v
  a=b
 q=[]
 for x in a:q.append(x-(q[-1] if q else 0))
 return q[r]
C=Counter();adv=Counter();rng=random.Random(7713)
for n,m in [(2,2),(2,3),(3,3)]:
 for case in range(5):
  A=[[F(rng.randint(-3,4),11) for _ in range(m)] for _ in range(n)]
  G=[[F(rng.randint(-4,3),13) for _ in range(n)] for _ in range(m)]
  S,T,J,B=nb(A,G);p=eye(len(B))
  for l in range(1,5):
   p=mm(mm(p,B),B);require(trace(p)==2*loop(A,G,l),('proper loop',n,m,case,l));C['mixed_exact_cycle']+=1
  for x in [F(1,7),F(-2,9),F(2,5)]:
   K=add(eye(len(B)),scale(J,x));M=sub(eye(len(T)),scale(mm(mm(T,inv(K)),S),x))
   require(det(sub(eye(len(B)),scale(B,x)))==det(K)*det(M),('mixed bass',n,m,case,x));C['mixed_Bass_determinant']+=1
  require(trace(mm(J,J))==trace(mm(T,mm(J,S))),('first trace',n,m,case));C['trace_cancel']+=1
# Exact global colors by cycle and upper single cycle class normalization.
for k in range(3,8):
 perm=list(permutations(range(k)));cyc=[p for p in perm if cycle_lengths(p)==[k]];sig=cyc[0];iv=inverse(sig)
 Z=[F(0),F(0)]+[F(rng.randint(-4,7),3) for _ in range(k-1)]
 def w(p):
  v=F(1)
  for l in cycle_lengths(p):v*=Z[l]
  return v
 S=sum(w(compose(iv,tau)) for tau in cyc)
 sch=[]
 for r in range(k):sch.append(sum(w(p)*hook_char(cycle_lengths(p),r) for p in perm)/factorial(k))
 require(S==factorial(k-1)*sum(s/comb(k-1,r) for r,s in enumerate(sch)),('single cycle hook',k));C['global_single_cycle_char']+=1
 if k<6:
  full=sum(w(compose(inverse(sigma),tau)) for sigma in cyc for tau in cyc)/factorial(k)
  require(full==S/k,('label quotient',k));C['exact_label_quotient']+=1
 for N in (21,61,101):
  for d in (1,2,3):
   m=int(F(3,2)*N)
   if m<k*d:continue
   lhs=F(m*m,N*N)*F(S,k)*F(comb(m-k*d+k-1,k-1),N**k)
   prod=F(1)
   for j in range(1,k):prod*=F(m-k*d+j,N)
   rhs=F(1,N)*F(m*m,N*N)*F(S,k*factorial(k-1))*prod
   require(lhs==rhs,('duration root clock',k,N,d));C['duration_clock_normalization']+=1
print(json.dumps({'counts':dict(C),'adverse':dict(adv),'pass':True},sort_keys=True))
