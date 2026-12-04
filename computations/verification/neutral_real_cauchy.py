#!/usr/bin/env python3
"""Outward certificate for the subcritical moving Cauchy circles.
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
one=rat(1); two=rat(2); c19=rat(19,100); threshold=rat(1,5)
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
 x=I(a,a)
 if 5*a<=2*Q:
  cf=rat(7,25)+x*rat(39,80); f=x*cf; e=taylor(f,'expneg',14);return f,x*e,cf,e
 v=rat(1,5)+x.sc(2);lg=I(logp(v.l).l,logp(v.h).h);e=E/v
 return c19+lg,x*e,(c19+lg)/x,e
@functools.lru_cache(None)
def trigpoint(v):
 x=I(v,v);return taylor(x,'sin',60),taylor(x,'cos',60)
@functools.lru_cache(None)
def tri(lo,hi):
 m=(lo+hi)//2;r=max(m-lo,hi-m);s,c=trigpoint(m)
 return I(max(-Q,s.l-r),min(Q,s.h+r)),I(max(-Q,c.l-r),min(Q,c.h+r))
def check(A,y,k):
 xl,bl,cl,el=ab(A.l);xh,bh,ch,eh=ab(A.h); x=I(xl.l,xh.h);b=I(bl.l,bh.h); e=I(eh.l,el.h)
 if 5*A.h<=2*Q:cf=I(cl.l,ch.h)
 else:cf=x/A
 sn,co=tri(y.l,y.h); den=x.sq()+y.sq(); mult=k*b.sc(4)/den
 R=one+mult*(x*co-y*sn)
 if R.l<=0:return False
 J=-(mult*(y*co+x*sn)); mod=(R.sq()+J.sq()).sqrt();H=((mod+R).div(2)).sqrt()
 G=cf*rat(3,4)-one+e*(co*(one-H/mod)+sn*J/((H*mod).sc(2)))
 return G.h <rat(-1,2000).l
def solve(lo,hi):
 stack=[(I(lo,hi),I(0,8*Q),I(0,Q),0)];n=0;ok=0;maxd=0
 while stack:
  a,y,k,d=stack.pop();n+=1
  if check(a,y,k):ok+=1; maxd=max(maxd,d);continue
  if d>=68:raise Exception('depth',[(z.l/Q,z.h/Q) for z in [a,y,k]])
  arr=[a,y,k]; i=max(range(3),key=lambda j:(arr[j].h-arr[j].l)*[3,1,1.2][j]); z=arr[i];mid=(z.l+z.h)//2
  for x in [I(z.l,mid),I(mid,z.h)]:
   aa=arr[:];aa[i]=x;stack.append((*aa,d+1))
 return n,ok,maxd
a=sys.argv
if __name__=='__main__':
 import multiprocessing as mp
 # endpoints cover [0,3]; .4 is rational (rounding -> overlapping strips)
 seg=[(max(rat(1,200).l,rat(i,10).l),rat(i+1,10).h) for i in range(30)]
 now=time.time()
 with mp.Pool(4) as pool:
  for i,s in enumerate(pool.starmap(solve,seg)):print(i,s,flush=True)
 print('elapsed',time.time()-now,flush=True)
