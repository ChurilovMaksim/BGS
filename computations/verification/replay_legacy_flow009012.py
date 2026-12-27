#!/usr/bin/env python3
"""Independent exact cyclotomic-Q algebra replay for FLOW-009–012.
No SDE simulation, no inherited verifier imports, no analytic limit proof.
Field Q(omega), omega=exp(i*pi/3), omega²-omega+1=0.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from dataclasses import dataclass
from itertools import product
def check(ok,label):
    if not ok:raise AssertionError(label)
@dataclass(frozen=True)
class Q:
    a:F
    b:F=F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
    def __add__(x,y):
        y=cast(y);return Q(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return Q(-x.a,-x.b)
    def __sub__(x,y):return x+-cast(y)
    def __rsub__(x,y):return cast(y)+-x
    def __mul__(x,y):
        y=cast(y);return Q(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b)
    __rmul__=__mul__
    def conj(x):return Q(x.a+x.b,-x.b)
    def sq(x):return x.a*x.a+x.a*x.b+x.b*x.b
    def re(x):return x.a+x.b/2
    def __truediv__(x,y):
        y=cast(y);return x*y.conj()*Q(1/y.sq())
    def __pow__(x,n):
        if n<0:return (Q(1)/x)**(-n)
        a=Q(1)
        while n:
            if n%2:a*=x
            x*=x;n//=2
        return a
def cast(y):return y if isinstance(y,Q) else Q(y)
Z=Q(0);O=Q(1);W=Q(0,1)
roots=[W**i for i in range(6)]
check(W**6==O and W**3==-O,'cyclotomic encoding')
s=lambda xs:sum(xs,Z)
# FLOW010 P4 directly from Wick pairings in A=G-UGU*: zero diagonal,
# covariance between reverse indices only; crossing pairing of 4-cycle vanishes.
configs=[[0,1,2], [0,0,0], [0,3], [0,1,3,4], [0,0,1,2,5], [0,1,2,3,4,5],
         [0,2,4,0,3], [0,2,4,1,4,2,5], [0,2,4,1,3,5,0,3]]
for inds in configs:
    z=[roots[i] for i in inds];n=len(z)
    m=lambda k:s(x**k for x in z)/n
    a=[[F(2-2*(u/v).re(),n) for v in z] for u in z]
    rows=list(map(sum,a))
    wick=s(z[j]*(rows[j]**2+sum(a[j][k]*rows[k] for k in range(n))) for j in range(n))/(24*n)
    x,q,r=m(1),m(2),m(3)
    pred=x/8-q*x.conj()/6+(Q(q.sq()-x.sq())*x+x.conj()**2*r)/24
    check(wick==pred,'FLOW010 fourth coefficient')
    second=-s(z[j]*rows[j] for j in range(n))/(2*n)
    check(second==-(x-q*x.conj())/2,'FLOW010 fast drift')
print('FLOW010 exact direct 4-cycle Wick fast first-trace coefficient:',len(configs),'configurations')
# Centered profiles including odd N and nonzero m3; exact Sigma and all projection scalars.
centered=[[0,2,4], [0,2,4,0,3], [0,2,4,1,4,2,5], [0,1,2,3,4,5],
          [0,2,4,1,3,5,0,3], [0,2,4,0,2,4,1,3,5]]
for inds in centered:
    z=[roots[i] for i in inds];n=len(z)
    m=lambda k:s(x**k for x in z)/n
    check(m(1)==Z,'centered configuration')
    q,r,s4=m(2),m(3),m(4);d=1-q.sq()
    check(q.sq()<=F(1,4),'centered chart')
    off=[[F(1-(q/(u*v)).re(),n) for v in z] for u in z]
    sig=[[off[j][j]*int(j==k)-F(2,n*n)*(1-(z[j]/z[k]).re()**2)
          for k in range(n)] for j in range(n)]
    # bilinear expectation of two linear radial forms coefficients.
    bil=lambda x,y:s(x[j]*y[k]*sig[j][k] for j,k in product(range(n),repeat=2))
    g=[x/n for x in z]
    h=[(x-q*x.conj())/d for x in g]  # w=i h, f=i g.
    v=bil(h,[x.conj() for x in h]);zeta=-bil(h,h)
    check(v.b==0 and 0<=v.a<=F(5,n*n) and zeta.sq()<=F(25,n**4),'v/zeta bounds')
    check(-bil(g,g)==-(q-q.conj()*s4)/(2*n*n),'f² covariance')
    check(bil(g,[x.conj() for x in g])==Q((d+r.sq()/2)/(n*n)),'|f|² covariance')
    tb=[-s(h[k].conj()*sig[j][k] for k in range(n)) for j in range(n)] # T=i tb
    cv=[(q.conj()*x-x.conj())/(n*d) for x in z]
    check(tb==[s(cv[k]*sig[j][k] for k in range(n)) for j in range(n)],'T covariance expression')
    check(all(t.sq()<=F(16,n**4) for t in tb),'T norm')
    kappa=2*bil([x.conj() for x in h],[x*x/n for x in z])
    hzero=kappa+r*zeta.conj();b=(hzero+q*hzero.conj())/d
    check(b-q*b.conj()==hzero and b.sq()<=F(26**2,n**4),'b constraint')
    # radial coefficients L_j=k_j−h*zbar_j−hbar*z_j.
    L=[[Q(int(j==k))-h[k]*z[j].conj()-h[k].conj()*z[j] for k in range(n)] for j in range(n)]
    check(all(s(z[j]*L[j][k] for j in range(n))==Z for k in range(n)),'first trace tangent')
    radial=[[bil(L[j],L[k]) for k in range(n)] for j in range(n)]
    QL=[s(Q(off[j][k]) for k in range(n) if k!=j)+radial[j][j] for j in range(n)]
    for j,u in enumerate(z):
        pred=O+2*(tb[j].conj()*u.conj()+tb[j]*u)+2*v-zeta*u.conj()**2-zeta.conj()*u*u
        check(QL[j]==pred,'QL contraction')
    # Projected drift from Taylor expansion versus -QL*Y/2+i A_Pi Y.
    drift=[]
    for j,u in enumerate(z):
        da=-u/2-b+b.conj()*u*u-2*tb[j]*u*u-v*u+zeta.conj()*u**3
        ibZ=-b+b.conj()*u*u-tb[j]*u*u+tb[j].conj()-zeta*u.conj()/2+zeta.conj()*u**3/2
        db=-QL[j]*u/2+ibZ
        check(da==db,'projected Ito drift')
        check(ibZ.sq()<=F(80**2,n**4),'A_Pi norm')
        drift.append(db)
    check(s(drift)==Z,'projected drift trace zero')
    lp2=2*s(z[j]*drift[j] for j in range(n))-s(
        z[j]*z[k]*(radial[j][j] if j==k else Q(off[j][k])) for j,k in product(range(n),repeat=2))
    err=lp2+q*Q(n*d/2)
    check(err.sq()<=F(150**2,n*n),'p2 drift bound')
    gam=4*s(z[j]**2*z[k].conj()**2*radial[j][k] for j,k in product(range(n),repeat=2))
    check(gam.b==0 and 0<=gam.a<=64,'p2 bracket bound')
print('FLOW009 exact projection Ito coefficients and bounds:',len(centered),'centered cyclotomic profiles')
# Constants and exponents in weak expansions.
R=F(1,128)
check(F(3,4)+2*R*(2-R)/(1-R)**2<1,'Möbius contraction')
check(F(1,8)+F(3,4)+2*R/(1-R)<1,'disk mapping')
check(4*R/(1-R)<F(1,4),'chart second moment margin')
# v ≤ [5/4*3/2+2*(1/2)*(1/2)]/(3/4)² < 5
check((F(5,4)*F(3,2)+F(1,2))/F(3,4)**2<5,'v bound')
check(2*26+2*4+5<80 and 5*12<8**2,'projected drift constants')
# conservative rational upper bounds for six terms in p2-error sum:
# 2 sqrt(5*1.5)<6 , 2sqrt(5*27)<24
check(4*5*F(3,2)<36 and 4*5*27<576,'p2 cross estimates')
check(6+52+24+5+20+15<150,'p2 drift budget')
# bracket 12 +20 + 4 sqrt60 <64: sqrt60 <8
check(12+20+4*8==64,'p2 bracket budget')
# explicit residual op/HS constants 2(2|q|²+2/N²)+2(4*5/N²)
check(2*2+2*4*5==44,'residual bound')
a=-F(26,3);t=-F(2,3)
check(34+4*a==t,'exact step product')
check(t+9+a==-F(1,3) and t+10+2*a==-8 and 4+a==-F(14,3),'FLOW011 weak exponents')
check(9+2*a==-F(25,3),'FLOW012 boundary layer exponent')
print('FLOW009–012 exact center, residual and polynomial schedule constants')
