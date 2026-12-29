from fractions import Fraction as Q
from math import comb
from flint import arb,ctx
from arb_input import A,gauge,ck,ce
import argparse,json
PARAM={30:(41,95,Q(119,100)),31:(43,98,Q(59,50)),32:(44,102,Q(29,25))}

def newton(fn,l,u,d):
 if l>u:return Q(0)
 v=[fn(l+k) for k in range(d+1)];s=Q(0);i=1
 while v:s+=v[0]*comb(u-l+1,i);i+=1;v=[b-a for a,b in zip(v,v[1:])]
 return s

def W(N,H,r):
 t=Q(H,N);return sum((newton(lambda k:256*(k*t-c)**2*(k*t)**r,l,u,r+2) for l,u,c in [(5*N//(4*H)+1,3*N//(2*H),Q(5,4)),(3*N//(2*H)+1,7*N//(4*H),Q(7,4))]),Q(0))

def guards(n):
 N=41**n;B=8*n+1;aa,bb,q=PARAM[n];pi=arb.pi();L=A('51.5');lam=A(Q(82,5))*pi;rho=A(Q(41,5));d=A('38.625');A0=A('2.667');H=A('2.5');newL=[285,460,740];newG=[740,1240,2050];oldL=[514,770,1155];oldG=[1265,1897,2845]
 ck(A(W(N,1,0)/N)<A0 and A(Q(10000,N))<A('.001') and L<lam and lam<52,'independent height/chord')
 for r,V in enumerate((1024,2816,6208)):
  J=256*A(Q(3,2))**r
  ck(J/A('.999')**2+V/(A('.999')**3*d)<newL[r] and J*pi**2/4+V*pi**3/(8*d)<newG[r],'independent new envelope')
  ck(2*J/A('.999')**2<oldL[r] and 2*J*pi**2/4<oldG[r],'extended middle original envelope')
 def R(r,c,BL=newL,BG=newG,rho0=rho,b0=B-8,b1=B):return (BL[r]*(2*rho0*sum(1/(A(j)-c)**2 for j in range(1,101))+b0/(1-c)**2)+BG[r]*(2*rho0/(100-c)+2*b1/(101-c)**2))/L**2
 der=R(1,A(0));sd=R(1,A(0),rho0=rho-8,b0=B-8,b1=B-8);quad=R(2,3/L)/2;small=R(1,H/L)+der;med=(R(0,A('.25'))+R(0,A(0)))/H+der;ext=4*(R(0,A('.5'),oldL,oldG)+R(0,A(0)))/L+der;F=newG[0]*(4*rho+2*B)/L**2;large=A0*(2*rho+2*(2*rho+B-8))/L+2*(F+R(0,A(0)))/L+der
 ck(quad<aa and small<bb and med<bb and ext<bb and large<bb and A(Q(bb,aa))<3,'independent row')
 a=2*bb*q;b=aa*q*q/(q-1);ck(b>=4*aa and 4*b*(2*bb*(q-1)*Q(bb,2*aa))==a*a,'independent exact discriminant')
 return sd,A(a),A(b),{'quadratic_e12':ce(quad,12),'small_linear_e12':ce(small,12),'medium_linear_e12':ce(med,12),'extended_linear_e12':ce(ext,12),'large_linear_e12':ce(large,12),'signed_dynamic_row_e12':ce(sd,12),'row_constants':[aa,bb],'mixed_q':str(q),'mixed_coefficients':[str(a),str(b)]}

def level(n):
 N=41**n;T=5*N//41;s=A(Q(N,10**80));E,g,_=gauge(n);L=10**{30:19,31:22,32:24}[n];u=A(Q(82,5))*arb.pi()*E/4;v=(A(Q(41,5))*g)**2;Y=A(Q(41,5))*180*s*s*T/A(L).sqrt();VB=W(N,1,0)/N**2;S=W(N,1,1)/N
 for j in range(n):
  H=T//41**j;VB+=(Q(1,41**(2*j))-Q(1,41**(2*j+2)))*W(N,H,0);S+=(Q(1,41**j)-Q(1,41**(j+1)))*W(N,H,1)
 Sn=(W(N,1,1)-W(N,5,1))/N;d,a,b,row=guards(n);lin=2*(d*u+A(S)*Y+A(Sn)*A('1.151')*s);rem=2*(a*u+b*v)
 return {'n':n,'upper_e12':ce(A(VB)+lin+rem,12),'linear_e12':ce(lin,12),'remainder_e12':ce(rem,12),'row':row}
p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=256);ctx.prec=p.parse_args().bits
print(json.dumps({'levels':[level(n) for n in (30,31,32)]},sort_keys=True,indent=2))
