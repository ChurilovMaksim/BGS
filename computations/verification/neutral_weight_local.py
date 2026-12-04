#!/usr/bin/env python3
"""Outward local saddle, real Hessian and endpoint-derivative certificate for the original weight.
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
def vartrig(lo,hi):
 m=(lo+hi)//2;r=max(m-lo,hi-m);x=I(m,m)
 ss=taylor(x,'sin',60);cc=taylor(x,'cos',60)
 return I(max(-Q,ss.l-r),min(Q,ss.h+r)),I(max(-Q,cc.l-r),min(Q,cc.h+r))
class C:
 __slots__=('r','i')
 def __init__(a,r,i=None):a.r=r;a.i=i if i is not None else rat(0)
 def __add__(a,b):return C(a.r+b.r,a.i+b.i)
 def __sub__(a,b):return C(a.r-b.r,a.i-b.i)
 def __neg__(a):return C(-a.r,-a.i)
 def __mul__(a,b):return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
 def __truediv__(a,b):
  ds=b.r.sq()+b.i.sq()
  return C((a.r*b.r+a.i*b.i)/ds,(a.i*b.r-a.r*b.i)/ds)
 def sc(a,k):return C(a.r.sc(k),a.i.sc(k))
 def div(a,k):return C(a.r.div(k),a.i.div(k))
 def ab(a):return (a.r.sq()+a.i.sq()).sqrt()
 def sqrt(a):
  h=((a.ab()+a.r).div(2)).sqrt()
  assert h.l>0
  return C(h,a.i/h.sc(2))
def con(a,i=None,b=1):
 return C(rat(a,b),rat(i,b) if i is not None else None)
c0=con(0);c1=con(1)
def expminus(w):
 s,c=vartrig(w.i.l,w.i.h)
 E=I(taylor(I(w.r.h,w.r.h),'expneg',36).l,taylor(I(w.r.l,w.r.l),'expneg',36).h)
 return C(E*c,-(E*s))
def evalall(A,w,k):
 e=expminus(w); B=A*e; iw=c1/w
 delta=(k*B*iw).sc(4)+c1
 assert delta.r.l>0
 H=c1/delta.sqrt();H3=H*H*H; H5=H3*H*H
 R_A=(k*e*iw).sc(4)
 R_w=-((delta-c1)*(c1+iw))
 R_Aw=-(R_A*(c1+iw))
 R_ww=(delta-c1)*((c1+iw)*(c1+iw)+iw*iw)
 R_k=(B*iw).sc(4)
 HA=-(H3*R_A).div(2);HW=-(H3*R_w).div(2)
 HAA=(H5*R_A*R_A).sc(3).div(4)
 HAW=(H5*R_A*R_w).sc(3).div(4)-(H3*R_Aw).div(2)
 HWW=(H5*R_w*R_w).sc(3).div(4)-(H3*R_ww).div(2)
 F=w.sc(2)-A+B*(c1-H)
 fa=-c1+e*(c1-H)-B*HA
 fw=con(2)-B*(c1-H)-B*HW
 aa=-(e*HA).sc(2)-B*HAA
 aw=-(e*(c1-H))-e*HW+B*HA-B*HAW
 ww=B*(c1-H)+(B*HW).sc(2)-B*HWW
 fk=(B*H3*R_k).div(2)
 return F,(fa,fw),((aa,aw),(aw,ww)),fk
A0=con(1727379931682,397416710894,10**12)
W0=con(1237096871106,2425824382053,10**12)
rad=rat(1,10**8)
def widen(t):
 return I(t.l-rad.h,t.h+rad.h)
Ar=C(widen(A0.r),widen(A0.i));Wr=C(widen(W0.r),widen(W0.i))
M=[[con(-171834369,-25114377,10**8),con(-83671843,-15501220,10**8)],
   [con(-83671843,-15501220,10**8),con(-34365096,-3922396,10**8)]]
det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
assert det.ab().l>0
Fc,g,j,fk=evalall(A0,W0,c1)
Fb,_,J,_=evalall(Ar,Wr,c1)
for i in range(2):
 step=M[i][0]*g[0]+M[i][1]*g[1]
 assert max(abs(step.r.l),abs(step.r.h))+max(abs(step.i.l),abs(step.i.h))<rat(1,2*10**8).l
 row=rat(0)
 for j in range(2):
  q=(c1 if i==j else c0)-(M[i][0]*J[0][j]+M[i][1]*J[1][j])
  row=row+I(0,max(abs(q.r.l),abs(q.r.h))+max(abs(q.i.l),abs(q.i.h)))
 assert row.h<rat(1,2).l
assert rat(1172871,10**6).h < Fb.r.l < Fb.r.h < rat(1172875,10**6).l
assert rat(468195,100000).h < Fb.i.l < Fb.i.h < rat(468197,100000).l
def show(z):return (z.l/Q,z.h/Q)
print('stationary root unique and action range',show(Fb.r),show(Fb.i))
eps=rat(1,10**7).h
eta0=rat(397416710894,10**12);off0=rat(373406905265,10**12)
eta=I(eta0.l-eps,eta0.h+eps);off=I(off0.l-eps,off0.h+eps)
ci=con(0,1)
def directional(a,y,k,need_h):
 A=C(a,eta);w=C(a.div(2)+off,y)
 e=expminus(w); B=A*e; iw=c1/w; iw2=iw*iw; iw3=iw2*iw
 delta=(C(k)*B*iw).sc(4)+c1
 assert delta.r.l>0
 H=c1/delta.sqrt();H3=H*H*H
 if not need_h:return (B*H3*B*iw).sc(2).r
 H5=H3*H*H
 ba=e*(c1-A.div(2));by=-(ci*B)
 baa=e*(A.div(4)-c1);bay=-(ci*ba);byy=-B
 ra=(C(k)*(ba*iw-(B*iw2).div(2))).sc(4)
 ry=-(ci*(delta-c1)*(c1+iw))
 raa=(C(k)*(baa*iw-ba*iw2+(B*iw3).div(2))).sc(4)
 ray=-(ci*C(k)*(ba*iw+(ba-B.div(2))*iw2-B*iw3)).sc(4)
 ryy=-((delta-c1)*((c1+iw)*(c1+iw)+iw2))
 ha=-(H3*ra).div(2);hy=-(H3*ry).div(2)
 haa=(H5*ra*ra).sc(3).div(4)-(H3*raa).div(2)
 hay=(H5*ra*ry).sc(3).div(4)-(H3*ray).div(2)
 hyy=(H5*ry*ry).sc(3).div(4)-(H3*ryy).div(2)
 aa=(baa*(c1-H)-(ba*ha).sc(2)-B*haa).r
 ay=(bay*(c1-H)-ba*hy-by*ha-B*hay).r
 yy=(byy*(c1-H)-(by*hy).sc(2)-B*hyy).r
 return aa,ay,yy
def certify(need_h):
 todo=[([I(rat(1665,1000).l,rat(1790,1000).h),I(rat(237,100).l,rat(2485,1000).h)]
        +([] if need_h else [I(rat(99,100).l,Q)]),0)]
 n=0;ok=0;deep=0
 while todo:
  arr,d=todo.pop();n+=1
  try:
   if need_h:
    aa,ay,yy=directional(*arr,one,True)
    result=aa.h<0 and yy.h<0 and (aa*yy-ay.sq()).l>0
   else:
    result=directional(*arr,False).l>0
   if result:
    ok+=1;deep=max(deep,d);continue
  except AssertionError:pass
  assert d<60, [(z.l/Q,z.h/Q) for z in arr]
  j=max(range(len(arr)),key=lambda j:arr[j].h-arr[j].l)
  z=arr[j];m=(z.l+z.h)//2
  for zz in (I(z.l,m),I(m,z.h)):
   q=arr[:];q[j]=zz;todo.append((q,d+1))
 print('local Hessian' if need_h else 'local k derivative',n,ok,deep,flush=True)
certify(True)
certify(False)
