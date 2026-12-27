#!/usr/bin/env python3
"""Independent exact rational/surd checks of the clean high-power dyadic interface."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import os
import math
import random
if not __debug__ or os.environ.get('PYTHONOPTIMIZE') not in (None,'','0'):
    raise SystemExit('fail closed: optimized Python forbidden')
def require(ok,msg):
    if not ok: raise AssertionError(msg)
# a+b sqrt(2), with both coefficients rational, exact order.
class S:
    __slots__=('a','b')
    def __init__(self,a=0,b=0): self.a=F(a); self.b=F(b)
    def __neg__(self):return S(-self.a,-self.b)
    def __add__(self,o):
        if not isinstance(o,S):o=S(o)
        return S(self.a+o.a,self.b+o.b)
    def __sub__(self,o):return self+(-o if isinstance(o,S) else -S(o))
    def __mul__(self,o):
        if not isinstance(o,S):o=S(o)
        return S(self.a*o.a+2*self.b*o.b,self.a*o.b+self.b*o.a)
    def sign(self):
        a,b=self.a,self.b
        if a==0:return (b>0)-(b<0)
        if b==0:return (a>0)-(a<0)
        if (a>0)==(b>0):return 1 if a>0 else -1
        v=a*a-2*b*b
        require(v!=0,'nonzero rational sqrt2 collision')
        return (1 if v>0 else -1)*(1 if a>0 else -1)
    def __le__(self,o):return (self-o).sign()<=0
    def __lt__(self,o):return (self-o).sign()<0
    def __abs__(self):return -self if self.sign()<0 else self

@lru_cache(None)
def classify(l):
    a,b=l
    u=abs(S(F(a,2),F(b,4)))
    s=abs(S(F(a,2),-F(b,4)))
    typ='s' if u<=s else 'u'
    r=s if typ=='s' else u
    require(S(F(1,4))<r,'nonzero lattice radius')
    k=0
    while S(2**(k+1))<=r*S(4):k+=1
    weight=F(2**(k+1)) if typ=='s' else F(1,2**(k+1))
    return typ,k,r,weight
@lru_cache(None)
def norm_star(u):
    x,y=u
    t=S(abs(x)); z=S(0,F(abs(y),2))
    return z if t<z else t

def admit(t,k,tt,kk):
    return ((t==tt=='s' and kk-k in (-4,-3,-2)) or
            (t==tt=='u' and kk-k in (2,3,4)) or
            (t=='s' and tt=='u' and abs(kk-k)<=4))

near=far=reverse=nonzero_near=0
maximum_ratio=F(0)
def check_pair(l,u):
    global near,far,reverse,nonzero_near,maximum_ratio
    if l==(0,0):return
    t,k,r,w=classify(l)
    ll=(3*l[0]+2*l[1]+u[0],4*l[0]+3*l[1]+u[1])
    if ll==(0,0):return
    tt,kk,rr,ww=classify(ll)
    x=norm_star(u)
    admitted=admit(t,k,tt,kk)
    if x*S(20)<=r:
        require(admitted,'near block classification'); near+=1
        nonzero_near+=u!=(0,0)
    if admitted:return
    far+=1
    require(r<x*S(20) and rr<x*S(121),'strict far geometry')
    require(S(F(7,10))<x,'nonzero integer jump minimum')
    ratio=ww/w
    if tt==t:
        require(S(ratio)<=x*S(66),'same type ratio')
    elif t=='s':
        require(ratio<=1,'stable to unstable')
    else:
        reverse+=1
        require(r*S(5)<x,'reverse crossing requires cancellation')
        require(rr<x*S(F(26,25)),'reverse output bound')
        require(S(ratio)<=x*x*S(14),'reverse crossing quadratic ratio')
    maximum_ratio=max(maximum_ratio,ratio)
for l in product(range(-7,8),repeat=2):
    for u in product(range(-5,6),repeat=2):check_pair(l,u)
rng=random.Random(20261227)
for i in range(6000):
    l=tuple(rng.randrange(-512,513) for _ in range(2))
    cap=4 if i%2 else 4096
    u=tuple(rng.randrange(-cap,cap+1) for _ in range(2))
    check_pair(l,u)
require(min(near,far,reverse,nonzero_near)>0,'nonvacuity')

# P=20, sigma=4, alpha=19/5, beta=1/5 exact rational margins.
p=20; D=2*10**18; tau=F(1,10**80)
require(176*F(11,4)**36<D,'relative sine generator rational cap')
require(24*D*tau < F(1,100)-F(1,101),'column residual decay')
require(4*D*tau < F(1,605)-F(1,606),'row residual decay')
M=F(66*15*p,152)**p+(14*F(15*p,76)**2)**p+1
Bc=24*D*tau*38*M; Br=4*D*tau*228*M
require(Bc==Br,'asymmetric constants agree')
nearbound=sum((F(1,2**(p*d)) for d in (2,3,4)),F(0))+F(1,2**(2*p))/(1-F(1,2**p))
require(Bc<F(11,10**13),'far bound')
require(nearbound<F(182,10**14),'near bound')
require(F(101,100)*nearbound+Bc<F(1,3*10**11),'strong contraction margin')
# Guard for p=7 fallback proof, exact same geometry but looser constants.
p=7; D=2*10**10
require(176*F(11,4)**18<D,'p7 generator cap')
Bc7=384**7*3*F(21,8)**7*24*D*tau*2*F(45*21,8)**15
Br7=384**7*3*F(21,8)**7*4*D*tau*2*F(45*122,8)**15
require(Bc7<F(1,10**15) and Br7<F(1,10**4),'p7 exact far margins')
nb7=sum((F(1,2**(p*d)) for d in (2,3,4)),F(0))+F(1,2**(2*p))/(1-F(1,2**p))
require(F(1001,1000)*nb7+F(1,10**9)<F(1,8000),'p7 exact contraction')
print(f'PASS exact near={near} (nonzero={nonzero_near}), far={far}, reverse-cross types={reverse}, max base ratio={maximum_ratio}; p7 and p20 exact rational margins')
print(f'p20 near={float(nearbound):.12g}, far={float(Bc):.12g}, total upper with 1% delta={float(F(101,100)*nearbound+Bc):.12g}')
