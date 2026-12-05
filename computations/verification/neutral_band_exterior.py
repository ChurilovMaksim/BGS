#!/usr/bin/env python3
"""Exact directed intervals for the indexed-neutral transported saddle.

Verify the global angular gap, radicand and sweep-side bounds.
Default: cover every one of the 1,210 exact clock-fraction slabs.
Optional: provide slab indices 790 through 1999 for a partial replay.
Run without Python optimization so that assertions remain active.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math,cmath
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
 def sqrt(a):
  assert a.l>=0;return I(math.isqrt(Q*a.l),math.isqrt(Q*a.h)+1)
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
 def ab(a):return (a.x.sq()+a.y.sq()).sqrt()
 def sqrt(a):
  X=((a.ab()+a.x).div(2)).sqrt();assert X.l>0;return C(X,a.y/X.sc(2))
 def sc(a,k):return C(a.x.sc(k),a.y.sc(k))
 def div(a,k):return C(a.x.div(k),a.y.div(k))
I1=C(O,Z);I2=I1.sc(2)
def ct(z):
 # floats merely supply rational proposals, verified by integer enclosures below
 d=10**14;return C(rat(round(z.real*d),d),rat(round(z.imag*d),d))
def atan(a):
 # |a|<=.21; 24 odd-series terms leave remainder < 2^-65
 assert 100*a.mag()<=21*Q
 b=a.sq();v=a;s=Z
 for j in range(24):
  s=s+v.div(2*j+1).sc((-1)**j);v=v*b
 return I(s.l-1,s.h+1)
pi=atan(rat(1,5)).sc(16)-atan(rat(1,239)).sc(4)
def logpos(v):
 # |(x-1)/(x+1)| < .89; 214 terms have tail < 2^-65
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

import functools,time
@functools.lru_cache(None)
def expang(lo,hi):
 m=(lo+hi)//2;d=max(m-lo,hi-m);x=I(m,m);t=O;c=Z;s=Z
 for j in range(68):
  if j%2==0:c=c+t.sc(1 if j%4==0 else -1)
  else:s=s+t.sc(1 if j%4==1 else -1)
  t=(t*x).div(j+1)
 # |delta| <= 8: the Taylor remainder 8^68/68! is < 2^-65
 return C(I(max(-Q,c.l-d-1),min(Q,c.h+d+1)),I(max(-Q,-s.h-d-1),min(Q,-s.l+d+1)))
def data(j):
 u=rat(2*j+1,2000)
 cen,hb,_,_,_=tube(rat(j,1000),rat(j+1,1000),rat(2,1000),rat(5,10000))
 _,hc,wc,ac,_=tube(u,u,rat(1,10**9),rat(2,10**13))
 E=I1-(hb+hb*hb*hb).div(2);Ep=-(I1+(hb*hb).sc(3)).div(2)
 p=(I1/(hb*hb)-I1).div(4)
 _,W,A,_=state(hb,False); _,up=state(hb);hw=I1/up;wp=(Ep/E)*hw
 ap=(-(I1/(hb*hb*hb)).div(2)*W*E+p*Ep*(W+I1))*hw
 pc=(I1/(hc*hc)-I1).div(4);bc=pc*wc
 bp=(-(I1/(hb*hb*hb)).div(2)*W+p*Ep/E)*hw
 du=C(I(-rat(1,2000).h,rat(1,2000).h),Z)
 h=hc+du*hw;W=wc+du*wp;A=ac+du*ap;b=bc+du*bp
 assert wp.x.l>0 and ap.x.l>0
 assert min(h.x.l,W.x.l,W.y.l,A.x.l,A.y.l)>0
 assert W.y.h<rat(5,2).l
 b0=C(A.x,Z)*b/A
 return h,W,A,b,b0
def checkside(h,W,A,b,b0):
 B=b.ab();e=I1/(I1-(h+h*h*h).div(2));E=e.ab();ba=A.x*E;alpha=W.x
 ra=I1+(C(E,Z)*A/C(alpha,Z)).sc(4);saf=I1/ra.sqrt()
 base=(b*(I1-h)).x
 far=B*(O/(O-B*rat(4,5)).sqrt()-O)-base
 side=ba*(O-saf.x)-base
 return max(far.h,side.h)<rat(-1,5000).l and (O-B*rat(4,5)).l>0
def ck(dat,ds,ks):
 h,W,A,b,b0=dat
 u=W+C(Z,ds);e=expang(ds.l,ds.h);be=b*e;ib=I1/u
 H1=I1+(C(ks,Z)*be*ib).sc(4);H0=I1+(C(ks,Z)*b0*e*ib).sc(4)
 if min(H1.x.l,H0.x.l)<=0:return False
 H=I1/H1.sqrt();H3=H*H*H
 # local requires only k-derivative on all, W-Hessian on k=1
 if ds.l>=-rat(18,100).l and ds.h<=rat(18,100).l and ks.l>=rat(9,10).h:
  if ((be*be*ib*H3).sc(2)).x.l<=0:return False
  if ks.h>=Q:
   hw=(H-H3)*(I1+ib).div(2);Ey=I1-(H+H3).div(2);Ep=-(I1+(H*H).sc(3)).div(2);p=be*ib
   ww=be*Ey-be*Ep*hw+p*hw-(p*(I1-(H*H).sc(3))*hw).div(2)
   if ww.x.l<=0:return False
  return True
 return (b*(e*(I1-H)-I1+h)).x.h<rat(-1,5000).l
def run(j):
 dat=data(j);assert checkside(*dat),j
 sk=[(I(rat(-5,2).l,8*Q),I(0,Q),0)];n=0;ok=0;maxd=0
 while sk:
  a,k,d=sk.pop();n+=1
  if ck(dat,a,k):ok+=1;maxd=max(maxd,d);continue
  assert d<47,(j,a.l/Q,a.h/Q,k.l/Q,k.h/Q)
  if (a.h-a.l)>=1.1*(k.h-k.l):
   q=(a.l+a.h)//2;sk.append((I(a.l,q),k,d+1));sk.append((I(q,a.h),k,d+1))
  else:
   q=(k.l+k.h)//2;sk.append((a,I(k.l,q),d+1));sk.append((a,I(q,k.h),d+1))
 return n,ok,maxd
if __name__=="__main__":
 import multiprocessing as mp,sys
 jobs=list(range(790,2000)) if len(sys.argv)==1 else [int(j) for j in sys.argv[1:]]
 # Neighboring certified fixed points agree at the common endpoint: the
 # small fixed-point box of one slab lies in the large box of its neighbor.
 assert all(790<=j<2000 for j in jobs)
 for j in jobs:
  if j==1999:continue
  a=prop((2*j+1)/2000)[0];b=prop((2*j+3)/2000)[0]
  d=a-b
  assert max(d.x.mag(),d.y.mag())+rat(5,10000).h<rat(2,1000).l
 t=time.time()
 with mp.Pool(4) as p:out=p.map(run,jobs)
 print(len(out),sum(x[0] for x in out),sum(x[1] for x in out),max(x[2] for x in out),time.time()-t)
