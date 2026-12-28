#!/usr/bin/env python3
"""TRACE1611 native finite neutral aperture and primary-axis frequency separation.
Exact rational/outward arithmetic, not a spectral simulation or proof of the imported Poincare bound."""
from fractions import Fraction as Q
from math import factorial,isqrt
import argparse,json,hashlib
S=10**75
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def ceil(x):return -((-x.numerator)//x.denominator)
class I:
    def __init__(self,a=0,b=None):
        if b is None:b=a
        self.l=Q(a*S).__floor__();self.u=ceil(Q(b*S));need(self.l<=self.u,'ordered')
    @classmethod
    def raw(cls,l,u):
        t=cls();t.l=l;t.u=u;need(l<=u,'ordered raw');return t
    def __add__(a,b):
        if not isinstance(b,I):b=I(b)
        return I.raw(a.l+b.l,a.u+b.u)
    __radd__=__add__
    def __neg__(a):return I.raw(-a.u,-a.l)
    def __sub__(a,b):return a+(-b if isinstance(b,I) else -I(b))
    def __mul__(a,b):
        if not isinstance(b,I):
            z=[a.l*Q(b),a.u*Q(b)]
            return I.raw(min(z).__floor__(),ceil(max(z)))
        z=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
        return I.raw(min(z)//S,-((-max(z))//S))
    __rmul__=__mul__
def atan(b,n):
    x=sum((Q((-1)**j,(2*j+1)*b**(2*j+1)) for j in range(n)),Q(0));y=x+Q((-1)**n,(2*n+1)*b**(2*n+1))
    return min(x,y),max(x,y)
a,b=atan(5,60),atan(239,30)
pi=I(16*a[0]-4*b[1],16*a[1]-4*b[0]);need(pi.u<4*S,'pi upper')
def cos(k,N):
    k=min(k%N,-k%N)
    if k==0:return I(1)
    x=pi*Q(2*k,N);xx=x*x;v=I(1);power=I(1)
    for j in range(1,41):
        power=power*xx;v=v+power*Q((-1)**j,factorial(2*j))
    tail=Q(4**82,factorial(82));return v+I(-tail,tail)
def ln_lower(x,n=50):
    z=(Q(x)-1)/(Q(x)+1)
    return 2*sum((z**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
def logN_lower(N):
    h=N.bit_length()-1
    return h*ln_lower(2)+ln_lower(Q(N,2**h))
def sqrt_up(x):
    x=Q(x);n=isqrt(x.numerator*S*S//x.denominator)
    return Q(n+(Q(n*n,S*S)!=x),S)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-gap',action='store_true');ap.add_argument('--bad-aperture',action='store_true');args=ap.parse_args()
    p=41;tau=Q(1,10**80);rows=[]
    for n in range(1,49):
        beta=p**n*tau;a=2048*beta
        actual=2*a*a<1
        need(actual==(n<=47 or (args.bad_aperture and n==48)),'literal neutral aperture exact threshold')
        if n<=47:
            need((1-Q(234,100)*beta)**2*64000000>62160000,'literal relative Taylor lower constant')
    # Independently construct physical native score integer coefficients.
    r={-8:-1,-7:-2,-6:-1,-1:2,0:4,1:2,6:-1,7:-2,8:-1}
    weights={};m2=Q(0);mass=Q(0)
    for l in (-1,0,1):
        for k in range(-9,10):
            x=2000*(abs(k)==7)+100*r.get(k,0)-400*(k==0) if l==0 else -3*r.get(k,0)
            y=5*(r.get(k+1,0)-r.get(k-1,0)) if l==0 else -4*l*r.get(k,0)
            w=Q(x*x+y*y,4000**2)
            if w:weights[k,l]=w;m2+=w*k*k;mass+=sqrt_up(w)
    need(len(weights)==32 and min(weights[k,l] for k,l in ((1,0),(-1,0),(0,1),(0,-1)))==Q(1,40000),'exact seed weight minimum')
    need(4*mass<Q(468,100),'native Lie norm constant')
    for N in (3,5,7,9,15,41,101,1681):
        d=[cos(j,N) for j in range(N)]
        nu=[d[j]-d[(j+1)%N] for j in range(N)]
        sorted_nu=sorted(nu,key=lambda t:t.l+t.u)
        gap=min(Q(b.l-a.u,S) for a,b in zip(sorted_nu,sorted_nu[1:]))
        threshold=Q(16,N**3)*(100 if args.bad_gap else 1)
        need(gap>threshold,'exact strict adjacent frequency separation')
        # Strict row-sum bound from all ordered gaps and exact rational harmonic sum.
        # Actual T=8(1+ln N)/delta; use lower rational ln via positive atanh.
        H=sum((Q(1,j) for j in range(1,N)),Q(0));delta=Q(16,N**3);loglo=logN_lower(N)
        row=Q(4)*H/(8*(1+loglo))
        need(row<Q(1,2),'strict Gram offdiagonal row bound')
        inv=1/(1-row);need(inv<2,'strict inverse row bound')
        rows.append(dict(N=N,frequency_gap_lower=str(gap),gap_margin_lower=str(gap/delta),gram_row_upper=str(row),reconstruction_row_upper=str(inv),sorted_interval_sha256=hashlib.sha256(repr([(t.l,t.u)for t in sorted_nu]).encode()).hexdigest()))
    print(json.dumps(dict(scope='literal finite aperture n≤47, integer native seed weights, exact primary-axis frequency/Gram finite inputs; no pin trace or general analytic Poincare re-proof',aperture_levels=48,weighted_coordinate_moment=str(m2),wiener_mass_upper=str(mass),rows=rows),sort_keys=True))
if __name__=='__main__':main()
