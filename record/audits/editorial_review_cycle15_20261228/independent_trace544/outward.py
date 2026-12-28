"""Integer outward interval primitives from prior independent TRACE674 check; scale tightened."""
from fractions import Fraction as F
from math import factorial,isqrt
from functools import lru_cache
import json,argparse
S=10**95

def check(ok,msg):
    if not ok:raise ArithmeticError(msg)

def ceil(a,b):return -((-a)//b)
class I:
    __slots__=('l','u')
    def __init__(self,x=0,y=None,raw=False):
        if raw:self.l,self.u=x,y
        else:
            a=F(x);b=F(x if y is None else y);self.l=a.numerator*S//a.denominator;self.u=ceil(b.numerator*S,b.denominator)
        check(self.l<=self.u,'ordered interval')
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I(a.l+b.l,a.u+b.u,True)
    __radd__=__add__
    def __neg__(a):return I(-a.u,-a.l,True)
    def __sub__(a,b):return a+(-b if isinstance(b,I) else I(-b))
    def __mul__(a,b):
        if not isinstance(b,I):
            q=F(b);v=[a.l*q.numerator,a.u*q.numerator]
            return I(min(v)//q.denominator,ceil(max(v),q.denominator),True)
        p=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(p)//S,ceil(max(p),S),True)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,I):
            q=F(b);check(q>0,'strict positive rational divisor');return a*(1/q)
        check(b.l>0,'strict positive divisor interval')
        xs=[(S*x,y) for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(x//y for x,y in xs),max(ceil(x,y) for x,y in xs),True)
    def sqrt(a):
        check(a.l>=0,'nonnegative sqrt interval')
        l=isqrt(a.l*S);u=isqrt(a.u*S)
        return I(l,u+(u*u<a.u*S),True)
    def text(a):return [str(F(a.l,S)),str(F(a.u,S))]
    def inside(a,l,u):return F(a.l,S)>l and F(a.u,S)<u

def atan_inv(b,n):return sum(F((-1)**j,(2*j+1)*b**(2*j+1)) for j in range(n))
# Alternating exact rational bounds for Machin identity.
pi_lo=16*atan_inv(5,40)-4*atan_inv(239,21)
pi_hi=16*atan_inv(5,41)-4*atan_inv(239,20)
check(F(3)<pi_lo<pi_hi<F(4),'Machin bounds')
pi=I(pi_lo,pi_hi)

@lru_cache(None)
def sincos(r,M):
    check(0<=r<=M,'angle in [0,pi]')
    if r==0:return I(0),I(1)
    if r==M:return I(0),I(-1)
    x=pi*r/M;xx=x*x;s=I(0);c=I(0);ps=x;pc=I(1)
    for j in range(28):
        s+=ps*F((-1)**j,factorial(2*j+1));c+=pc*F((-1)**j,factorial(2*j))
        ps=ps*xx;pc=pc*xx
    rs=I(F(4**56,factorial(56))).u;rc=I(F(4**55,factorial(55))).u
    return s+I(-rs,rs,True),c+I(-rc,rc,True)

class Z:
    __slots__=('re','im')
    def __init__(self,re=0,im=0):
        self.re=re if isinstance(re,I) else I(re);self.im=im if isinstance(im,I) else I(im)
    def __add__(self,other):return Z(self.re+other.re,self.im+other.im)
    def __mul__(self,other):
        if isinstance(other,Z):return Z(self.re*other.re-self.im*other.im,self.re*other.im+self.im*other.re)
        return Z(self.re*other,self.im*other)
    def __truediv__(self,other):return Z(self.re/other,self.im/other)
    def conj(self):return Z(self.re,-self.im)
    def abs2(self):return square(self.re)+square(self.im)
    def text(self):return {'real':self.re.text(),'imag':self.im.text()}

def square(a):
    lo=0 if a.l<=0<=a.u else min(a.l*a.l,a.u*a.u)
    hi=max(a.l*a.l,a.u*a.u)
    return I(lo//S,ceil(hi,S),True)

def overlap(a,b):return a.l<=b.u and b.l<=a.u

@lru_cache(None)
def root(k,n):
    """Enclose exp(2 pi i k/n); reduce angle to [0,pi] by conjugation."""
    k%=n
    if 2*k>n:return root(n-k,n).conj()
    s,c=sincos(2*k,n)
    return Z(c,s)
