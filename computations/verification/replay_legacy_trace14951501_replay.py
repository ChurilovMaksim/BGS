if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations,product
from math import gcd
from collections import Counter
import sympy as S
# finite arithmetic for pinched chart 2 cycle
count=0
for vals in product(range(-1,2),repeat=4):
    A=S.Matrix(2,2,vals); C=A.T*A; X=A*A.T
    direct=sum(A[a,b]*A[c,b]*A[c,d]*A[a,d] for a,c,b,d in product(range(2),repeat=4) if a!=c and b!=d)
    rhs=S.trace(C*C)-sum(X[i,i]**2+C[i,i]**2 for i in range(2))+sum(x**4 for x in A)
    assert direct==rhs
    count+=1
for k in range(4,101,4):assert gcd(k,1+k//2)==1
print('pinched cycle2 and perfect matching existence',count,25)
# repeated label collision identity on all 4-tuples of Gaussian integer vectors
count=0
for z in product([0,1,-1,1j,-1j,1+1j],repeat=4):
    Z=sum(z);A=sum(x*x.conjugate() for x in z); B=sum(x*x for x in z);C=sum(x*x.conjugate()*x for x in z);D=sum((x*x.conjugate())**2 for x in z)
    rhs=B*Z.conjugate()**2+Z**2*B.conjugate()-B*B.conjugate()+4*A*Z*Z.conjugate()-2*A*A-8*(Z*C.conjugate()).real+6*D
    direct=sum(z[i]*z[j]*(z[l]*z[n]).conjugate() for i,j,l,n in product(range(4),repeat=4) if len({i,j,l,n})<4)
    assert rhs==direct
    count+=1
print('all fourth collision classes',count)
# critical interval strict width and geometric entropy
assert 1/(F(99,100)*F(98,100)*400)<F(1,100)
assert F(25)*F(7,4)/48==F(175,192)<1
assert 1-3*F(3,4)/2==-F(1,8)
for q in range(3,101):
    assert q-F(7,2)*F(49,100)*(q-1)<=-F(q,10)
print('phase period and integer row exponents',98)
# balancing overshoot with exact reciprocal map
count=0
for u,s in product([F(1,100),F(1,7),F(1),F(3),F(112)],repeat=2):
 for lam in [F(5),F(11,2),F(6)]:
    U,V=u,s
    if U>V:
      while U>V:U/=lam;V*=lam
    else:
      while U<V:U*=lam;V/=lam
    assert U*V==u*s and max(U,V)**2<=36*u*s
    count+=1
print('reciprocal first-crossing',count)
# Color arithmetic and rational upper bounds
hist=Counter(); maxD=0; vv=0
for a,b in product(permutations(range(5),3),repeat=2):
    c=(a[2]-a[1],a[0]-a[2],a[1]-a[0]);D=sum(x*y for x,y in zip(c,b))
    maxD=max(maxD,abs(D));vv=max(vv,sum(x*x for x in c));hist[D%3]+=1
assert hist=={0:1008,1:1296,2:1296} and maxD<=16 and vv==26
v=F(1,30000); pi_upper=F(22,7);lam=F(167,500)
assert (52*v+6*v*v)<F(1734,10**6)
assert (2*pi_upper*lam)**2*(52*v+6*v*v)/2<F(3824,10**6)
assert 3600*2*pi_upper*16/30000<13
assert (F(7,16)*F(6,260)*F(2500**3,100**4)*lam)/(1-F(7,400)*lam)<F(11,20)
print('three-cycle color histogram, variance and tail',hist,maxD,vv)
# Exact residual run algebra on finite matrices rank-one plus residual with constant eigenline.
one=S.Matrix([1,1]);nu=S.Matrix([[F(1,2),F(1,2)]])
L=[S.Matrix([[F(j,10),1-F(j,10)]]) for j in range(1,5)]
E=[S.Matrix([[F(j,100),F(j+1,100)],[-F(j,100),-F(j+1,100)]]) for j in range(1,5)]
count=0
for k in [2,3,4]:
  for bits in product([0,1],repeat=k):
    if all(bits):continue
    T=S.eye(2)
    for i,b in enumerate(bits):T=(E[i] if b else one*L[i])*T
    rhs=1
    for i,b in enumerate(bits):
      if not b and bits[(i-1)%k]:
         inds=[];j=(i-1)%k
         while bits[j]:inds.append(j);j=(j-1)%k
         v=one
         for j in reversed(inds):v=E[j]*v
         rhs*= (L[i]*v)[0]
    assert S.trace(T)==rhs
    count+=1
print('finite cyclic residual run trace identities',count)
