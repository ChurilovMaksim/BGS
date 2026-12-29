"""Exact decimal interval certificate for nine literal 41-tower second-clock decisions.

All rows use outward integer arithmetic and a rigorous signed Weyl/error bound
from the analytic proof. A separate small-matrix floating replay detects sign,
checkerboard, and modular-seam mistakes. No diagonalization at huge N, and no
assertion of a limit as N grows at fixed kick.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from math import factorial, isqrt, pi
import json
import numpy as np


S=10**72
class I:
    def __init__(self,l,h):
        assert l<=h
        self.l,self.h=l,h
    @classmethod
    def f(cls,x):
        a=F(x)*S
        return cls(a.numerator//a.denominator,-((-a.numerator)//a.denominator))
    def __add__(x,y):
        y=y if isinstance(y,I) else I.f(y);return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x):return I(-x.h,-x.l)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        y=y if isinstance(y,I) else I.f(y)
        z=[x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h];return I(min(z)//S,-((-max(z))//S))
    __rmul__=__mul__
    def by(x,n):
        assert isinstance(n,int) and n>0
        return I(x.l//n,-((-x.h)//n))
    def square(x):
        a=0 if x.l<=0<=x.h else min(x.l*x.l,x.h*x.h)
        return I(a//S,-((-max(x.l*x.l,x.h*x.h))//S))
    def sqrt(x):
        assert x.l>=0
        hi=isqrt(x.h*S)
        return I(isqrt(x.l*S),hi+int(hi*hi<x.h*S))


def arctan_inv(q):
    def term(j):return F((-1)**j,(2*j+1)*q**(2*j+1))
    s=sum((term(j) for j in range(91)),F(0));t=s+term(91)
    return I(I.f(min(s,t)).l,I.f(max(s,t)).h)


PI=16*arctan_inv(5)-4*arctan_inv(239)
TWOPI=2*PI

def cis(theta):
    # nearest integer to the ratio of midpoints; reduction by *any* integer is exact
    a=theta.l+theta.h;b=TWOPI.l+TWOPI.h;k=(2*a+b)//(2*b)
    r=theta-k*TWOPI;assert max(abs(r.l),abs(r.h))<=4*S
    re,im=I.f(1),I.f(0)
    for j in range(120,0,-1):re,im=1+(-r*im).by(j),(r*re).by(j)
    eps=I.f(F(4**121,factorial(121))).h
    return I(re.l-eps,re.h+eps),I(im.l-eps,im.h+eps)


ROOT=[cis((j*TWOPI).by(16)) for j in range(16)]

def g(x,y):
    c=ROOT[(7*x)%16][0];cx,sx=ROOT[x%16];cy,sy=ROOT[y%16]
    r=(1-c)*(1+cx);rh=(1+c)*(1-cx)
    return c+r.by(10)+(r*sx).by(100)+(rh*(-3*cy+4*sy)).by(500)-I.f(F(1,10))


def weights(nu):
    c={}
    for x in range(16):
        for y in range(16):
            v=[0]*16
            for a in range(16):
                for b in range(16):v[(nu*3*(2*b*b-a*a)-b*x-a*y+8*a*b)%16]+=1
            # e8=-1 permits exact cancellation before interval evaluation.
            q=[v[j]-v[j+8] for j in range(8)]
            if any(q):c[x,y]=tuple(sum((d*ROOT[j][k] for j,d in enumerate(q)),I.f(0)).by(256) for k in (0,1))
    return c


def evaluate(n,W):
    N=41**n;s=F(N,10**80);X=1+4*s;D=2*10**13*X**5/N**2
    assert D<=1;E=I.f(10**14*X**6/N)
    z=(I.f(0),I.f(0))
    for (x,y),(a,b) in W.items():
        u,v=cis(I.f(s)*(g(x,y)+g(3*x+4*y,2*x+3*y)))
        z=z[0]+a*u-b*v,z[1]+a*v+b*u
    m=(z[0].square()+z[1].square()).sqrt();return I(m.l-E.h,m.h+E.h),E


def finite_weyl():
    tests=adverse=0
    for n in (3,5,7,9,11,15,17):
        x=np.arange(n);i8=pow(8,-1,n);i2=pow(2,-1,n);nu=(-pow(n,-1,16))%16
        M=np.exp(2j*pi*((-i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%n)/n)/n**.5
        M2=M@M;tr=M2.trace();assert abs(abs(tr)-1)<1e-12
        for a in range(-n,n+2):
            for b in range(-n,n+2):
                diag=np.exp(2j*pi*((b*(x+i2*a))%n)/n)
                actual=(-1)**(a*b)*(diag*M2[(x+a)%n,x]).sum()/tr
                P=3*(2*b*b-a*a);pred=(-1)**(a*b)*np.exp(2j*pi*((nu*P)%16)/16)*np.exp(2j*pi*P/(16*n))
                assert abs(actual-pred)<1e-11
                adverse+=int(abs(actual-pred.conjugate())>.2);tests+=1
    assert adverse>900; return tests,adverse


def main():
    small,adverse=finite_weyl(); br=[(1154,1156),(1196,1198),(2361,2363),(1729,1732),(638,641),(1451,1454),(2186,2189),(1471,1474),(758,763)]
    ws={nu:weights(nu) for nu in (7,15)};rows=[]
    for n,(lo,hi) in enumerate(br,49):
        N=41**n;nu=(-pow(N,-1,16))%16;I1,E=evaluate(n,ws[nu]);assert 1000*I1.l>lo*S and 1000*I1.h<hi*S
        rows.append([n,lo,hi,E.h//(S//10**8)+1]);assert E.h*10**5<181*S
    assert (F(2361,1000)-1)*S>4*F(108,1000)*PI.h
    assert (F(2361,1000)-F(64,1000)-1-2*F(1,10**49))*S>4*F(103,1000)*PI.h
    for N in [41**51-10**77,41**51+10**77]:
        X=1+4*F(N,10**80)
        # separately uniformize numerator and denominator below, not endpoint-only monotonicity
        assert 10**14*X**6/N<F(1,10**49)
    assert 10**14*(1+4*F(41**51+10**77,10**80))**6/(41**51-10**77)<F(1,10**49)
    print(json.dumps(dict(exact_intervals_millitrace=rows,small_Weyl_readouts=small,conjugation_negative_controls=adverse,scale_digits=72,scope='explicit 9 fixed-coupling dimensions and 41^51 band; not a limiting law')))


if __name__=='__main__':main()
