#!/usr/bin/env python3
"""Independent Arb harmonic evaluation and Newton polynomial sum."""
from fractions import Fraction as Q
from math import comb
from flint import arb,ctx
from arb_input import gauge,ck,A,ce,flo
import argparse,json

def H(n):return arb(n+1).digamma()-arb(1).digamma() if n else arb(0)
def newton(fn,m,d):
 if m<=0:return Q(0)
 v=[fn(k) for k in range(1,d+2)];s=Q(0);i=1
 while v:
  s+=v[0]*comb(m,i);i+=1;v=[b-a for a,b in zip(v,v[1:])]
 return s

def level(n):
 N=41**n;T=5*N//41;m=(N-1)//4;Pbare=H(m)/N;S=Q(m,N)
 for i in range(n):
  P=41**i;d=m//(T//P);Pbare+=A(Q(336,41*P))*H(d);S+=(Q(1,P)-Q(1,41*P))*d
 Sn=Q(m-m//5,N);s=A(Q(N,10**80));E,g,_=gauge(n);L=10**{30:19,31:22,32:24}[n];u=A(Q(82,5))*arb.pi()*E/4;v=(A(Q(41,5))*g)**2;Ys=180*s*s*T/A(L).sqrt();Y=A(Q(41,5))*Ys
 lin=2*(A(S)*(u+Y)+A('1.151')*s*A(Sn));rem=8*(500*u+40*v)
 B=8*n+1;H0=1+4*n;lam=A(Q(82,5))*arb.pi();rho=A(Q(41,5));aq=A('.016')*B+arb.pi()/(4*lam)*A(Q(4,3))*(rho*H0+B)
 bl=2*H0/arb.pi()+(lam/arb.pi()+B)/4+4*arb.pi()/lam*(rho*H0+B)
 ck(aq<40 and bl<500 and A('12.5')<lam/4,'directed row regime')
 low=arb(0);layers=[];ee=Q(ce(E,48),10**48);gg=Q(ce(g,48),10**48);yy=Q(ce(Ys,48),10**48)
 for i in range(n):
  P=41**i;d=m//(T//P)
  def q(k):return Q(1,P)-Q(k,P)*(ee+(yy if i else 0))-Q(k,P)**2*gg**2/2
  if q(1)<=0:continue
  a,b=1,d
  while a<b:
   k=(a+b+1)//2
   if q(k)>0:a=k
   else:b=k-1
  ck(q(a)>0 and (a==d or q(a+1)<=0),'positive endpoint');d=a
  c=Q(1,P**2)
  def poly(k):return (q(k)**2-c)/k
  h=H(d);s=newton(poly,d,3)
  if i:h-=H(d//41)/41;s-=newton(lambda k:poly(41*k),d//41,3)
  z=A(Q(41*P,5))*(A(c)*h+A(s));ck(z>=0,'nonnegative lower');low+=z
  layers.append({'j':i,'positive_count':str(d-(d//41 if i else 0)),'lower_floor_e12':flo(z,12)})
 return {'n':n,'bare_e12':[flo(Pbare,12),ce(Pbare,12)],'linear_ceil_e12':ce(lin,12),'remainder_ceil_e12':ce(rem,12),'all_layer_lower_floor_e12':flo(low,12),'best_lower_floor_e12':max(flo(Pbare-lin-rem,12),flo(low,12)),'complete_upper_ceil_e12':ce(Pbare+lin+rem,12),'layers':layers}
p=argparse.ArgumentParser();p.add_argument('--bits',default=256,type=int);a=p.parse_args();ctx.prec=a.bits
print(json.dumps({'levels':[level(n) for n in (30,31,32)]},sort_keys=True,indent=2))
