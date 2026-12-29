#!/usr/bin/env python3
"""Directed exact finite logarithmic prefix on the literal three-level map."""
from fractions import Fraction as Q
from math import comb
from functools import lru_cache
import json
from cycle35_input import gauge,pi_lo,pi_hi,sqlo,ck,flo,ce
K=4096; SCALE=10**50
Hflo=[0]
for k in range(1,K+1): Hflo.append(Hflo[-1]+SCALE//k)

def logunit(x):
 ck(1<=x<=2,'log unit')
 z=(x-1)/(x+1); Z=z*z; p=z; s=Q(0)
 for j in range(50): s+=2*p/(2*j+1);p*=Z
 return s,s+2*p/(101*(1-Z))
L2=logunit(Q(2))
@lru_cache(None)
def logratio(a,b):
 x=Q(a,b);k=0
 while x>2:x/=2;k+=1
 ck(x>=1,'log argument');lo,hi=logunit(x)
 return lo+k*L2[0],hi+k*L2[1]
@lru_cache(None)
def H(m):
 ck(m>=0,'harmonic index')
 if m<=K:return Q(Hflo[m],SCALE),Q(Hflo[m]+m,SCALE)
 lo,hi=logratio(m,K);delta=(Q(1,m)-Q(1,K))/2
 e=(Q(1,K**3)+Q(1,2*K*K))/6
 return Q(Hflo[K],SCALE)+lo+delta,Q(Hflo[K]+K,SCALE)+hi+delta+e

def powers(m,d):
 if m<=0:return [0]*(d+1)
 a=[m]
 for j in range(1,d+1):
  u=(m+1)**(j+1)-1-sum(comb(j+1,k)*a[k] for k in range(j));ck(u%(j+1)==0,'power sum');a.append(u//(j+1))
 return a

def pseudopolysum(c,m,skip):
 # c[0]/k + c[1] + c[2] k + ...
 a,b=H(m);p=powers(m,len(c)-2);s=sum((x*y for x,y in zip(c[1:],p)),Q(0))
 if skip>1:
  x,y=H(m//skip);a-=y/skip;b-=x/skip
  pp=powers(m//skip,len(c)-2);s-=sum((x*y*skip**j for j,(x,y) in enumerate(zip(c[1:],pp))),Q(0))
 ck(c[0]>=0,'harmonic coefficient');return s+c[0]*a,s+c[0]*b

def row(n):
 B=8*n+1;H0=1+4*n;A=Q(41,5);lam=Q(82,5)*pi_lo
 aq=Q(16,1000)*B+Q(5,328)*Q(4,3)*(A*H0+B)
 bl=2*H0/pi_lo+(Q(82,5)+B)/4+Q(20,82)*(A*H0+B)
 ck(aq<Q(40) and bl<Q(500) and Q(500,40)<lam/4,'row regime')
 return ce(aq,10**9),ce(bl,10**9)

def level(n):
 N=41**n;T=5*N//41;m=(N-1)//4;S=Q(m,N);lo,hi=H(m);lo/=N;hi/=N
 for j in range(n):
  P=41**j;d=m//(T//P);a,b=H(d);c=Q(336,41*P);lo+=c*a;hi+=c*b
  S+=(Q(1,P)-Q(1,P*41))*d
 Sn=Q(m-m//5,N);s=Q(N,10**80);E,g,_,L=gauge(n);u=Q(82,5)*pi_hi*E/4;v=(Q(41,5)*g)**2;Ys=180*s*s*T/sqlo(L);Y=Q(41,5)*Ys
 lin=2*(S*(u+Y)+Q('1.151')*s*Sn);rem=8*(500*u+40*v)
 # Alternate native lower: second-order trace on every positive bare valuation layer.
 low=Q(0);layers=[]
 for j in range(n):
  P=41**j;d=m//(T//P);q=[Q(1,P),-(E+(Ys if j else 0))/P,-g*g/(2*P*P)]
  def qv(k):return q[0]+q[1]*k+q[2]*k*k
  if qv(1)<=0:continue
  a,b=1,d
  while a<b:
   k=(a+b+1)//2
   if qv(k)>0:a=k
   else:b=k-1
  ck(qv(a)>0 and (a==d or qv(a+1)<=0),'positive endpoint');d=a
  c=[Q(0)]*5
  for i,x in enumerate(q):
   for k,y in enumerate(q):c[i+k]+=x*y
  a,b=pseudopolysum(c,d,41 if j else 1);a*=Q(41*P,5);ck(a>=0,'layer lower');low+=a
  layers.append({'j':j,'positive_count':str(d-(d//41 if j else 0)),'lower_floor_e12':flo(a,10**12)})
 return {'n':n,'bare_e12':[flo(lo,10**12),ce(hi,10**12)],'linear_ceil_e12':ce(lin,10**12),'remainder_ceil_e12':ce(rem,10**12),'row_bounds_e9':row(n),'all_layer_lower_floor_e12':flo(low,10**12),'best_lower_floor_e12':flo(max(lo-lin-rem,low),10**12),'complete_upper_ceil_e12':ce(hi+lin+rem,10**12),'layers':layers}

def controls():
 for m in range(1,100):
  t=sum((Q(1,k) for k in range(1,m+1)),Q(0));lo,hi=H(m);ck(lo<=t<=hi,'direct harmonic')
 for m in (4097,4100,4121):
  t=sum((Q(1,k) for k in range(1,m+1)),Q(0));lo,hi=H(m);ck(lo<t<hi,'trapezoid harmonic')
 for m in range(1,32):
  for f in (1,3,5):
   c=[Q(3,7),Q(-2,7),Q(3,11),Q(-1,17),Q(1,31)];lo,hi=pseudopolysum(c,m,f)
   t=sum((sum(x*k**j for j,x in enumerate(c))/k for k in range(1,m+1) if f==1 or k%f),Q(0));ck(lo<=t<=hi,'direct Laurent sum')
 return 99+3+31*3
if __name__=='__main__': print(json.dumps({'exact_direct_controls':controls(),'levels':[level(n) for n in (30,31,32)]},sort_keys=True,indent=2))
