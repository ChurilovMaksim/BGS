#!/usr/bin/env python3
"""Outward analytic saddle-branch and zero-height enclosure.
Python standard library only. Run without -O: assertions certify acceptance.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,cmath
from fractions import Fraction
Q=1<<65
class I:
 def __init__(s,l,h):assert l<=h;s.l=l;s.h=h
 def __add__(a,b):return I(a.l+b.l,a.h+b.h)
 def __sub__(a,b):return I(a.l-b.h,a.h-b.l)
 def __neg__(a):return I(-a.h,-a.l)
 def __mul__(a,b):
  v=(a.l*b.l,a.h*b.h,a.l*b.h,a.h*b.l);return I(min(v)//Q,-((-max(v))//Q))
 def __truediv__(a,b):
  assert b.l>0 or b.h<0
  return a*I(Q*Q//b.h,-((-Q*Q)//b.l))
 def mag(a):return max(abs(a.l),abs(a.h))
 def sc(a,k):return I(a.l*k,a.h*k) if k>=0 else I(a.h*k,a.l*k)
 def div(a,k):assert k>0;return I(a.l//k,-((-a.h)//k))
 def sq(a):
  x=0 if a.l<=0<=a.h else min(a.l*a.l,a.h*a.h);y=max(a.l*a.l,a.h*a.h)
  return I(x//Q,-((-y)//Q))
def rat(n,d=1):return I(n*Q//d,-((-n*Q)//d))
O=rat(1);Z=rat(0)
class C:
 def __init__(s,x,y):s.x=x;s.y=y
 def __add__(a,b):return C(a.x+b.x,a.y+b.y)
 def __sub__(a,b):return C(a.x-b.x,a.y-b.y)
 def __neg__(a):return C(-a.x,-a.y)
 def __mul__(a,b):return C(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x)
 def __truediv__(a,b):
  norm=b.x.sq()+b.y.sq();return C((a.x*b.x+a.y*b.y)/norm,(a.y*b.x-a.x*b.y)/norm)
 def sc(a,k):return C(a.x.sc(k),a.y.sc(k))
 def div(a,k):return C(a.x.div(k),a.y.div(k))
I1=C(O,Z);I2=I1.sc(2)
def ct(z):
 # floats merely supply rational proposals, verified by integer enclosures below
 d=10**14;return C(rat(round(z.real*d),d),rat(round(z.imag*d),d))
def atan(a):
 # |a|<=.21; direct alternating odd series rest <1/Q
 assert 100*a.mag()<=21*Q
 b=a.sq();v=a;s=Z
 for j in range(24):
  s=s+v.div(2*j+1).sc((-1)**j);v=v*b
 return I(s.l-1,s.h+1)
pi=atan(rat(1,5)).sc(16)-atan(rat(1,239)).sc(4)
def logpos(v):
 # reduce by powers of 2? avoid that: |(x-1)/(x+1)|<.88, 241 terms suffice
 a=(v-O)/(v+O);assert a.mag()*1000<890*Q
 b=a.sq();t=a;s=Z
 for j in range(214):
  s=s+t.div(2*j+1);t=t*b
 return I(2*s.l-1,2*s.h+1)
def logE(E):
 assert E.x.h<0 and E.y.l>0
 norm=E.x.sq()+E.y.sq();ln=logpos(norm).div(2)
 return C(ln,pi.sc(3).div(4)-atan((E.y+E.x)/(E.y-E.x)))
def state(h,der=True):
 i=I1/h;h2=h*h;h3=h2*h;i2=i*i
 E=I1-(h+h3).div(2);p=(i2-I1).div(4);W=logE(E);A=p*W*E
 U=A+(h3-h.sc(2)+i).div(8)
 if not der:return U,W,A,W*A
 Ep=-(I1+h2.sc(3)).div(2)
 return U,-(i2*i*E*W).div(2)+p*Ep*(W+I1)+(h2.sc(3)-I2-i2).div(8)
def prop(u):
 h=1.6-.35j
 for j in range(18):
  E=1-(h+h**3)/2;p=(1/h**2-1)/4;W=cmath.log(E);Ep=-(1+3*h*h)/2
  U=p*W*E+(h**3-2*h+1/h)/8;Up=-.5/h**3*E*W+p*Ep*(W+1)+(3*h*h-2-1/h**2)/8
  h-=(U-u)/Up
 return ct(h),ct(1/Up)
def grow(h,r):
 e=I(-r.h,r.h);return C(h.x+e,h.y+e)
def tube(lo,hi,big,sm):
 # T(h)=h-B(U(h)-u). Strict contraction on big square, image in small square.
 u=I(lo.l,hi.h); cen,B=prop((u.l+u.h)/(2*Q))
 H=grow(cen,big); U,dU=state(H)
 M=I1-B*dU; lip=M.x.mag()+M.y.mag()
 assert lip<Q,lip/Q
 uc=state(cen,False)[0];t=B*(uc-C(u,Z));disp=max(t.x.mag(),t.y.mag())+(-((-big.h*lip)//Q))
 assert disp<sm.l,(disp/Q,sm.l/Q,u.l/Q)
 h=grow(cen,sm);Uc,W,A,S=state(h,False)
 return cen,h,W,A,S
def scalar(n,d):
 x=rat(n,d);return tube(x,x,rat(1,10**9),rat(2,10**13))
if __name__=="__main__":
 small=rat(5,10000);big=rat(2,1000);last=None
 minmus=100*Q;mine=100*Q;maxe=-100*Q;wr=None;wi=None;reA=None;reH=None;imH=None
 for j in range(400,2000):
  c,h,W,A,S=tube(rat(j,1000),rat(j+1,1000),big,small)
  if last is not None:
   assert max((c.x-last.x).mag(),(c.y-last.y).mag())+small.h<big.l
  assert W.x.l>0 and W.y.l>0 and A.x.l>0 and h.x.l>0
  wr=W.x if wr is None else I(min(wr.l,W.x.l),max(wr.h,W.x.h))
  p=(I1/(h*h)-I1).div(4);P=(p*p*W*h*h*h).sc(2); assert P.x.l>0,(j,P.x.l/Q,P.x.h/Q)
  E=I1-(h+h*h*h).div(2);Ep=-(I1+(h*h).sc(3)).div(2);Wa=Ep/E
  aa=(h*h*h)*(I1+(h*h).sc(3))/(E*E*W)
  haw=h*(I1-h*h)*(I1+I1/W).div(2)
  aw=-I1+Ep*haw/E
  b=p*W; ww=b*E-b*Ep*haw+p*haw-p*(I1-(h*h).sc(3))*haw.div(2)
  den=ww.x.sq()+ww.y.sq();sig=-(ww.x*aw.x+ww.y*aw.y)/den; mid=(sig.l+sig.h)//2; ss=C(I(mid,mid),Z)
  Haa=aa+aw*ss.sc(2)+ww*ss*ss
  c1=ww.x;c2=-Haa.x;xy=(aw.y+ww.y*ss.x)
  definiteness=c1*c2-xy.sq()
  assert c1.l>0 and definiteness.l>0,(j,c1.l/Q,definiteness.l/Q)
  minmus=min(minmus,c1.l,definiteness.l,P.x.l); mine=min(mine,ss.x.l);maxe=max(maxe,ss.x.h)
  last=c
 print("local curvature/P margin, slope range",minmus/Q,mine/Q,maxe/Q)
 print("1600 tubes [.4,2], Re W bounds",wr.l/Q,wr.h/Q)
 for n,d in [(7946759155,10**10),(7946759157,10**10),(1,1)]:
  c,h,W,A,S=scalar(n,d)
  j=n*1000//d;co,*_=tube(rat(j,1000),rat(j+1,1000),big,small);assert max((c.x-co.x).mag(),(c.y-co.y).mag())+rat(1,10**9).h<big.l
  print("u",n,d,"action",S.x.l/Q,S.x.h/Q,S.y.l/Q,S.y.h/Q)
  if n==7946759155:assert S.x.h<0
  if n==7946759157:assert S.x.l>0
 c,h,W,A,S=tube(rat(7946759155,10**10),rat(7946759157,10**10),rat(1,10**7),rat(1,10**9));p=(I1/(h*h)-I1).div(4);B=p*W;K=-(B*B*h*h).div(2);drift=(-K.x)/W.x
 print("Re first correction",K.x.l/Q,K.x.h/Q,"finite-height shift",drift.l/Q,drift.h/Q)
 assert rat(-31060,10**6).h<drift.l and drift.h<rat(-31057,10**6).l
