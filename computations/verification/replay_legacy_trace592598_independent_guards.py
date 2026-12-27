if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
import random
# Coarea exact determinant identity for linear model independent of source scripts.
L=(3,-4,-2,3);I=(1,0,0,1)
mm=lambda A,B:tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
mv=lambda A,v:(A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
sub=lambda A,B:tuple(x-y for x,y in zip(A,B))
add=lambda A,B:tuple(x+y for x,y in zip(A,B))
det=lambda A:A[0]*A[3]-A[1]*A[2]
P=[I]
for _ in range(120):P.append(mm(P[-1],L))
count=0
for k in range(1,50):
 for ell in range(1,50):
  if k==ell:continue
  assert det(sub(P[k],P[ell]))==det(sub(P[abs(k-ell)],I));count+=1
print('exact mixed-lag determinant',count)
# all chronological source reconnection offsets and switches independent explicit word.
count=0
for m in range(8,50):
 for k in range(2,m-2):
  for ell in range(1,min(k,m-k-1)):
   for C in range(k+1,m-ell):
    D=C+ell;Q=0;n=k-ell
    W=list(range(k));X=list(range(k,C));Wp=list(range(C,D));Z=list(range(D,m))
    word=W+Z+Wp+X;T=len(W)+len(Z)
    assert word[T]==C
    assert (T+(C-n))%m==0 and (T+C)%m==n
    assert all((word[j]-j)%m==(C-n)%m for j in range(k,T))
    assert all((word[j]-j)%m==C%m for j in range(T+ell,m))
    count+=1
print('exact once-counting offset schedules',count)
# four wedge arithmetic and narrow patch margin; rational fixture grid
wedge=lambda a,b:a[0]*b[1]-a[1]*b[0]
count=0
for x,y,v,t in product(range(-2,3),repeat=4):
 for r1,r2 in product((5,7,11),repeat=2):
  U=(F(x),F(y));V=(F(v),F(t))
  W=((0,t-F(y,r2)),(F(v,r1),y),(0,F(y,r1)-t),(-F(v,r2),-y))
  jumps=((-v,-t),(-x,-y),(v,t),(x,y))
  out=-sum(wedge(a,b) for a,b in zip(W,jumps))/2
  assert out==-x*y-v*t+F(v*y,r1)+F(v*y,r2);count+=1
print('exact ribbon identities',count)
d=F(1);gamma=F(1,4);delta=-F(49,100);lag=F(1,20);norm=2+4*delta
vals=[1+(2+gamma)*delta,delta+3*lag,1+2*delta+gamma*(delta+2*lag),F(1,2)+delta+gamma*(delta+2*lag),gamma*delta]
assert norm==F(1,25)
assert vals[:4]==[-F(41,400),-F(17,50),-F(31,400),-F(35,400)]
assert all(x+norm<=-F(3,100) for x in vals)
assert F(1,2)+(1+gamma)*(delta+lag)==-F(1,20)
assert F(1,2)+2*(delta+lag)==-F(19,50)
print('exact power-width exponents',vals)
# exact winding telescoping at arbitrary integer v,w; no simulated hyperbolic orbit claim.
count=0;rng=random.Random(598)
for _ in range(3000):
 a,b,c,d=(rng.randrange(1,21) for _ in range(4));p=a+b;q=b+c;T=a+b+c;m=T+d
 v,w=(tuple(rng.randrange(-8,9) for _ in range(2)) for _ in range(2))
 jumps={c:tuple(-x for x in w),q:tuple(-x for x in v),T:w,m:v}
 accum=(0,0)
 for j in range(1,m+1):accum=add(mv(L,accum),jumps.get(j,(0,0)))
 lhs=add(mv(sub(P[m],I),v),accum)
 rhs=mv(P[m-T],sub(mv(mm(P[a],sub(P[q],I)),v),mv(sub(P[p],I),w)))
 assert lhs==rhs;count+=1
print('exact winding polynomials',count)
