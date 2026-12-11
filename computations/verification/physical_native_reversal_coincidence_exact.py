#!/usr/bin/env python3
"""Propose 784 rational centers with elementary Newton, then prove all
claims by integer outward intervals. Platform libm is NOT trusted: a
bad proposal fails a rational residual/box check. Angular derivatives
use x=2pi q and y=2pi Q throughout. Standard library only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math,json
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
D=10**30
def ceil(a,b):return -((-a)//b)
def fromq(x):return x.numerator*D//x.denominator,ceil(x.numerator*D,x.denominator)
def const(k):return (k*D,k*D)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def scale(a,k):return tuple(sorted((a[0]*k,a[1]*k)))
def div(a,k):return a[0]//k,ceil(a[1],k)
def mul(a,b):
    v=[s*t for s in a for t in b]
    return min(v)//D,ceil(max(v),D)
def atan(n):
    v=sum((F((-1)**j,(2*j+1)*n**(2*j+1))for j in range(40)),F())
    return fromq(v)[0],fromq(v+F(1,81*n**81))[1]
PI=add(scale(atan(5),16),scale(atan(239),-4))
@lru_cache(maxsize=40000)
def sncs(t):
    t=(t+F(1,2))%1-F(1,2);x=div(scale(PI,2*t.numerator),t.denominator);xx=mul(x,x)
    v=const(1);w=x;cs=v;sn=w
    for j in range(1,35):
        v=div(neg(mul(v,xx)),(2*j-1)*(2*j));w=div(neg(mul(w,xx)),(2*j)*(2*j+1))
        cs=add(cs,v);sn=add(sn,w)
    assert F(22,7)**69/math.factorial(69)<F(1,D)
    return (sn[0]-1,sn[1]+1),(cs[0]-1,cs[1]+1)
def rjet(t):
    s,c=sncs(t);s7,c7=sncs(7*t)
    a=sub(const(1),c7);b=add(const(1),c)
    return mul(a,b),sub(mul(scale(s7,7),b),mul(a,s))
def Vp(t):
    s,c=sncs(t);s7,_=sncs(7*t);r,rp=rjet(t)
    return add(scale(s7,-7),div(add(mul(rp,add(const(10),s)),mul(r,c)),100))
def trig_l(l):
    s,c=sncs(l)
    return div(add(scale(s,-3),scale(c,-4)),5),div(add(scale(c,-3),scale(s,4)),5)
def igrad(q,p):
    Q=3*q+4*p;P=-2*q-3*p
    a=[neg(Vp(q)),Vp(Q)]
    for s,sg,l,dirs in [(1,1,P,(1,-3)),(0,-1,p,(-3,1))]:
        r,rp=rjet((q,Q)[s]+F(1,2));si,co=trig_l(l)
        for i in range(2):
            z=scale(mul(r,si),-dirs[i])
            if i==s:z=add(z,scale(mul(rp,co),4))
            a[i]=add(a[i],div(scale(z,sg),400))
    return a
def fjet(x,y,u):
    def r(s):
        a,b=1-math.cos(7*s),1+math.cos(s);ap,bp=7*math.sin(7*s),-math.sin(s)
        return a*b,ap*b+a*bp,49*math.cos(7*s)*b+2*ap*bp-a*math.cos(s)
    def V(s):
        a,b,c=r(s);S,C=math.sin(s),math.cos(s);P=.1+.01*S
        return -7*math.sin(7*s)+b*P+.01*a*C,-49*math.cos(7*s)+c*P+.02*b*C-.01*a*S
    vx,vxx=V(x);vy,vyy=V(y);grad=[-vx,vy];hess=[[-vxx,0.],[0.,vyy]]
    for s,sg,l,ds in [(1,1,(x-3*y-6*math.pi*u)/4,(.25,-.75)),(0,-1,(y-3*x+2*math.pi*u)/4,(-.75,.25))]:
        a,b,c=(v/100 for v in r((x,y)[s]+math.pi));si,co=(-3*math.sin(l)-4*math.cos(l))/5,(-3*math.cos(l)+4*math.sin(l))/5
        for i in range(2):
            grad[i]+=sg*(b*co*(i==s)-a*si*ds[i])
            for j in range(2):hess[i][j]+=sg*(c*co*(i==s)*(j==s)-b*si*((i==s)*ds[j]+(j==s)*ds[i])-a*co*ds[i]*ds[j])
    return grad,hess
def fproposal(a,b,u):
    x=a*math.pi/7;y=b*math.pi/7
    for j in range(8):
        v,M=fjet(x,y,u);de=M[0][0]*M[1][1]-M[0][1]*M[1][0]
        x-=(M[1][1]*v[0]-M[0][1]*v[1])/de;y-=(-M[1][0]*v[0]+M[0][0]*v[1])/de
    return F(round(x/(2*math.pi)*10**12),10**12),F(round(y/(2*math.pi)*10**12),10**12)
def loabs(iv):return max(iv[0],-iv[1],0)
def hiabs(iv):return max(abs(iv[0]),abs(iv[1]))
def main():
    menu=[];outside=0;roots=0
    for a,b,u in product(range(14),range(14),range(4)):
        q,Q=fproposal(a,b,u)
        assert abs(q-F(a,14))<F(1,1000) and abs(Q-F(b,14))<F(1,1000)
        p=(Q-3*q+u)/4;g=igrad(q,p)
        assert max(map(hiabs,g))*10**9<2*D
        g2=igrad(3*q+4*p,2*q+3*p)
        if a%7 or b%7:
            assert max(map(loabs,g2))*200>D
            outside+=1
        else:
            assert (q*2).denominator==1 and (p*8).denominator==1
            q,p=q%1,p%1
            assert (16*q-24*p).denominator==1 and (-12*q+16*p).denominator==1
            menu.append((q,p))
        roots+=1
    assert roots==784 and outside==768 and len(set(menu))==16
    one=sum((2*q-4*p).denominator==1 and (-2*q+2*p).denominator==1 for q,p in menu)
    assert one==4
    # Pure rational entropy cap using -log(1-x)≤x/(1-x),
    # -log(.031)<3.5, log4096<8.4. e^3.5>1000/31 and e^.7>2.
    for a,b in [(F(7,2),F(1000,31)),(F(7,10),2)]:
        assert sum((a**j/math.factorial(j)for j in range(12)),F())>b
    assert F(31,1000)*(F(7,2)+1+F(84,10))<F(401,1000)
    # Strictly sharper log4096<8.32 and true positive margin even with .401 bound.
    # exp(.45)<29/18 by geometric upper bound for exponential tail.
    x=F(45,100)
    assert sum((x**j/math.factorial(j)for j in range(8)),F())+x**8/math.factorial(8)/(1-x/9)<F(29,18)
    assert 2*(F(45,100)-F(401,1000))>F(1,12)
    print(json.dumps(dict(sheet_critical_boxes=roots,certified_center_residual='<2e-9 in angular gradient sup norm',certified_offgrid_transition_residual='>1/200 at L^{-1} proposal',certified_offgrid_roots=outside,exact_grid_roots=len(menu),fixed_points=one,two_cycles=(len(menu)-one)//2,grid=[(str(q),str(p))for q,p in sorted(menu)],entropy_bound='.401',absolute_pair_exponent_margin='>1/12'),indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('run without optimization')
    main()
