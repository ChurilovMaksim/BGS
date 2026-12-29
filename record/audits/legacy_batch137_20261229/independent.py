from fractions import Fraction as F
from itertools import product
import random,sys
rng=random.Random(19451946);count=0
def ck(b):
 global count
 if not b:raise ArithmeticError(f'check {count} failed')
 count+=1
# Exact Q(zeta_3), zeta^2=-1-zeta.
z=((F(1),F(0)),(F(0),F(1)),(F(-1),F(-1)))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,k):return a[0]*k,a[1]*k
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]
def con(a):return a[0]-a[1],-a[1]
def tots(xs):
 a=(F(0),F(0))
 for b in xs:a=add(a,b)
 return a
for m in range(1,5):
 G=list(product(range(3),repeat=m));M=len(G)
 def dft(A,w):return scale(tots(scale(z[sum(a*b for a,b in zip(x,w))%3],A[i]) for i,x in enumerate(G)),F(1,M))
 for _ in range(5):
  A=[rng.randrange(10) for x in G]
  B=A.copy();B[0]=rng.randrange(10);delta=F(B[0]-A[0],M)
  Ahat=[dft(A,w) for w in G]; Bhat=[dft(B,w) for w in G]
  for i,w in enumerate(G):
   ck(Bhat[i]==add(Ahat[i],(delta,F(0))))
   ck(Bhat[G.index(tuple(-e%3 for e in w))]==con(Bhat[i]))
  ck(tots(Bhat)==(F(B[0]),F(0)))
  # exact swap
  j=rng.randrange(1,M);C=A.copy();C[0],C[j]=C[j],C[0]
  dd=F(C[0]-A[0],M)
  for i,w in enumerate(G):
   ex=scale(add(z[0],scale(z[sum(a*b for a,b in zip(G[j],w))%3],-1)),dd)
   ck(dft(C,w)==add(Ahat[i],ex))
  # exact activity counts and sign-distinct complement, fixed disjoint blocks
  for d in range(1,m+1):
   for t in (F(0),F(1,3),F(1)):
    ck(sum(t**sum(e!=0 for e in w[:d]) for w in G)==3**(m-d)*(1+2*t)**d)
   k=m//d
   if k:
    exc=0
    for w in G:
     rs=[w[i*d:(i+1)*d] for i in range(k)]
     exc+=any(not any(r) for r in rs) or any(rs[i]==rs[j] or rs[i]==tuple(-e%3 for e in rs[j]) for i in range(k) for j in range(i+1,k))
    ck(F(exc,M)<=F(k*k,3**d))
# Rounded rational phase geometry (turn units, not floating-point angles).
for N in range(3,402,2):
 d=(3*N)//2
 for i in range(17):
  a=F(rng.randrange(10001),10001);h=(a*d+F(1,2))//1
  ck(abs(a-F(h,d))<=F(1,2*d))
  ck((F(h,d)*d).denominator==1)
  spacing=F(N,d)
  ck(F(1,4)<F(5,12)<spacing)
 # canonical exact window evaluation
 t=F(d,N)
 w=16*(1-4*abs(t-F(3,2)))**2
 ck(w==16*(1-F(2,N))**2)
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact Fourier overwrite/swap, activity and rational spectral rounding controls; no native map reconstruction.')
