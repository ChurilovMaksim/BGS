#!/usr/bin/env python3
"""Sharper complete finite raw upper via signed equal-centre deletion and occupied rays."""
from fractions import Fraction as Q
from cycle35_input import gauge,pi_lo,pi_hi,sqlo,ck,ce,flo
from raw_taylor import W
import json
A0=Q('2.667');rho=Q(41,5);lam=Q(103,2);BL=[285,460,740];BG=[740,1240,2050];TV=[1024,2816,6208]

def row(n):
 B=8*n+1;b0=B-8;d=3*lam/4
 for r in range(3):
  J=256*Q(3,2)**r
  ck(J/Q('.999')**2+TV[r]/(Q('.999')**3*d)<BL[r],'atom-smooth local envelope')
  ck(J*pi_hi**2/4+TV[r]*pi_hi**3/(8*d)<BG[r],'atom-smooth global envelope')
 ck(Q(82,5)*pi_lo>lam and Q(82,5)*pi_hi<52,'bare grid')
 def R(r,c):
  return (BL[r]*(2*rho*sum(1/(Q(j)-c)**2 for j in range(1,101))+b0/(1-c)**2)+BG[r]*(2*rho/(100-c)+2*B/(101-c)**2))/lam**2
 q=R(2,3/lam)/2;der=R(1,Q(0));a=R(1,3/lam)+der;b=(R(0,Q(1,4))+R(0,Q(0)))/3+der
 F=BG[0]*(4*rho+2*B)/lam**2
 c=A0*(2*rho+4*(2*rho+b0))/lam+4*(R(0,Q(0))+F)/lam+der
 ck(q<45 and max(a,b,c)<120 and Q(120,45)<3 and Q(120,45)<lam/4,'global upper row regime')
 return der,{'quadratic_e12':ce(q,10**12),'derivative_e12':ce(der,10**12),'small_linear_e12':ce(a,10**12),'moderate_linear_e12':ce(b,10**12),'large_linear_e12':ce(c,10**12)}

def level(n):
 N=41**n;T=5*N//41;s=Q(N,10**80);E,g,_,L=gauge(n);u=Q(82,5)*pi_hi*E/4;v2=(Q(41,5)*g)**2;Y=Q(41,5)*180*s*s*T/sqlo(L)
 W0=W(N,1,0);W1=W(N,1,1);VB=W0/N**2;S=W1/N
 for j in range(n):
  H=T//41**j;VB+=(Q(1,41**(2*j))-Q(1,41**(2*j+2)))*W(N,H,0);S+=(Q(1,41**j)-Q(1,41**(j+1)))*W(N,H,1)
 Sn=(W1-W(N,5,1))/N
 der,diag=row(n);lin=2*(der*u+S*Y+Sn*Q('1.151')*s);rem=8*(120*u+45*v2)
 return {'n':n,'complete_upper_ceil_e12':ce(VB+lin+rem,10**12),'linear_upper_e12':ce(lin,10**12),'remainder_upper_e12':ce(rem,10**12),'row':diag}
if __name__=='__main__': print(json.dumps({'levels':[level(n) for n in (30,31,32)]},sort_keys=True,indent=2))
