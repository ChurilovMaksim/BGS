if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import defaultdict,Counter
from math import gcd
import sympy as S
p=41
C=S.Matrix([[3,2],[4,3]])
V=[(9,0),(-9,0),(8,1),(8,-1),(-8,1),(-8,-1)]
orbits=[{tuple(int(c)%p for c in C**d*S.Matrix(v)) for d in range(5)} for v in V]
assert all(len(o)==5 for o in orbits) and len(set.union(*orbits))==30
B=(C**5-S.eye(2))/p
assert all(x.is_Integer for x in B) and int(B.det())%p!=0
def v_p(x):
    if not x:return 100
    j=0
    while x%p==0:x//=p;j+=1
    return j
def modpow(A,m,N):
    R=S.eye(A.rows)
    while m:
        if m&1:R=(R*A).applyfunc(lambda x:x%N)
        A=(A*A).applyfunc(lambda x:x%N);m//=2
    return R
count=0
for n in range(1,4):
 N=p**n
 for m in [1,2,3,4,5,10,40,41,82,205,5*41**2,5*41**3]:
   A=modpow(C,m,N)
   for v in V:
    a=A*S.Matrix(v)-S.Matrix(v)
    order=N//gcd(N,gcd(*(int(x) for x in a)))
    expected=N if m%5 else p**max(0,n-1-v_p(m//5))
    assert order==expected
    count+=1
print('six extreme orbits and exact vertex orders',count)
# Generator Fourier support exact rational pairs
zero=(F(0),F(0))
r={0:F(1)}
for j,k in [(1,F(1,2)),(7,F(-1,2)),(6,F(-1,4)),(8,F(-1,4))]:r[j]=r[-j]=k
coeff={}
for j in range(-9,10):
 a=(F(abs(j)==7,2)+r.get(j,F(0))/10-F(j==0,10),(r.get(j+1,F(0))-r.get(j-1,F(0)))/200)
 if a!=zero:coeff[j,0]=a
 for k in [-1,1]:
    v=r.get(j,F(0))*(1 if j%2==0 else -1)
    z=(v*F(-3,1000),v*F(-4*k,1000))
    if z!=zero:coeff[j,k]=z
print("support count",len(coeff)); assert len(coeff)<=52
assert sum(k==0 for j,k in coeff)<=18
assert all(v in coeff for v in V)
assert sum(abs(x)+abs(y) for x,y in coeff.values())<2
print('actual nonzero Fourier modes',len(coeff))
# Prime-power stationary-phase grouping, exact derivative congruence counts
count=0
for m in [2,3,4]:
    h=(m+1)//2; k=m-h
    residues={pow(3+2*17,d,p) for d in range(5)}
    for A,B in [(1,1),(1,2),(1,p),(p,1),(1,4),(2,2)]:
        cnt=sum((A-B*pow(x,-2,p**k))%p**k==0 for x in range(p**h) if x%p in residues)
        if (A%p==0)!=(B%p==0):assert cnt==0
        else:assert cnt<=2*p**(2*h-m)
        count+=1
print('Kloosterman stationary congruence',count)
# exact residue cocycle formula for total alias x=-C^ell y
def om(a,b):return a[0]*b[1]-a[1]*b[0]
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
count=0
for u,w,v in product(product(range(3),repeat=2),repeat=3):
    x=add(u,w); y=tuple(-t for t in x);s=minus(y,v)
    labels=[u,v,w,s]
    c=sum(om(labels[i],labels[j]) for i in range(4) for j in range(i+1,4))
    assert c==2*om(u,v)+om(u,x)-om(v,y)
    count+=1
print('four-block cocycle',count)
# exponent positivity in derivative differencing
for m in range(2,100,2):
    a=F(9,20*m);d=3*m;s=d-2
    eta=(1-a)/s;beta=a/(8*(d+1));theta=a/(8*s)
    assert a-beta-eta-theta>0
    assert 1-(d+1)*beta-s*(eta+theta)==3*a/4
    assert -a-s*beta+beta+s*theta<0
print('subgroup differencing margins',49)
# elementary sparse multiplicative Bessel with a 2x2 flat orthogonal rational example
W=S.Matrix([[F(3,5),-F(4,5)],[F(4,5),F(3,5)]])
mu=F(4,5);count=0
for i,j in product(range(2),repeat=2):
 for x in [S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([F(3,5),F(4,5)])]:
    assert x[i]**2+(W*x)[j]**2<=1+mu
    count+=1
print('multiplicative sparse Bessel',count)
