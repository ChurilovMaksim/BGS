#!/usr/bin/env python3
"""Recovered independent Arb computation; no rational output is read."""
from fractions import Fraction as Q
import argparse,json
from flint import arb,ctx
def ck(b,m):
 if not b:raise ArithmeticError(m)
def A(x):return arb(x.numerator)/x.denominator if isinstance(x,Q) else arb(x)
def flo(x,d=12):
 v=(x.lower()*10**d).floor().unique_fmpz();ck(v is not None,'floor');return int(v)
def ce(x,d=12):
 v=(x.upper()*10**d).ceil().unique_fmpz();ck(v is not None,'ceil');return int(v)
def gauge(n,L=None,ratio=None,sharp=True):
 N=41**n;T=5*N//41;s=A(Q(N,10**80));sig=A(Q(66037,160000));kap=s*s*T;pi=arb.pi()
 if L is None:L=10**({30:19,31:22,32:24}[n])
 if ratio is None:ratio={30:19,31:17,32:16}[n]
 H=Q(9,8)+128*(n-1);G=Q(9,8)+32*(n-1);a=A(Q(1151,1000))
 ck(4*41**(n//2)*L<T<10**51 and a*a*(A(2*H).sqrt()+A(2*G).sqrt()*(1+A(Q(6*L,T))))<180,'gauge regime')
 b=150*s;h=s*(sig*T/(8*L)).sqrt();d2=2*b*h+b*s;c=s+d2;h2=180*kap/(A(Q(14,5))*L)
 E=T*(2*b**3+2*b*h*h+4*b*b*h+h2*(2*c+d2)+c*d2)
 g=(sig*kap).sqrt()+180*kap/A(L).sqrt();E+=42*L*g*A(2*L+1).sqrt()/T
 S=L
 while S:
  C=(S+ratio-1)//ratio if S>1 else 0;ck(0<=C<S,'cut descent')
  if sharp: fac=A((Q(1,C)-Q(1,S))/2).sqrt()/pi if C else 1/(A(2).sqrt()*pi)
  else:fac=A(Q(1,2*C)).sqrt()/pi if C else 1/pi
  E+=g*g*fac*(2*A(2*C+1).sqrt()+A(2*(S-C)).sqrt());S=C
 return E,g,E/4+g/(2*pi)
def run(n):
 N=41**n;T=5*N//41;pi=arb.pi();eps=5/(820*pi);E,g,delta=gauge(n)
 old=gauge(n,10**(22 if n==30 else 24),16,False)[2];bound=A({30:'1.345e-9',31:'3.53e-7',32:'9.65e-5'}[n]);ck(delta<bound and old<bound,'old bound')
 c={30:3365885,31:12821,32:48}[n];R=A(N).sqrt();d=1/(c*R);r=1-d;rel=r*A(Q(158*N,100*10**80))/d;ck(0<d and d<1 and rel<1,'Poisson')
 ipr=((2-d)/c+2*(1+8*n)/R)/(1+r*r)/(1-rel)**4;alpha=A(Q(1,4*T)).asin()/pi;angle=A(Q(1,4*T)).asin()*T
 H=A(0);positive=0
 for k in range(1,16385):
  q=max(A(0),(1-k*E-k*k*g*g/2).lower(),(1-2*pi*k*delta).lower())
  if q>0 and 2*q**4>A(Q(1,N)):
   y=k*angle;sn=y.sin()/y;H+=2*sn*sn*(2*q**4-A(Q(1,N)));positive+=1
 stat=2*ipr*ipr+2*ipr/R;punc=alpha*N*(2-A(Q(1,N))+H)-stat
 late_lo=2*alpha*(2*N-1-stat);late_hi=2*alpha*(2*N-1);ck(late_lo>A('2.610141066707') and late_hi<A('2.610141066708'),'late')
 u=E/4;v2=(g/(2*pi))**2;split=A(Q({30:248,31:259,32:280}[n],1000))
 low=A(Q(280,41))-14*u/(eps*split)-28*v2/(eps*(1-split))**2
 upper=A(Q(37*(N-1),5*N))+8*(8*n+1)*(2*u+2*v2/(1-eps))/(1-eps)
 ck(punc>A({30:'16.3987',31:'16.3987',32:'16.3552'}[n]) and low>A({30:'6.82926',31:'6.82926',32:'6.6105'}[n]) and upper<A({30:'7.400000001',31:'7.400001',32:'7.416'}[n]),'strengthened counts')
 D=10**36;Ee=ce(E,36);ge=ce(g,36);de=ce(2*pi*delta,36);V=Q(0);layers=[]
 for j in range(4 if n<32 else 3):
  Pj=41**(j+1);p_j=41**j;den=2*D*D*p_j;numsum=0;cnt=0;tot=0
  for k in range(Pj//4+1,7*Pj//20+1):
   if j and k%41==0:continue
   tent=4*Pj-8*abs(10*k-3*Pj);ck(tent>0,'support');tot+=1
   w=2*D*(D-k*de)
   direct=2*D*(D-k*(Ee+ge)) if j else 2*D*D-2*k*Ee*D-k*k*ge*ge
   x=max(0,w,direct)
   if x:numsum+=(x*tent)**2;cnt+=1
  ck(tot==4*41**j,'layer cardinality');val=Q(numsum,den*den*Pj*Pj);V+=val
  layers.append([j,tot,cnt,val.numerator*10**12//val.denominator])
 A0=10**6;angular=(20*(7+175*13)+1280)*(Q(35,A0*A0)+Q(14,10*A0))+Q(1368,A0)+Q(60,N);near=V-16-Q(8,3)-Q(312,175)-angular
 return {'n':n,'E_upper_e24':ce(E,24),'gamma_upper_e24':ce(g,24),'delta_upper_e18':ce(delta,18),'positive_harmonics':positive,'punctured_floor_e12':flo(punc),'tiny_lower_floor_e12':flo(low),'tiny_upper_ceil_e12':ce(upper),'V_lower_floor_e12':V.numerator*10**12//V.denominator,'near_lower_floor_e12':near.numerator*10**12//near.denominator,'layers':layers,'late_lower_floor_e12':flo(late_lo),'late_upper_ceil_e12':ce(late_hi)}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=256);args=p.parse_args();ctx.prec=args.bits
 print(json.dumps({'levels':[run(n) for n in (30,31,32)]},indent=2,sort_keys=True))
