from itertools import product
from fractions import Fraction as F
import random,sys,math
rng=random.Random(19811982);count=0
def ck(p):
 global count
 if not p:raise ArithmeticError(f'check {count} failed')
 count+=1
# Exact nearest-neighbor quadratic cocycle on residue cosets.
for K,h in [(3,1),(3,3),(5,5),(9,3),(15,3),(7,7),(11,1),(41,1)]:
 N=K*h
 for _ in range(30):
  d=5;ys=[0]+[rng.randrange(N) for i in range(d-2)]+[0];free=[1,2,3]
  coeff=[(ys[i-1]+ys[i+1]-6*ys[i])%K for i in free]
  g=math.gcd(K,h,*coeff)
  omega=rng.choice([a for a in range(1,N) if math.gcd(a,N)==1])
  def q(a):return omega*(sum(a[i]*a[i+1] for i in range(d-1))-3*sum(t*t for t in a))
  for z0 in product(range(min(K,4)),repeat=len(free)):
   z=[0,*z0,0];y=[a+h*b for a,b in zip(ys,z)]
   diff=q(y)-q(ys);rhs=omega*(sum(a*b for a,b in zip(coeff,z0))+h*(sum(z[i]*z[i+1] for i in range(d-1))-3*sum(t*t for t in z)))
   ck(diff%h==0);ck((diff//h-rhs)%K==0);ck((diff//h)%g==0)
  # exact character annihilator equivalence for linear-only harmonic
  for l in range(K):
   ck(((l*h)%K==0 and all((l*a)%K==0 for a in coeff))==((l*g)%K==0))
# pair Gauss orthogonality incidence count and anchor determinant.
for K in (3,5,9,15,25,27,41):
 for b in range(K):
  c=sum(b*(a-a2)%K==0 for a,a2 in product(range(K),repeat=2))
  ck(c==K*math.gcd(b,K))
  if b:ck(F(c,K*K)<=F(1,3))
 # C=(3,2;4,3), v=(0,1) would determinant 2, unit at all odd K.
 for _ in range(80):
  x,y=rng.randrange(K),rng.randrange(K);u=(2*x)%K;v=(3*x+y)%K
  xx=u*pow(2,-1,K)%K;yy=(v-3*xx)%K
  ck((x,y)==(xx,yy))
# square-root endpoint quantitative cutoff properties in exact integer arithmetic
for n in range(2,13):
 N=41**n
 for j in range((n-1)//2+1):
  h=41**j;K=N//h;root=math.isqrt(N)
  # floor N^(3/5) via exact integer inequality
  lo,hi=0,N
  while lo+1<hi:
   p=(lo+hi)//2
   if p**5<=N**3:lo=p
   else:hi=p
  M=min(lo,math.isqrt(root*K))
  ck(M**5<=N**3);ck(M*M<=root*K);ck(N**2>=M**3)
  if h*h<N and M>0:ck(M<=K)
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact coset/gcd/anchor/cutoff algebra; no native marked asymptotic or deterministic proof.')
