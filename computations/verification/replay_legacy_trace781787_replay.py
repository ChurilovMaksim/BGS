if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import permutations, combinations
from math import comb, gcd
import sympy as s
# 781 independent weighted long Green identity, direct constrained elimination.
ctr=0
for n in range(2,6):
 c=tuple(range(1,n))+(0,)
 mu=[Q(1,2+i) for i in range(n)]
 def mat(c):
  return s.Matrix(n,n,lambda i,j:int(c[i]==j))
 B=s.diag(*mu)*mat(c)
 for seq in permutations(range(1,n)):
  path=(0,)+seq;t=[0]*n
  for i in range(n):t[path[i]]=path[(i+1)%n]
  sigma=[0]*n
  for i in range(n):sigma[c[i]]=t[i]
  P=mat(sigma); A=P*B; E=s.eye(n)
  D=P-E
  orig=(E-B)*(E-A).inv()*D
  for k in range(1,n+1):
   for L in combinations(range(n),k):
    U=s.zeros(n,k); S=s.zeros(n,k)
    for j,i in enumerate(L):
      U[i,j]=S[i,j]=1
    for j,i0 in enumerate(L):
      i=i0
      while c[i] not in L:
       U[c[i],j]=U[i,j]/mu[i];S[c[i],j]=S[i,j]*mu[i];i=c[i]
    # propagation starts on short arcs, not long; backwards from next long
    U=s.zeros(n,k);S=s.zeros(n,k)
    for j,i in enumerate(L):
     U[i,j]=S[i,j]=1
    for i in range(n):
     if i in L:continue
     j=i;prod=Q(1)
     while j not in L:prod*=mu[j];j=c[j]
     U[i,L.index(j)]=prod;S[i,L.index(j)]=1/prod
    def reduced(pi):
     T=s.zeros(k,k)
     for row,i in enumerate(L):
      j=pi[i];prod=Q(1)
      while j not in L:prod*=mu[j];j=pi[j]
      T[row,L.index(j)]=prod
     return T
    DL=s.diag(*(mu[i] for i in L)); b=DL*reduced(c); a=DL*reduced(t)
    I=s.eye(k)
    paired=(I-b)*b.inv()*(I-a).inv()*(a-b)
    assert S.T*orig*U==paired
    assert paired.det()==(a*b.inv()-I).det()
    ctr+=1
print('781 exact direct constrained matrix checks',ctr)
# 782 all exceptional Weyl labels modulo 7, raw Fourier axis folding.
T=s.Matrix([[3,2],[4,3]])
for m in range(1,25):
 A=T**m-s.eye(2)
 assert sum(all(x%7==0 for x in A*s.Matrix([q,p])) for q in range(7) for p in range(7))==(49 if m%3==0 else 1)
# 783 pressure coefficients and Cauchy remainder, two-gate denominator.
for a,b,c in [(248957777600,-224,Q(972491317,4000000)),(23527200,-224,Q(735211,32000000)),(248951192800,0,Q(311188991,1280000))]:
 assert Q(a+2*b,64*4000**2)==c
assert Q(12,100)*Q(1,10**61)**3/(1-Q(1,10**61))<Q(2,10**184)
# 784 coefficient residue Taylor flatness.
def mul(a,b):
 c={}
 for i,x in a.items():
  for j,y in b.items():c[i+j]=c.get(i+j,0)+x*y
 return c
def powp(a,b):
 p={0:Q(1)}
 for _ in range(b):p=mul(p,a)
 return p
cnt=0
for K in range(2,15):
 f={i:Q(K-abs(i),K*K) for i in range(1-K,K)}
 g={i:-v for i,v in f.items()};g[0]+=1
 for r in range(1,6):
  p={}
  for b in range(r,2*r):
   for i,v in mul(powp(f,b),powp(g,2*r-1-b)).items():p[i]=p.get(i,0)+comb(2*r-1,b)*v
  for d in range(K):
   for j in range(2*r):
    assert sum(v*i**j for i,v in p.items() if i%K==d)==(Q(1,K) if j==0 else 0)
    cnt+=1
print('782 exceptional stabilizers; 783 pressure coefficient and tail; 784 residue moments',cnt)
# 785 Fejer moment and optimal block exponential exponents exact rational symbolic coefficients.
for H in range(2,100):
 assert sum(2*Q(H-j,H)*j*j for j in range(1,H))==Q(H*(H*H-1),6)
for Y in range(1,101):
 # log Y/log X parameter y in [0,1]
 y=Q(Y,100)
 assert Q(2,3)*(2+y)-2<=0
 assert (2+y)-y-2==0
# 786 exact arithmetic endpoint and bare divisor sum bound.
N=41**25
assert Q(N*N,10**80)<Q(9,2) and N>10**38 and 4100*3**18<5*N
assert (1500*3**18)**2<10**38<N
assert Q(99,100)**2*Q(142592,6724)>20
assert Q(1,41)+Q(40,1681)+Q(42,205)+Q(40,1681)<Q(8,15)**2
assert (Q(8,15)+Q(1,100))**2<Q(1,3)
S=s.Matrix([[3,4],[2,3]])
assert ((S**5-s.eye(2))/41).det()==-4
for n in range(1,4):
 N=41**n
 for m in [1,5,10,15,205,410,8405]:
  d=1
  if m%5==0:
   k=m//5;j=1
   while k%41==0:j+=1;k//=41
   d=41**min(n,j)
  assert d*d==1+sum(41**(2*j)-41**(2*j-2) for j in range(1,n+1) if m%(5*41**(j-1))==0)
# 787 exponent guards and exact cyclic visits for permutation subspaces.
for gamma in [Q(1,8),Q(1,10),Q(1,100)]:
 assert 3*gamma/4-gamma<0
assert Q(7,2)*Q(2,7)==1 and 6*Q(2,7)-2<0
cnt=0
for n in range(2,8):
 for pi in permutations(range(n)):
  if n>5 and pi[0]!=0:continue
  for k in range(1,n):
   for m in range(1,2*n+1):
    c=0; full=0
    for i in range(n):
     x=i; visit=False
     for _ in range(m):visit|=x<k;x=pi[x]
     if x==i:full+=1;c+=visit
    # determinant Schur log combinatorial coefficient, m/k' visits.
    rooted=Q(0)
    for i in range(k):
     x=i;visits=0
     for _ in range(m):visits+=x<k;x=pi[x]
     if x==i:rooted+=Q(m,visits)
    assert rooted==c
    cnt+=1
print('785 Fejer and exponent; 786 finite endpoints; 787 cyclic visit identities',cnt)
