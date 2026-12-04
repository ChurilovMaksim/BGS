#!/usr/bin/env python3
"""Outward inner and outer angular certificate for the actual charged plus neutral pure-J bound.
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
one=rat(1); two=rat(2); c19=rat(19,100); threshold=rat(1433,10000)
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

# All numerical acceptance predicates are outward fixed-point integer interval bounds.
T=rat(23,20);K=9; step=Q//4096
@functools.lru_cache(None)
def exgrid(i):
 x=I(i*step,i*step);assert x.l>=-64*Q and x.h<=64*Q
 y=x.div(64);t=one;s=one
 for j in range(1,21):
  t=(t*y).div(j);s=s+t
 # |y|≤1, e/(21!) < 2^-46; six positive squarings.
 s=I(s.l-1,s.h+1)
 for j in range(6):s=s.sq()
 return s
def ex(x):
 j=x.l//step;k=-((-x.h)//step)
 return I(exgrid(j).l,exgrid(k).h)
@functools.lru_cache(None)
def point(v):
 a=I(v,v);ii=one+a*rat(7,5)
 lg=I(logp(ii.l).l,logp(ii.h).h)
 x=rat(3,20)+rat(47,50)*lg
 e=I(taylor(I(x.h,x.h),'expneg',36).l,taylor(I(x.l,x.l),'expneg',36).h)
 return x,a*e
@functools.lru_cache(None)
def tri(lo,hi):
 m=(lo+hi)//2;r=max(m-lo,hi-m);x=I(m,m).div(4)
 s,c=taylor(x,'sin',60),taylor(x,'cos',60)
 for i in range(2):s,c=(s*c).sc(2),c.sq()-s.sq()
 return I(max(-Q,s.l-r),min(Q,s.h+r)),I(max(-Q,c.l-r),min(Q,c.h+r))
def ab(a):
 xl,bl=point(a.l);xh,bh=point(a.h);return I(xl.l,xh.h),I(bl.l,bh.h)
def alpha(re,im):
 # alpha=|Re sqrt(re+i im)|; use rationalized formula on left half-plane.
 if re.h<0:
  mod=(re.sq()+im.sq()).sqrt();h=((mod-re).sc(2)).sqrt()
  s=im.sq().sqrt()/h
 else:
  mod=(re.sq()+im.sq()).sqrt();v=(mod+re).div(2);s=I(max(0,v.l),max(0,v.h)).sqrt()
 return s
def cert(a,y,k):
 x,b=ab(a);sn,co=tri(y.l,y.h);br=b*co;bi=-(b*sn)
 wr=(x.sq()-y.sq()).div(4);wi=x*y.div(2)
 cr=br*x-bi*y;ci=br*y+bi*x
 al=alpha(wr+k*cr,wi+k*ci)
 if al.l<rat(1,2000).h:return False
 s=k-one;am=alpha(wr+s*cr,wi+s*ci)
 # Compare exp[K(2x-A+Re b-T)/2] cosh(K alpha_minus/2) < sinh(K alpha_plus/2).
 # cosh is increasing for nonnegative alpha; so choose upper for minus and lower for plus.
 aa=I(am.h,am.h).sc(K).div(2);bb=I(al.l,al.l).sc(K).div(2)
 if max(aa.h,bb.h)>60*Q:return False
 rhs=ex(bb)-ex(-bb)
 lhs=ex((x.sc(2)-a+br-T).sc(K).div(2))*(ex(aa)+ex(-aa))
 return lhs.h<rhs.l
def far(a):
 x,b=ab(a);eps=b.sq()*rat(6,5*32)
 mid=x.div(2);aa=mid-eps;bb=aa-b
 if bb.l<rat(1,2000).h:return False
 v=(x.sc(2)-a+eps.sc(2)-T).sc(K).div(2)
 return (ex(v)*(one+ex(-aa.sc(K)))).h < (one-ex(-bb.sc(K))).l
def part(l,h):
 stack=[I(l,h)]
 while stack:
  a=stack.pop()
  if far(a):continue
  assert a.h-a.l>16,("far",a.l/Q,a.h/Q)
  m=(a.l+a.h)//2;stack.extend([I(a.l,m),I(m,a.h)])
 stack=[(I(l,h),I(0,32*Q),I(0,Q),0)]; n=0;ok=0;deep=0
 while stack:
  a,y,k,d=stack.pop();n+=1
  if cert(a,y,k):
   ok+=1; deep=max(deep,d);continue
  assert d<65,("inner",a.l/Q,a.h/Q,y.l/Q,y.h/Q,k.l/Q,k.h/Q)
  arr=[a,y,k];i=max(range(3),key=lambda j:(arr[j].h-arr[j].l)*[3,1,1.3][j])
  z=arr[i];m=(z.l+z.h)//2
  for zz in [I(z.l,m),I(m,z.h)]:
   ar=arr[:];ar[i]=zz;stack.append((*ar,d+1))
 return n,ok,deep
if __name__=='__main__':
 import multiprocessing as mp
 seg=[(rat(i,20).l,rat(i+1,20).h) for i in range(82)]
 now=time.time()
 with mp.Pool(4) as pool:out=pool.starmap(part,seg)
 print(len(out),sum(v[0] for v in out),sum(v[1] for v in out),max(v[2] for v in out),'seconds',time.time()-now)
