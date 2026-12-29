#!/usr/bin/env python3
"""Exact directed refinements of the existing finite one-sided raw upper; no new gauge."""
from fractions import Fraction as Q
from cycle35_input import gauge,pi_lo,pi_hi,sqlo,ck,ce
from raw_taylor import W
import json
rho=Q(41,5);lam=Q('51.5');A0=Q('2.667');newL=[285,460,740];newG=[740,1240,2050];oldL=[514,770,1155];oldG=[1265,1897,2845];V=[1024,2816,6208]
PARAM={30:(41,95,Q(119,100)),31:(43,98,Q(59,50)),32:(44,102,Q(29,25))}

def guards(n):
 N=41**n;B=8*n+1;aa,bb,q=PARAM[n];d=3*lam/4;H=Q(5,2)
 ck(N>10**7 and W(N,1,0)/N<A0 and Q(10000,N)<Q(1,1000),'height and local chord')
 ck(Q(82,5)*pi_lo>lam and Q(82,5)*pi_hi<52,'scaled grid')
 for r in range(3):
  J=256*Q(3,2)**r;T=2*J
  ck(J/Q('.999')**2+V[r]/(Q('.999')**3*d)<newL[r] and J*pi_hi**2/4+V[r]*pi_hi**3/(8*d)<newG[r],'new inverse-square atom/smooth')
  ck(T/Q('.999')**2<oldL[r] and T*pi_hi**2/4<oldG[r],'old inverse-square envelope extended middle')
 def R(r,c,BL=newL,BG=newG,rho0=rho,b0=B-8,b1=B):
  return (BL[r]*(2*rho0*sum(1/(Q(j)-c)**2 for j in range(1,101))+b0/(1-c)**2)+BG[r]*(2*rho0/(100-c)+2*b1/(101-c)**2))/lam**2
 der=R(1,Q(0));der_signed=R(1,Q(0),rho0=rho-8,b0=B-8,b1=B-8)
 quad=R(2,3/lam)/2;small=R(1,H/lam)+der;medium=(R(0,Q(1,4))+R(0,Q(0)))/H+der
 extended=4*(R(0,Q(1,2),oldL,oldG)+R(0,Q(0)))/lam+der
 F=newG[0]*(4*rho+2*B)/lam**2
 large=A0*(2*rho+2*(2*rho+B-8))/lam+2*(F+R(0,Q(0)))/lam+der
 ck(quad<aa and max(small,medium,extended,large)<bb and Q(bb,aa)<3 and Q(bb,aa)<lam/4 and 1<q<=2,'mixed row regime')
 alpha=2*bb*q;beta=aa*q*q/(q-1)
 ck(beta>=4*aa and beta*4*(2*bb*(q-1)*Q(bb,2*aa))==alpha*alpha,'mixed majorant exact zero discriminant')
 return der_signed,alpha,beta,{'quadratic_e12':ce(quad,10**12),'small_linear_e12':ce(small,10**12),'medium_linear_e12':ce(medium,10**12),'extended_linear_e12':ce(extended,10**12),'large_linear_e12':ce(large,10**12),'signed_dynamic_row_e12':ce(der_signed,10**12),'row_constants':[aa,bb],'mixed_q':str(q),'mixed_coefficients':[str(alpha),str(beta)]}

def level(n):
 N=41**n;T=5*N//41;s=Q(N,10**80);E,g,_,L=gauge(n);u=Q(82,5)*pi_hi*E/4;v2=(Q(41,5)*g)**2;Y=Q(41,5)*180*s*s*T/sqlo(L)
 U=W(N,1,0)/N**2;S=W(N,1,1)/N
 for j in range(n):
  H=T//41**j;U+=(Q(1,41**(2*j))-Q(1,41**(2*j+2)))*W(N,H,0);S+=(Q(1,41**j)-Q(1,41**(j+1)))*W(N,H,1)
 Sn=(W(N,1,1)-W(N,5,1))/N;d,a,b,row=guards(n);lin=2*(d*u+S*Y+Sn*Q('1.151')*s);rem=2*(a*u+b*v2)
 return {'n':n,'upper_e12':ce(U+lin+rem,10**12),'linear_e12':ce(lin,10**12),'remainder_e12':ce(rem,10**12),'row':row}
if __name__=='__main__':print(json.dumps({'levels':[level(n) for n in (30,31,32)]},sort_keys=True,indent=2))
