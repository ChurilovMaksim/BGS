"""Exact finite cardinal-spline moment and residue checks."""
from fractions import Fraction as F
from math import comb,factorial,gcd
from collections import defaultdict
def phi(x,P=6):
    return sum((-1)**j*comb(P,j)*max(F(0),x+F(P,2)-j)**(P-1) for j in range(P+1))/factorial(P-1)
def require(t):
    if not t: raise AssertionError('moment identity')
moments=[]
for a in range(100):
    t=F(a,100)
    w=[(F(b)+t,phi(F(b)+t)) for b in range(-4,5)]
    require(all(v>=0 for _,v in w))
    ms=tuple(sum(v*x**k for x,v in w) for k in range(5))
    require(ms==(F(1),F(0),F(1,2),F(0),F(7,10)))
    moments.append(ms)
count=0
for k in range(2,15):
    P=100-7*k; g=gcd(k,P); Q=P//g
    for M in range(P):
      pre=[a for a in range(100) if a%g==M%g]
      require(len(pre)==100//g)
      for a in pre:
        d=a-k*((7*a+99)//100)
        require(sum(1 for z in range(Q) if (M+k*z-d)%P==0)==1)
        count+=1
print('PASS: 100 spline moment vectors and',count,'residue congruences')
# Independently verify all conditioned Z moments through degree four
# by exact integer convolution rather than enumerating shift tuples.
from collections import Counter
Z=Counter({0:1})
for k in range(2,15):
    P=100-7*k; Q=P//gcd(k,P)
    for sgn in (1,1,1,-1,-1,-1):
        nxt=Counter()
        for z,c in Z.items():
            for j in range(Q):
                nxt[z+sgn*j]+=c
        Z=nxt
allmom=[sum(c*z**j for z,c in Z.items()) for j in range(5)]
n=0
for k in range(2,15):
    P=100-7*k; Q=P//gcd(k,P)
    for r in range(Q):
        for j in range(5):
            restricted=sum(c*z**j for z,c in Z.items() if z%Q==r)
            require(restricted*Q==allmom[j]); n+=1
print('PASS: exact conditioned Z moments on',n,'residue-degree cases; support',len(Z))
