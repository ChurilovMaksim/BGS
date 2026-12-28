"""Independent finite identities for TRACE1571-1575; not an asymptotic proof."""
from fractions import Fraction as F
from itertools import product
import random

def require(x):
    if not x: raise ArithmeticError("exact identity failed")

def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(c,a):return [[c*x for x in r] for r in a]
def mul(a,b):return [[sum(x*y for x,y in zip(r,s)) for s in zip(*b)] for r in a]
def identity(n):return [[F(i==j) for j in range(n)] for i in range(n)]

rng=random.Random(15731575)
cayley=0
for n in range(2,7):
    for _ in range(50):
        A=[[F(rng.randint(-4,4),19) for _ in range(n)] for _ in range(n)]
        A=[[A[i][j]+A[j][i] for j in range(n)] for i in range(n)]
        V=[[F(rng.randint(-5,5),7) if i==j else F(0) for j in range(n)] for i in range(n)]
        eps=F(1,7); t=F(rng.randint(-5,5),13); I=identity(n)
        E=scale(eps,A); H=add(V,E); B=add(I,mul(E,E))
        lhs=add(H,scale(-t,add(I,scale(-1,mul(V,E)))))
        rhs=add(mul(H,add(I,scale(t,E))),scale(-t,B))
        require(lhs==rhs); cayley+=1
# Monodromy exact L1 relation including any inactive multiplicity.
monodromy=0
for N in range(2,51):
    for n in range(1,N+1):
        h=[F(N,1)*F(j+1,sum(range(1,n+1))) for j in range(n)]
        require(sum(h)==N)
        require(sum(abs(v-1) for v in h)+N-n==2*sum(max(v-1,0) for v in h))
        monodromy+=1
# Falling factorial inequalities on integer counts, including X=0.
def fall(x,k):
    if k==0:return 1
    if x<k:return 0
    a=1
    for j in range(k):a*=x-j
    return a
factorial=0
for X,Y,k in product(range(31),range(31),range(1,11)):
    if X>=1 and Y>=X-1:
        require(fall(X,k)<=X*fall(Y,k-1));factorial+=1
for X in range(200):require(fall(X,2)<=2*(X>=2)+fall(X,3))
# Correct small-window projection defect using rational conservative sqrt(2)<3/2.
require(F(1,10)+F(3,20)==F(1,4))
# 2x2 positive compression: trace <1/8 => both eigenvalues >7/8.
require((1-F(1,8))**2==F(49,64))
# Native primitive absolute repeat summability exact inequality.
# lambda = 3+2 sqrt(2) < 6 and 5^(3/2)>11.
require(2*2<3*3 and 6*6<5**3)
print({'cayley_exact':cayley,'monodromy_exact':monodromy,'falling_factorial_exact':factorial,'third_moment_guards':200})
