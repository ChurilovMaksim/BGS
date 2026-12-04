#!/usr/bin/env python3
"""Outward exterior and swept-side certificate at the neutral transition.
Python standard library only. Run without -O: assertions certify acceptance.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,functools,sys,time
Q=1<<46
class I:
 __slots__=('l','h')
 def __init__(s,l,h):s.l=l;s.h=h
 def __add__(a,b):return I(a.l+b.l,a.h+b.h)
 def __sub__(a,b):return I(a.l-b.h,a.h-b.l)
 def __neg__(a):return I(-a.h,-a.l)
 def __mul__(a,b):
  v=(a.l*b.l,a.h*b.h,a.l*b.h,a.h*b.l);return I(min(v)//Q,-((-max(v))//Q))
 def __truediv__(a,b):
  assert b.l>0
  return a*I(Q*Q//b.h,-((-Q*Q)//b.l))
 def sc(a,k):
  return I(a.l*k,a.h*k) if k>=0 else I(a.h*k,a.l*k)
 def div(a,k):return I(a.l//k,-((-a.h)//k))
 def sq(a):
  low=0 if a.l<=0<=a.h else min(a.l*a.l,a.h*a.h);high=max(a.l*a.l,a.h*a.h);return I(low//Q,-((-high)//Q))
 def sqrt(a):
  assert a.l>=0
  return I(math.isqrt(Q*a.l),math.isqrt(Q*a.h)+1)
def rat(a,b=1):return I(a*Q//b,-((-a*Q)//b))
one=rat(1); two=rat(2); c19=rat(19,100); threshold=rat(-1,10000); TU=rat(794675916,10**9)
# e^(-.19) using Taylor remainder <1/Q; also sin/cos same at bounded y.
def taylor(x,typ,K):
 t=one;u=rat(0)
 for n in range(K+1):
  sg= ((1,-1)[n%2] if typ=='expneg' else ((1,0,-1,0) if typ=='cos' else (0,1,0,-1))[n%4])
  if sg:u=u+t.sc(sg)
  t=(t*x).div(n+1)
 return I(u.l-1,u.h+1)
E=taylor(c19,'expneg',14)
@functools.lru_cache(None)
def logp(v):
 x=I(v,v);a=(x-one)/(x+one);s=a.sq();f=a;total=rat(0)
 for j in range(65):
  total=total+f.div(2*j+1);f=f*s
 return I(2*total.l-1,2*total.h+1)
@functools.lru_cache(None)
def ab(a):
 if 5*a<=2*Q:return c19,I(a,a)*E
 x=I(a,a);v=rat(1,5)+x.sc(2);lg=I(logp(v.l).l,logp(v.h).h)
 return c19+lg,(x*E)/v
@functools.lru_cache(None)
def trigpoint(v):
 x=I(v,v);return taylor(x,'sin',60),taylor(x,'cos',60)
@functools.lru_cache(None)
def tri(lo,hi):
 m=(lo+hi)//2;r=max(m-lo,hi-m);s,c=trigpoint(m)
 return I(max(-Q,s.l-r),min(Q,s.h+r)),I(max(-Q,c.l-r),min(Q,c.h+r))
from fractions import Fraction as F
import bisect

# (A*100, x*10^12, eta*10^12)
TAB=[(40,190000000000,0),(44,220000000000,20000000000),
 (48,280000000000,60000000000),(52,320000000000,160000000000),
 (56,400000000000,160000000000),(60,460000000000,160000000000),
 (62,490000000000,180000000000),(64,547694515206,188963658777),
 (80,707694515206,188963658777),(84,760000000000,220000000000),
 (88,800000000000,220000000000),(92,840000000000,240000000000),
 (96,880000000000,240000000000),(100,900000000000,260000000000),
 (104,940000000000,240000000000),(108,960000000000,260000000000),
 (112,1000000000000,260000000000),(116,1020000000000,240000000000),
 (120,1040000000000,200000000000),(125,1080000000000,150000000000),
 (130,1150000000000,100000000000),(140,1288612288668,0)]
knots=tuple(F(a,100) for a,x,h in TAB)
xs=tuple(F(x,10**12) for a,x,h in TAB)
hs=tuple(F(h,10**12) for a,x,h in TAB)
@functools.lru_cache(None)
def pp(a):
 v=F(a,Q)
 if v<=F(2,5):
  x=F(7,25)*v+F(39,80)*v*v
  return rat(x.numerator,x.denominator),rat(0)
 if v>=F(14,10):
  x=(F(1,5)+2*v)/3
  t=rat(x.numerator,x.denominator)
  return rat(1288612288668,10**12)+I(logp(t.l).l,logp(t.h).h),rat(0)
 k=bisect.bisect_right(knots,v)-1
 f=(v-knots[k])/(knots[k+1]-knots[k])
 x=xs[k]*(1-f)+xs[k+1]*f
 h=hs[k]*(1-f)+hs[k+1]*f
 return rat(x.numerator,x.denominator),rat(h.numerator,h.denominator)
@functools.lru_cache(None)
def data(a,b):
 xa,ha=pp(a);xb,hb=pp(b)
 x=I(xa.l,xb.h)
 lh=min([ha.l,hb.l]+[rat(v.numerator,v.denominator).l for j,v in zip(knots,hs) if F(a,Q)<=j<=F(b,Q)])
 uh=max([ha.h,hb.h]+[rat(v.numerator,v.denominator).h for j,v in zip(knots,hs) if F(a,Q)<=j<=F(b,Q)])
 sh=a<=rat(81,100).h and b>=rat(63,100).l
 eps=rat(1,10**7).h if sh else 0
 x=I(x.l-eps,x.h+eps)
 e=I(taylor(I(x.h,x.h),'expneg',36).l,taylor(I(x.l,x.l),'expneg',36).h)
 return x,e,I(lh-eps,uh+eps)
def ainside(A,y,k):
 return (A.l>=rat(64,100).h and A.h<=rat(80,100).l and
         y.l>=rat(225,100).h and y.h<=rat(245,100).l and k.l>=rat(98,100).h)
def bound(A,y,k):
 x,e,eta=data(A.l,A.h)
 sn,co=tri(y.l,y.h); inv=k.sc(4)/(x.sq()+y.sq()); ba=A*e; be=eta*e
 b0=ba*co+be*sn;b1=be*co-ba*sn
 R=one+inv*(b0*x+b1*y)
 R0=one+inv*ba*(co*x-sn*y)
 if min(R.l,R0.l)<=0:return None
 if ainside(A,y,k):return -Q
 J=inv*(b1*x-b0*y)
 mod=(R.sq()+J.sq()).sqrt();H=((mod+R).div(2)).sqrt()
 G=TU*x-A+b0*(one-H/mod)-b1*J/(H*mod).sc(2)
 return G.h if G.h<threshold.l else None
def check_sides(A):
 x,e,eta=data(A.l,A.h)
 ba=A*e;be=eta*e
 b=(ba.sq()+be.sq()).sqrt()
 Rmin=one-b*rat(4,5)
 assert Rmin.l>0
 outer=TU*x-A+b*(one/Rmin.sqrt()-one)
 # y=0; along all intervening homotopy values of eta, inverse-root real part
 # is decreasing with k and eta, and the imaginary-cross contribution is nonpositive.
 R=one+ba.sc(4)/x; J=be.sc(4)/x
 mod=(R.sq()+J.sq()).sqrt();H=((mod+R).div(2)).sqrt()
 side=TU*x-A+ba*(one-H/mod)
 return max(outer.h,side.h,(TU*x-A).h)
def solve(aa,bb):
 A=I(aa,bb)
 # Subdivide A first to certify all y=0/gamma sides and |y|>=8 tails.
 todo=[A];worst=-Q
 while todo:
  a=todo.pop();p=check_sides(a)
  if p<threshold.l:worst=max(worst,p);continue
  if a.h-a.l<=2:raise Exception('side fails',a.l/Q,a.h/Q,p/Q)
  mid=(a.l+a.h)//2
  todo.extend([I(a.l,mid),I(mid,a.h)])
 stack=[(A,I(0,8*Q),I(0,Q),0)];n=0;ok=0;maxd=0
 while stack:
  a,y,k,d=stack.pop();n+=1
  g=bound(a,y,k)
  if g is not None:
   worst=max(worst,g);ok+=1; maxd=max(maxd,d);continue
  if d>=68:raise Exception('depth',[(z.l/Q,z.h/Q) for z in [a,y,k]])
  arr=[a,y,k]; i=max(range(3),key=lambda j:(arr[j].h-arr[j].l)*[3,1,1.2][j]); z=arr[i];mid=(z.l+z.h)//2
  for x0 in [I(z.l,mid),I(mid,z.h)]:
   aa=arr[:];aa[i]=x0;stack.append((*aa,d+1))
 return n,ok,maxd,worst
if __name__=='__main__':
 import multiprocessing as mp
 # Partition the A parameter without gaps. Interpolation is global continuous.
 cuts=sorted(set([F(3),*knots]))
 seg=[(rat(a.numerator,a.denominator).l,rat(b.numerator,b.denominator).h) for a,b in zip(cuts[:-1],cuts[1:])]
 now=time.time()
 out=[]
 for i,(l,h) in enumerate(seg):
  r=solve(l,h);out.append(r);print(i,l/Q,h/Q,r,flush=True)
 print('A cells',len(out),'interval nodes',sum(v[0] for v in out),
       'checked leaves',sum(v[1] for v in out),'max depth',max(v[2] for v in out),
       'largest directed G upper',max(v[3] for v in out)/Q,'elapsed',time.time()-now)
