#!/usr/bin/env python3
"""Independent integer fixed-point outward enclosure, no mpmath or repo imports.
Rechecks the finite unit/full conditional cotangent signs (TRACE675), not o(1) tails.
The stated combinatorial count formula is an input to this numerical audit.
"""
from fractions import Fraction as F
from math import factorial,isqrt
from functools import lru_cache
import json,argparse
S=10**32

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
        if not isinstance(b,I):b=I(b)
        p=[x*y for x in (a.l,a.u) for y in (b.l,b.u)]
        return I(min(p)//S,ceil(max(p),S),True)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,I):b=I(b)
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
def trig(r,M):
    x=pi*r/M;xx=x*x;s=I(0);c=I(0);ps=x;pc=I(1)
    for j in range(28):
        s+=ps*F((-1)**j,factorial(2*j+1));c+=pc*F((-1)**j,factorial(2*j))
        ps=ps*xx;pc=pc*xx
    # Taylor/Lagrange on [0,4]; absolute derivative bound one.
    rs=I(F(4**56,factorial(56))).u;rc=I(F(4**55,factorial(55))).u
    s=s+I(-rs,rs,True);c=c+I(-rc,rc,True)
    check(s.l>0,('positive sine',r,M))
    return c/s,I(1)/s+1

def coeff(a,b):
    r=lambda k:{0:4,1:2,6:-1,7:-2,8:-1}.get(abs(k),0)
    if a==0:return 2000*(abs(b)==7)+100*r(b)-400*(b==0),5*(r(b+1)-r(b-1))
    return -3*r(b),-4*a*r(b)
G={(a,b):coeff(a,b) for a in (-1,0,1) for b in range(-9,10) if coeff(a,b)!=(0,0)}
check(len(G)==32 and all(G[-a,-b]==(x,-y) for (a,b),(x,y) in G.items()),'explicit Hermitian symbol')
Q=(1,2,4);mod=7**4;d=next(r for r in range(3,mod,7) if r*r%mod==2);u=(3+2*d)%mod
w=(pow(u,3,mod)-1)//7;p=0
for j in range(1,11):
    t=0;k=j
    while k%7==0:t+=1;k//=7
    if j-1-t<3:p+=(-1)**(j-1)*7**(j-1-t)*pow(w,j,343)*pow(k,-1,343)
check(p%343==100,'log coefficient')
groups={}
for (a,b),c in G.items():
    v=7 if a%7==b%7==0 else 1;aa,bb=a//v,b//v;xx,yy=(aa+3*bb)%7,(aa-3*bb)%7
    key=(v,aa*aa-2*bb*bb,bool(xx),1 if (xx if xx else yy) in Q else -1)
    group=groups.setdefault(key,((a+d*b)%(49*v),((d*b-a)*pow(2*d,-1,49*v))%(49*v),[]));group[2].append(c)
check(sum(len(x[2]) for x in groups.values())==32,'all symbol terms grouped')
weighted=[]
for key,(a,b,cs) in groups.items():
    norm=[x*x+y*y for x,y in cs];ss=I(F(sum(norm),4000**2));ww=sum((I(F(x*y,4000**4)).sqrt() for i,x in enumerate(norm) for j,y in enumerate(norm) if i!=j),I(0))
    weighted.append((key[0],a,b,ss,ww))
unit_bounds={25:(-4,-2),32:(59,62),39:(-5,-2),46:(-19,-16)}
full_bounds={25:(-35,-34),32:(604,605),39:(-39,-37),46:(-181,-178)}
rows=[];pinv=pow(p,-1,343)
for c0 in (25,32,39,46):
    for C in (False,True):
        D0=I(0);rad0=I(0);terms=0
        for v,a,b,ss,ww in weighted:
            M=49*v
            for r in range(1,M):
                if r%49==0:continue
                ds=r*pinv%343
                if ds%v:continue
                k=sum(1 for x in range(49) if x%7 and (x+a)%7 and ((x+a)%7 in Q)==C and ((b//v)*x*(x+a)-(ds//v)*(x+a)-c0*(a//v))%49==0)
                if not k:continue
                cot,amp=trig(r,M);D0+=ss*k*cot/21;rad0+=ww*k*amp/21;terms+=1
        unit=I(D0.l-rad0.u,D0.u+rad0.u,True);l,h=map(lambda n:F(n,100),unit_bounds[c0]);check(unit.inside(l,h),('unit signs',c0,C,unit.text()))
        total=D0;error=rad0;depth=[]
        for t in (1,2):
            diag=I(0);rad=I(0)
            for v,a,b,ss,ww in weighted:
                if v!=1 or (a%7 in Q)!=C:continue
                for r in range(1,49):
                    ds=r*pinv%49
                    if t==1:
                        if (c0+ds)%7:continue
                        k=sum(1 for y in range(49) if y%7 and (b*7*y*(7*y+a)-ds*(7*y+a)-c0*a)%49==0);den=147
                    else:
                        if (c0+ds)%49:continue
                        k=1;den=21
                    if not k:continue
                    cot,amp=trig(r,49);diag+=ss*k*cot/den;rad+=ww*k*amp/den;terms+=1
            total+=diag;error+=rad;depth.append({'diagonal':diag.text(),'radius':rad.text()})
        full=I(total.l-error.u,total.u+error.u,True);l,h=map(lambda n:F(n,1000),full_bounds[c0]);check(full.inside(l,h),('full signs',c0,C,full.text()))
        rows.append({'c0':c0,'color':C,'unit':unit.text(),'full':full.text(),'depth':depth,'terms':terms})
print(json.dumps({'status':'PASS','fixed_integer_scale':S,'pi_construction':'Machin identity with exact alternating rational brackets','trig_taylor_terms':28,'source':'independent explicit 32-term Gaussian-integer Weyl symbol, count formula retained','terms':sum(x['terms'] for x in rows),'rows':rows,'scope':'finite unit and full depth conditional intervals, not asymptotic tails'},indent=2))
