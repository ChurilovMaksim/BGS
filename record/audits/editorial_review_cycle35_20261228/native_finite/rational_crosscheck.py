#!/usr/bin/env python3
"""Recovered independent exact rational finite native comparison certificate."""
from fractions import Fraction as Q
from math import factorial,isqrt
from itertools import product
import json

def ck(b,m):
 if not b:raise ArithmeticError(m)
def flo(x,S):return x.numerator*S//x.denominator
def ce(x,S):return -flo(-x,S)
B=10**36;F=10**30;Z=10**60

def sqlo(x):
 x=Q(x);return Q(isqrt(x.numerator*Z*Z//x.denominator),Z)
def squp(x):return sqlo(x)+Q(1,Z)
def atan_bounds(q,n):
 t=sum((Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n)),Q(0));u=t+Q((-1)**n,(2*n+1)*q**(2*n+1));return min(t,u),max(t,u)
a,b=atan_bounds(5,60);c,d=atan_bounds(239,20)
lo,hi=16*a-4*d,16*b-4*c
pi_lo=Q(flo(lo,B),B);pi_hi=pi_lo+Q(1,B)
ck(pi_lo<lo<hi<pi_hi,'Machin interval'); ck(pi_lo>Q(157,50) and pi_hi<Q(22,7),'pi guards')
PI=flo(pi_lo,B)
rem=ce(Q(22,7)**42/factorial(42),B); facts=[factorial(i)*B**(i-1) for i in range(1,42,2)]

def raw_marks():
 R={0:4,1:2,-1:2,6:-1,-6:-1,8:-1,-8:-1,7:-2,-7:-2}; marks={}
 for x,y in product(range(-9,10),(-1,0,1)):
  a,b=((2000*(abs(x)==7)+100*R.get(x,0)-400*(x==0),5*(R.get(x+1,0)-R.get(x-1,0))) if y==0 else (-3*R.get(x,0),-4*y*R.get(x,0)))
  if a or b:marks[x,y]=(a,b)
 ck(len(marks)==32 and sum(a*a+b*b for a,b in marks.values())==6603300,'raw norm')
 ck(sum(squp(a*a+b*b) for a,b in marks.values())/4000<Q(1151,1000),'Wiener')
 ck(all(marks.get((-x,-y))==(a,-b) for (x,y),(a,b) in marks.items()),'Hermitian marks')
 def S(v):x,y=v;return 3*x+2*y,4*x+3*y
 def norm(v):x,y=v;return y*y-2*x*x
 ck(len(set(norm(v) for v in marks))==len(set(norm(v)%41 for v in marks)) and all(norm(v)%41 for v in marks),'primitive norm')
 buckets={}; inverse=0;tangents=0
 for v in marks:
  w=v; orb=[]
  for _ in range(5):orb.append(tuple(x%41 for x in w));w=S(w)
  ck(len(set(orb))==5 and tuple(x%41 for x in w)==tuple(x%41 for x in v),'orbit period')
  buckets.setdefault((norm(v),tuple(sorted(orb))),[]).append(v)
 ck(sorted(sorted(v) for v in buckets.values() if len(v)>1)==[[(-1,-1),(-1,1)],[(1,-1),(1,1)]],'alias buckets')
 for u,v in product(marks,repeat=2):
  hits=[];w=u
  for l in range(5):
   if all((a+b)%41==0 for a,b in zip(w,v)):hits.append(l)
   w=S(w)
  if hits and norm(u)==norm(v):
   inverse+=1;sm=(3*u[0]-2*u[1],-4*u[0]+3*u[1])
   ck(sum(tuple(-x for x in w)==v for w in (sm,u,S(u)))==1,'actual inverse center')
  else:
   w=u;hits=[]
   for l in range(5):
    if (w[0]*v[1]-w[1]*v[0])%41==0:hits.append(l)
    w=S(w)
   ck(len(hits)<=1,'regular tangent uniqueness mod41'); tangents+=bool(hits)
 ck(inverse==36 and tangents==316,'inverse and regular residue tally')
 pairs=[(u,S(u)) for u in marks if S(u) in marks];ck(len(pairs)==2,'exact alias lag')
 ck(sum(marks[u][0]*marks[v][0]+marks[u][1]*marks[v][1] for u,v in pairs)==-56,'alias overlap')
 r=17;mod=41
 for n in range(1,33):
  if n>1:
   roots=[r+j*mod for j in range(41) if (r+j*mod)**2%(mod*41)==2];ck(len(roots)==1,'Hensel lift');r=roots[0];mod*=41
  lam=(3+2*r)%mod;T=5*mod//41
  ck(pow(lam,T,mod)==1 and (n==1 or pow(lam,T//41,mod)!=1),'split order')
  if n==2:ck(pow(lam,5,41**2)==1+2*41,'Pell LTE seed')
 return {'marks':len(marks),'ordered_pairs':len(marks)**2,'inverse_pairs':inverse,'regular_tangent_pairs':tangents,'Hensel_levels':32}

def sine_abs_lower(k,T):
 y=k*(B//4);j=(y+PI)//(2*PI);x=abs(y-2*j*PI);ck(x<=PI,'range reduction')
 power=x;xsq=x*x;t=0
 for i,den in enumerate(facts):
  t+=(-1)**i*(power//den);power*=xsq
 correction=2*j+ce(Q(k,16*T*T),B)
 return max(0,abs(t)-len(facts)-rem-correction)

def gauge(n,L=None,ratio=None,tau=Q(1,10**80),sharp=True):
 ck(tau==Q(1,10**80),'literal pin')
 N=41**n;T=5*N//41;s=N*tau;sig=Q(66037,160000);kap=s*s*T
 if L is None:L=10**({30:19,31:22,32:24}[n])
 if ratio is None:ratio={30:19,31:17,32:16}[n]
 H=Q(9,8)+128*(n-1);G=Q(9,8)+32*(n-1)
 ck(4*41**(n//2)*L<T<10**51 and Q(1151,1000)**2*(squp(2*H)+squp(2*G)*(1+Q(6*L,T)))<180,'gauge regime')
 ck(125*Q(1151,1000)<150 and 150*s<Q(1,10),'small skew')
 b=150*s;h=s*squp(sig*T/(8*L));d=2*b*h+b*s;c=s+d;h2=Q(1800,28)*kap/L
 g=squp(sig*kap)+180*kap/sqlo(L)
 E=T*(2*b**3+2*b*h*h+4*b*b*h+h2*(2*c+d)+c*d)+42*L*g*squp(2*L+1)/T
 S=L;st=Q(0)
 while S:
  C=(S+ratio-1)//ratio if S>1 else 0;ck(0<=C<S,'cut descent')
  fac=(squp((Q(1,C)-Q(1,S))/2)/pi_lo if C else squp(Q(1,2))/pi_lo) if sharp else (squp(Q(1,2*C))/pi_lo if C else 1/pi_lo)
  st+=g*g*fac*(2*squp(2*C+1)+squp(2*(S-C)));S=C
 E+=st;delta=E/4+g/(2*pi_lo)
 return E,g,delta,L

def bounds(n,M=16384):
 N=41**n;T=5*N//41;s=Q(N,10**80)
 E,g,delta,L=gauge(n);old=gauge(n,10**(22 if n==30 else 24),16,sharp=False)[2]
 ck(max(delta,old)<Q({30:1345,31:353,32:965}[n],{30:10**12,31:10**9,32:10**7}[n]),'old guard')
 tot=0;positive=0
 for k in range(1,M+1):
  q=max(Q(0),1-k*E-k*k*g*g/2,1-k*(pi_hi*E/2+g));q=Q(flo(q,F),F)
  t=2*q**4-Q(1,N)
  if t<=0:continue
  positive+=1;sn=sine_abs_lower(k,T);y_hi=k*(B//4)+ce(Q(k,16*T*T),B)
  tot+=flo(2*Q(sn,y_hi)**2*t,F)
 centered=Q(41,20)/pi_hi*(2-Q(1,N)+Q(tot,F))
 c={30:3365885,31:12821,32:48}[n];Rlo=sqlo(N);Rhi=squp(N);dhi=1/(c*Rlo);rel=Q(158*N,100*10**80)*c*Rhi
 ck(rel<1 and dhi<1,'Poisson bound');ipr=(Q(2,c)+2*(1+8*n)/Rlo)/((1+(1-dhi)**2)*(1-rel)**4)
 stationary=2*ipr**2+2*ipr/Rlo
 punc=centered-stationary
 ck(punc>Q({30:'16.3987',31:'16.3987',32:'16.3552'}[n]),'independent rational punctured')
 # Exact arcsin bracket, including stationary-subtracted mean. Bound (asin x)/x ≤1+2x².
 x=Q(1,4*T);alo=x/pi_hi;ahi=x*(1+2*x*x)/pi_lo
 late_lo=2*alo*(2*N-1-stationary);late_hi=2*ahi*(2*N-1)
 ck(late_lo>Q('2.610141066707') and late_hi<Q('2.610141066708'),'late')
 epslo=Q(5,820)/pi_hi;epshi=Q(5,820)/pi_lo;u=E/4;v2=(g/(2*pi_lo))**2;split=Q({30:248,31:259,32:280}[n],1000)
 tinylo=Q(280,41)-14*u/(epslo*split)-28*v2/(epslo*(1-split))**2
 groups=[(T//41**r-T//41**(r+1),8*(r+1)) for r in range(n-1)]+[(T//41**(n-1)-1,8*n),(1,8*n+1)]
 ck(sum(q for q,d in groups)==T and sum(q*d for q,d in groups)==N,'bare census')
 dsq=sum(q*d*d for q,d in groups);ck(5*(dsq-N)==37*(N-1),'bare census pairs')
 tinyhi=Q(dsq-N,N)+8*(8*n+1)*(2*u+2*v2/(1-epshi))/(1-epshi)
 ck(tinylo>Q({30:'6.82926',31:'6.82926',32:'6.6105'}[n]) and tinyhi<Q({30:'7.400000001',31:'7.400001',32:'7.416'}[n]),'rational hybrid')
 ck(8*(8*n+1)*delta<Q('.199'),'all-scale unchanged')
 D=10**24; capE=ce(E,D);capg=ce(g,D);capmove=ce(pi_hi*E/2+g,D);V=Q(0);layers=[]
 for j in range(4 if n<32 else 3):
  Pj=41**(j+1);p_j=41**j;rows=0;total=0;sumv=0
  for k in range(Pj//4+1,7*Pj//20+1):
   if j and k%41==0:continue
   total+=1;w_num=4*Pj-8*abs(10*k-3*Pj);ck(w_num>0,'support')
   w1=D-k*capmove;dir=D-k*(capE+capg) if j else D-k*capE-(k*k*capg*capg+2*D-1)//(2*D)
   z=max(0,w1,dir)
   if z:rows+=1;sumv+=(z*w_num)**2
  ck(total==4*41**j,'disjoint Pell layer');v=Q(sumv,(D*p_j*Pj)**2);V+=v;layers.append([j,total,rows,flo(v,10**12)])
 A0=10**6;angular=(20*(7+175*13)+1280)*(Q(35,A0*A0)+Q(14,10*A0))+Q(1368,A0)+Q(60,N)
 near=V-16-Q(8,3)-Q(312,175)-angular
 ck(V>Q({30:'21.74011',31:'21.73752',32:'21.45230'}[n]) and near>Q({30:'1.2235',31:'1.2209',32:'.9356'}[n]),'rational V lower')
 return {'n':n,'E_upper_e24':ce(E,10**24),'gamma_upper_e24':ce(g,10**24),'delta_upper_e18':ce(delta,10**18),'positive_harmonics':positive,'punctured_floor_e12':flo(punc,10**12),'tiny_lower_floor_e12':flo(tinylo,10**12),'tiny_upper_ceil_e12':ce(tinyhi,10**12),'V_lower_floor_e12':flo(V,10**12),'near_lower_floor_e12':flo(near,10**12),'layers':layers,'late_lower_floor_e12':flo(late_lo,10**12),'late_upper_ceil_e12':ce(late_hi,10**12)}

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--negative',choices=['pin','cut','scope','harmonics']);args=p.parse_args()
 if args.negative=='pin':gauge(32,tau=Q(1,10**79))
 if args.negative=='cut':gauge(32,L=10**40)
 if args.negative=='scope':gauge(33,L=10**24,ratio=16)
 if args.negative=='harmonics':bounds(32,M=48)
 ck(not args.negative,'negative unexpectedly passed')
 print(json.dumps({'arithmetic':raw_marks(),'pi_lower_e36':PI,'pi_upper_e36':PI+1,'sine_horner_remainder_e36':rem,'levels':[bounds(n) for n in (30,31,32)]},indent=2,sort_keys=True))
