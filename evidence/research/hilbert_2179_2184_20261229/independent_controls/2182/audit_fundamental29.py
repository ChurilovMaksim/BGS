"""Independent exact/numeric audit on the immutable fundamental29 note (not a proof)."""
from fractions import Fraction as F
from itertools import combinations as cb, combinations_with_replacement as cwr, permutations,product
from math import log,lgamma,pi,comb
from collections import Counter
from hashlib import sha256
from pathlib import Path

def require(t):
 if not t: raise ArithmeticError('independent scientific audit guard failed')
source=Path(__file__).parent.parent/'fundamental/one_spectrum_overcrowding_quantization_and_trace_length_law.md'
require(sha256(source.read_bytes()).hexdigest()=='9e236519304e826da3bf3bc14e7c267dee77a47e785636d7b1ef82ee446b4c6e')
# Test tube implication with closed endpoints, repeated observed labels, tangencies and wraps.
tube=0
for n in (3,4,5):
 circumference=n+1
 for X in cwr(range(circumference),n):
  lift=X+tuple(z+circumference for z in X)
  for shift in range(circumference):
   rec=sorted((z-shift)%circumference for z in X if (z-shift)%circumference<=2)
   for Y in cwr(range(3),len(rec)):
    if max((abs(a-b) for a,b in zip(rec,Y)),default=0)>1:continue
    for k in range(2,len(Y)+1):
     good=any(all(abs(lift[j+t]-lift[j]-(Y[t]-Y[0]))<=2 for t in range(1,k)) for j in range(n))
     require(good);tube+=1
# Exact Walsh projection DPP. Check histogram variance identity, the Janossy TV upper
# bound, and joint->squared block interpolation on each possible 4-point restriction.
def det(M):
 n=len(M)
 if not n:return F(1)
 return sum(((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n)),F())

def law_tv(P,Q):return sum((abs(P.get(k,0)-Q.get(k,0)) for k in set(P)|set(Q)),F())/2
subset=lambda X:[u for k in range(len(X)+1) for u in cb(X,k)]
jan=hermite=color=0
for modes in cb(range(8),3):
 def K(x,y):return F(sum((-1)**((u&(x^y)).bit_count()) for u in modes),8)
 mu={X:det([[K(i,j) for j in X] for i in X]) for X in cb(range(8),3)}
 require(sum(mu.values())==1)
 for sh in (2,3):
  E=(0,1,sh,sh+1);A=E[:2];B=E[2:];J=Counter();P=Counter();Q=Counter()
  for X,v in mu.items():
   a=tuple(x for x in A if x in X);b=tuple(x for x in B if x in X);J[(a,b)]+=v;P[a]+=v;Q[b]+=v
  prod={(a,b):va*vb for a,va in P.items() for b,vb in Q.items()};tv=law_tv(J,prod);bound=F()
  for xs in subset(E):
   def interp(t):return det([[K(x,y)*(1 if (x in A)==(y in A) else t) for y in xs] for x in xs])
   require(interp(F(-1,3))==interp(F(1,3)));hermite+=1
   bound+=2**len(xs)*abs(interp(1)-interp(0))/2
  require(tv<=bound);jan+=1
  for mask in range(16):
   c=lambda z,f: (mask>>sum(1<<(x-f) for x in z))&1
   diff=sum((w for (a,b),w in J.items() if c(a,0)==c(b,sh)),F())-sum((w for (a,b),w in prod.items() if c(a,0)==c(b,sh)),F())
   require(abs(diff)<=tv);color+=1
# Second-order normalization: independent product sum, direct minimization vs root inversion.
saddle=prodchecks=0
for b in (0.03,1,18):
 A=log(8/(pi*b))-1.5
 for k in (3,5,17,51,200,600):
  phi= -k*(k-1)*log(2*pi)-k*k*log(b)+2*sum(lgamma(j+1) for j in range(1,k))+sum(2*log(2*j+1)+4*(lgamma(2*j+1)-2*lgamma(j+1)) for j in range(k))
  require(abs(phi-k*k*(log(k)+A))<12*k*log(k+1));prodchecks+=1
 for p in (1,1.5,8):
  for S in (1e3,1e6,1e12,1e18,1e30):
   lam=log(1.5*p*S)+3*A+1.5
   lo,hi=0.0,max(1000,lam+1)
   for _ in range(200):
    z=(lo+hi)/2
    if z+log(z)<lam:lo=z
    else:hi=z
   u=(lo+hi)/2;s=(1.5*p*S/u)**(1/3);g=lambda x:x*x*(log(x)+A)+p*S/x
   require(abs(g(s)-s*s*(u-.5))<=1e-12*max(1,abs(g(s))))
   require(g(s*(1-1e-5))>=g(s) and g(s*(1+1e-5))>=g(s));saddle+=1
print(dict(closed_tube=tube,even_offblock_interpolants=hermite,exact_janossy_tv=jan,categorical_collision=color,product_refinement=prodchecks,saddles=saddle))
