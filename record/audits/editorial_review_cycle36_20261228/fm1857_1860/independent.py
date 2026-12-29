#!/usr/bin/env python3
"""Independent exact finite constituent controls, not native large-N dynamics."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd
from random import Random
import json
rng=Random(20261228);C=Counter()
def ck(k,x):
 if not x:raise RuntimeError(k)
 C[k]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def eye(n):return [[F(i==j) for j in range(n)]for i in range(n)]
def T(A):return list(map(list,zip(*A)))
def mul(A,B):return [[dot(a,b) for b in T(B)]for a in A]
def add(A,B):return [[a+b for a,b in zip(x,y)]for x,y in zip(A,B)]
def sub(A,B):return [[a-b for a,b in zip(x,y)]for x,y in zip(A,B)]
def scale(A,t):return [[a*t for a in x]for x in A]
def power(A,p):
 z=eye(len(A))
 for _ in range(p):z=mul(z,A)
 return z
def norm(A):return sum(a*a for row in A for a in row)
def ortho(n):
 v=[F(rng.randrange(1,9)) for _ in range(n)]; d=dot(v,v)
 return [[F(i==j)-2*v[i]*v[j]/d for j in range(n)]for i in range(n)]
# TRACE1857 explicit whole-shift guarded words; both boundaries and all words.
for m in range(8,81,3):
 p=m//8;ell=3*m//4
 ck('two-sided integer guard',p>=1 and 2*p+ell-1<=m-1)
 # Exhaust short lengths, sample longer words.
 for j in range(ell):
  for l in range(min(p,5)+1):
   for ww in product((-1,1),repeat=l):
    pos=p+j;ok=True
    for d in ww:
     pos+=d
     if not 0<=pos<m:ok=False;break
    ck('all-word guarded shift exact',ok and pos==p+j+sum(ww))
    if sum(ww)==0:ck('balanced word exact on interior',pos==p+j)
  if p>5:
   for _ in range(10):
    ww=[rng.choice((-1,1))for _ in range(p)];pos=p+j
    for d in ww:pos+=d;ck('sample longer guard never hits exterior',0<=pos<m)
    ck('long word signed displacement',pos==p+j+sum(ww))
 for t,u in product(range(-p,p+1),repeat=2):
  # exact overlap count of the two padded translates
  count=sum(1 for j in range(ell) if 0<=j+u-t<ell)
  ck('buffered cross Gram rank',count==max(0,ell-abs(u-t)))
# Explicit unbounded amplification even if R and R* vanish on straight orbit.
for d in [5,17,101]:
 a=F(d*d-1,d*d+1);b=F(2*d,d*d+1)
 D=[[F(0)]*4 for _ in range(4)];D[1][0]=a;D[1][2]=b
 R=[[F(0)]*4 for _ in range(4)];R[3][2]=d*d
 V=add(D,R);e1=[[F(i==1)]for i in range(4)]
 ck('Pythagorean contraction row',a*a+b*b==1)
 ck('perturbation kills straight and adjoint raw columns',all(R[i][j]==R[j][i]==0 for i in range(4)for j in [0,1]))
 ck('unbounded mixed-word amplification negative control',norm(sub(mul(mul(V,T(V)),e1),mul(mul(D,T(D)),e1)))==(b*d*d)**2)
# exact Schwarz defect compression identity with dense rational orthogonal D, varying rank
for n in range(3,8):
 for _ in range(10):
  D=ortho(n);U=ortho(n)
  for k in range(1,n):
   Z=[row[:k]for row in U];B=mul(mul(T(Z),D),Z);P=mul(Z,T(Z))
   left=sub(mul(mul(T(Z),mul(T(D),D)),Z),mul(T(B),B))
   E=mul(sub(eye(n),P),mul(D,Z))
   ck('exact compression Schwarz outgoing Gram',left==mul(T(E),E))
# TRACE1858 positive Toeplitz Gram, noncommuting compressed correlations; singular boundary.
for n in range(3,7):
 for _ in range(3):
  U=ortho(n);V=ortho(n)
  for k in range(1,n):
   E=[row[:k]for row in V];h=5
   hist=[mul(power(U,s),E)for s in range(h+1)]
   moms=[mul(T(E),x)for x in hist]
   for i,j in product(range(h+1),repeat=2):
    ck('Toeplitz exact two-date Gram',mul(T(hist[i]),hist[j])==(moms[j-i]if j>=i else T(moms[i-j])))
   # explicit norm preservation of finite-history shift, including linear dependence
   for _ in range(5):
    cs=[[F(rng.randrange(-3,4))]for _ in range(h*k)]
    def combo(start):
     out=[[F(0)]for _ in range(n)]
     for j in range(h):out=add(out,mul(hist[j+start],cs[j*k:(j+1)*k]))
     return out
    ck('singular Gram shift norm preservation',norm(combo(0))==norm(combo(1)))
# uneven integer horizon/minimax guards. Ratios beta=.7, a=1, alpha=.5.
for L in range(128,5000,11):
 hmax=L//16;eta=F(3,80)
 for h in {1,2,hmax,max(1,hmax//2)}:
  s=min(h,int(eta*L))
  if s<1:continue
  x=F(7,10)*L/(2*s);n=2*((x.numerator+x.denominator-1)//x.denominator)
  ck('even native observation clock', F(7,10)*L<=n*s<L and n*s%2==0 and 1<=s<=h)
  ck('uniform horizon comparability',s>=F(1,3)*h and n+1<=3*L/s)
# TRACE1859 finite scalar path count, all-positive tail and exact defect moment telescope.
for n in range(2,170):
 for h in range(1,n+3):
  components=[len(range(j,n,h))for j in range(min(h,n))]
  ck('nilpotent step path length exact',max(components)==(n+h-1)//h and sum(components)==n)
  if h>=n:ck('missing lag degree full-loss',all(c==1 for c in components))
# Rational contraction via partial shift has exact defect F, choose basis mixtures.
for n in range(3,13):
 for q in range(1,n+1):
  # forward nilpotent shift with integer unit entries
  def d(v):return [F(0)]+v[:-1]
  x=[F(i+1)for i in range(n)];z=dot(x,x);hist=[x]
  for _ in range(n+6):hist.append(d(hist[-1]))
  # F projects onto the last site, so y_j is scalar.
  y=[v[-1]for v in hist];B=sum(y[j]**2 for j in range(q))
  ck('exact defect mass telescopes',B==z-dot(hist[q],hist[q]))
  for s in range(1,n+5):
   ck('all-lag exact bilinear telescope',dot(x,hist[s])==sum(y[j]*y[j+s]for j in range(q))+dot(hist[q],hist[q+s])) if q+s<len(hist) else None
   if q==n:
    ck('exact terminal-zero finite polynomial coefficient',dot(x,hist[s])==sum(y[j]*y[j+s]for j in range(max(0,n-s))))
# TRACE1860 41-adic arithmetic
L=[[3,-4],[-2,3]];I=[[1,0],[0,1]]
def mmod(A,q):return [[a%q for a in row]for row in A]
def mpow(A,n,q=None):
 z=I;z=[r[:]for r in z]
 while n:
  if n&1:z=mul(z,A);z=mmod(z,q)if q else z
  A=mul(A,A);A=mmod(A,q)if q else A;n//=2
 return z
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
D=scale(sub(mpow(L,5),I),F(1,41))
ck('exact 41 lift matrix',D==[[82,-116],[-58,82]]and det(D)==-4)
ck('nonfive determinant residues',[det(sub(mpow(L,s),I))%41 for s in range(1,5)]==[37,9,9,37])
for v in range(8):
 Q=41**(v+2)
 for u in [1,2,3,7,40,42,87]:
  M=sub(mpow(L,5*41**v*u,Q),I);factor=41**(v+1)
  ck('exact top primary exponent divisibility',all(x%factor==0 for row in M for x in row))
  E=[[x//factor%41 for x in row]for row in M]
  ck('exact top primary exponent invertible',det(E)%41!=0 and E==mmod(scale(D,u),41))
for j in range(1,5):
 q=41**j
 for _ in range(300):
  a=[rng.randrange(q),rng.randrange(q)]
  if not any(x%41 for x in a):continue
  if j==1:
   ck('order-41 orbit nonzero',any(a))
  else:
   shift=sub(mpow(L,5*41**(j-2),q),I)
   b=[dot(row,a)%q for row in shift]
   ck('exact last-order displacement 41',all(x%(q//41)==0 for x in b) and any(x!=0 for x in b))
# Exhaust modular polynomial preimage identity in a CRT toy finite torus with
# 41-primary component, prime-to-41 component; use exact direct enumeration.
q=41*3
def mv(A,x):return tuple(dot(row,x)%q for row in A)
pts=list(product(range(q),repeat=2))
H={x for x in pts if all(v%3==0 for v in x)}
for coeff in [(1,),(-1,1),(1,1),(2,-1),(1,-6,1),(2,0,1),(-1,0,0,1)]:
 A=[[0,0],[0,0]]
 for j,c in enumerate(coeff):A=add(A,scale(mpow(L,j,q),c))
 A=mmod(A,q);K={x for x in pts if mv(A,x)==(0,0)}
 pre={x for x in pts if mv(A,x) in H}
 # use explicit projection into prime-to-41 part via CRT idempotent.
 e=41*pow(41,-1,3)
 for x in pts:
  other=tuple((e*v)%q for v in x)
  ck('CRT polynomial primary preimage', (x in pre)==(other in K))
 ck('primary preimage cardinality formula',len(pre)==len(K)*len(H)//len(K&H))
# Companion carry bound tested on actual rational periodic orbits: digit mean
# and primary-shift mean through polynomial relation, using full orbit period.
def wrap(x,q):return (x+q//2)%q-q//2
for q in [41,123,169]:
 for _ in range(12):
  a=tuple(rng.randrange(q)for _ in range(2));orb=[a];z=mv(mmod(L,q),a) if q==123 else tuple(dot(row,a)%q for row in L)
  while z!=a and len(orb)<4*q*q:
   orb.append(z);z=tuple(dot(row,z)%q for row in L)
  if z!=a:continue
  ds=sum(max(abs(wrap(x,q))for x in b)for b in orb)
  sig=0
  for i,b in enumerate(orb):
   u=[wrap(x,q)for x in b];nxt=[wrap(x,q)for x in orb[(i+1)%len(orb)]];digits=[a-dot(row,u)for row,a in zip(L,nxt)]
   ck('exact centered digit divisible by modulus',all(d%q==0 for d in digits))
   ck('centered carry bound',max(map(abs,digits))<=4*q)
   sig+=int(any(digits))
  ck('integer orbit cyclic carry lower',sig*q<=8*ds)
# sparse determinant count and growing-list/cardinality budgets at finite integer h.
for h in range(1,18):
 for _ in range(40):
  coeff=[rng.choice([-1,0,0,1]) for _ in range(h+1)];B=sum(map(abs,coeff))
  if B==0:continue
  P=[[0,0],[0,0]]
  for i,v in enumerate(coeff):P=add(P,scale(mpow(L,i),v))
  # lambda<6 gives a simple exact outward determinant bound.
  ck('integer polynomial determinant bound',abs(det(P))<=B*B*6**h)
  ck('rank-two module reconstruction',P[0][1]%(-4)==0 and P[1][0]*2==P[0][1] and P[0][0]==P[1][1])
  if det(P)==0:ck('irreducible rank-two singular map is zero',all(a==0 for row in P for a in row))
for j in range(20):
 A0=mul(mpow(L,j),add(sub(mpow(L,2),scale(L,6)),I))
 ck('minimal polynomial multiple zero-map exclusion',det(A0)==0 and all(a==0 for row in A0 for a in row))
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(sorted(C.items())),'native_asymptotic_simulated':False,'arithmetic':'exact integers and Fraction'},sort_keys=True))
