if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import math, random
from fractions import Fraction as Q
from collections import Counter
# Independent group orbit checks F_p matrix modular, no source script imports.
T=(3,2,4,3)
def mul(a,b,p):return tuple((a[2*i]*b[j]+a[2*i+1]*b[j+2])%p for i in range(2) for j in range(2))
def pw(a,n,p):
 r=(1,0,0,1)
 while n:
  if n&1:r=mul(r,a,p)
  a=mul(a,a,p);n//=2
 return r
primes=[p for p in range(3,10000,2) if all(p%i for i in range(3,math.isqrt(p)+1,2))]
for p in primes:
 eps=1 if p%8 in (1,7) else -1
 assert pw(T,p-eps,p)==(1,0,0,1)
 a,b,c,d=pw(T,p,p);assert ((a-1)*(d-1)-b*c)%p==(-4)%p
E=Q(117,100)*10**48*(10**24+1)*Q(1,10**80)
assert E<Q(2,10**8) and (1+E)**4<Q(10000001,10000000)
print('exact modular prime and literal endpoint checks',len(primes),E)
# integer offset count: every base frequency with every tuple sum leaves N^(2r-2).
cnt=0
for N,r in [(3,1),(3,2),(5,2),(3,3),(7,2)]:
 from itertools import product
 counts=Counter((sum(x[0] for x in tup)%N,sum(x[1] for x in tup)%N) for tup in product(list(product(range(N),repeat=2)),repeat=r))
 assert len(counts)==N*N and set(counts.values())=={N**(2*r-2)}
 cnt+=sum(counts.values())
print('exact deck tuple counts',cnt)
# explicit graph routing arith guards; no float certification relied upon for proof.
ratio=800**2*1601**2*2500**2
assert ratio<10**20 and 1+16*ratio<2*10**21
b=Q(1,10**32); D=2*10**21; eta=b*b/(10**6*27)
assert D*(30000*eta+2*10**6*b+4*10**8*b*b)<Q(1,2)
assert 14*10**6*80000*Q(1,10**16)<Q(1,1000)
assert (5000+7*10**6*Q(1,10**16))**2*80000*Q(1,10**32)<Q(1,1000)
print('exact Schur/Poincare guards',ratio)
# Routing weights checked via modular edge residues and elementary sin lower/triangle
# Exhaustive punctured axis root paths, exact max congestion and length.
cnt=0
for N in range(3,52,2):
 B=(N-1)//2
 wrap=lambda a:(a+B)%N-B
 def leg(v,axis,target):
  d=wrap(target-v[axis]); assert abs(d)<=B
  sign=1 if d>0 else -1
  edges=[]
  for _ in range(abs(d)):
   w=list(v);w[axis]=wrap(w[axis]+sign);w=tuple(w)
   e=(axis,v if sign>0 else w)
   assert (v[1-axis]!=0 and w!=(0,0))
   edges.append(e); v=w
  return v,edges
 first=Counter();second=Counter()
 for k in range(-B,B+1):
  for c in range(-B,B+1):
   if (k,c)==(0,0):continue
   a=0 if abs(c)>=abs(k) else 1
   u,e=leg((k,c),a,B);v,f=leg(u,1-a,B)
   assert v==(B,B);first.update(e);second.update(f);cnt+=len(e)+len(f)
 assert all(n<=3*abs(v[1-axis]) for (axis,v),n in first.items())
 assert all(n<=N*N for n in second.values())
print('exact punctured path steps',cnt)
# Gram distinct midpoint aliases purely integer, including wrap.
cnt=0
for N in range(3,102,2):
 for j in range(N):
  for k in range(j):
   assert (j-k)%N!=0 and (2*(j+k)+3)%(2*N)!=0
   cnt+=1
print('exact adjacent gap nonalias tags',cnt)
