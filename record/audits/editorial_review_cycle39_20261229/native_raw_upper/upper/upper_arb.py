#!/usr/bin/env python3
from fractions import Fraction as Q
from math import comb
from flint import arb,ctx
from arb_input import A,gauge,ck,ce,flo
import argparse,json

def finite_sum(fn,l,u,d):
 if l>u:return Q(0)
 f=[fn(l+k) for k in range(d+1)];ans=Q(0);i=1
 while f:ans+=f[0]*comb(u-l+1,i);i+=1;f=[b-a for a,b in zip(f,f[1:])]
 return ans

def W(N,H,r):
 t=Q(H,N);return sum((finite_sum(lambda k:256*(k*t-c)**2*(k*t)**r,l,u,r+2) for l,u,c in [(5*N//(4*H)+1,3*N//(2*H),Q(5,4)),(3*N//(2*H)+1,7*N//(4*H),Q(7,4))]),Q(0))

def guard(n):
 pi=arb.pi();lam=A(Q(82,5))*pi;lam0=A('51.5');d=A('38.625');rho=A(Q(41,5));B=8*n+1;local=[285,460,740];global_=[740,1240,2050]
 ck(lam>lam0 and lam<52,'scaled grid')
 for r,T in enumerate((1024,2816,6208)):
  J=256*A(Q(3,2))**r
  ck(J/A('.999')**2+T/(A('.999')**3*d)<local[r] and J*pi**2/4+T*pi**3/(8*d)<global_[r],'independent atom-smooth guard')
 # Use the same conservative directed lower lambda=51.5 for exact cap comparison.
 def R(r,c):return (local[r]*(2*rho*sum(1/(A(j)-c)**2 for j in range(1,101))+(B-8)/(1-c)**2)+global_[r]*(2*rho/(100-c)+2*B/(101-c)**2))/lam0**2
 q=R(2,3/lam0)/2;der=R(1,A(0));s=R(1,3/lam0)+der;t=(R(0,A('.25'))+R(0,A(0)))/3+der;F=global_[0]*(4*rho+2*B)/lam0**2
 b=A('2.667')*(2*rho+4*(2*rho+B-8))/lam0+4*(R(0,A(0))+F)/lam0+der
 ck(q<45 and s<120 and t<120 and b<120 and A(Q(120,45))<3,'complete row inequality')
 return der,{'quadratic_e12':ce(q,12),'derivative_e12':ce(der,12),'small_linear_e12':ce(s,12),'moderate_linear_e12':ce(t,12),'large_linear_e12':ce(b,12)}

def level(n):
 N=41**n;T=5*N//41;s=A(Q(N,10**80));E,g,_=gauge(n);L=10**{30:19,31:22,32:24}[n];u=A(Q(82,5))*arb.pi()*E/4;v2=(A(Q(41,5))*g)**2;Y=A(Q(41,5))*180*s*s*T/A(L).sqrt();V=W(N,1,0)/N**2;S=W(N,1,1)/N
 for j in range(n):
  H=T//41**j;V+=(Q(1,41**(2*j))-Q(1,41**(2*j+2)))*W(N,H,0);S+=(Q(1,41**j)-Q(1,41**(j+1)))*W(N,H,1)
 Sn=(W(N,1,1)-W(N,5,1))/N;der,row=guard(n);lin=2*(der*u+A(S)*Y+A(Sn)*A('1.151')*s);rem=8*(120*u+45*v2)
 return {'n':n,'complete_upper_ceil_e12':ce(A(V)+lin+rem,12),'linear_upper_e12':ce(lin,12),'remainder_upper_e12':ce(rem,12),'row':row}
p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=256);ctx.prec=p.parse_args().bits
print(json.dumps({'levels':[level(n) for n in (30,31,32)]},sort_keys=True,indent=2))
