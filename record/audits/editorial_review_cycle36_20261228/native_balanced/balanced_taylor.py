#!/usr/bin/env python3
"""Independent exact rational complete actual contact inverse comparison at n30,31."""
from fractions import Fraction as Q
import json
from cycle35_input import gauge,pi_lo,pi_hi,ck,ce,flo,squp
# Strict source global J guard 124.417 recalculated independently via directed
# finite quadrature and explicit tail. For simplicity use 130, weaker safe;
# actual improved transfer is vastly sharper than the old first-return cap.
def J_bound(step=Q(1,100)):
 # Source W(y): height and exact compensated finite Fourier kernel envelope.
 # For G^2 use exact numerator bound with exponential upper/lower.
 # Rational sine Taylor on [0,50*kappa/2] ⊂ [0,pi].
 # For y>=50, source tail integration by parts.
 T=Q(5,41);scale=10**14
 def exp_bounds(x,n=60):
  a=sum((x**j/Q(__import__('math').factorial(j)) for j in range(n+1)),Q(0));t=x**(n+1)/__import__('math').factorial(n+1)
  return a,a+t/(1-x/(n+2))
 eL,eH=exp_bounds(T);rhoL=1/eH;rhoH=1/eL
 ck(Q('.885')<rhoL<rhoH<Q('.886'),'rho')
 count=int(50/step); ck(count*step==50,'partition')
 acc=0
 from math import factorial
 def sin_u(x):
  ck(0<=x<=pi_hi,'sin argument')
  pol=sum(((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(10)),Q(0))
  return min(Q(1),abs(pol)+x**21/factorial(21)+step*T/2)
 for i in range(count):
  l=i*step;r=l+step;v=1+l*l
  W=min(Q(16),1153/v+4801/(v*(squp(v)-Q(1,10**60))))
  G=min(Q(97,50)**2,(1+r*r)/64,Q(41,40)**2*((1-rhoL)**2+4*rhoH*sin_u(l*T/2)**2))
  acc+=ce(step*W*G,scale)
 # Tail lower cosine integral from 50: integration by parts and source signs.
 # sin(50*T)<0 and cos>0 verified by 3pi/2<50*T<2pi.
 ck(3*pi_hi/2<50*T<2*pi_lo,'tail boundary signs')
 R=Q(50);fprime=2*1153/R**3+3*4801/R**4
 tail=Q(41,40)**2*((1+rhoH*rhoH)*(1153/R+4801/(2*R*R))+2*rhoH*fprime/T**2)+Q(4,100)
 J=(Q(acc,scale)+tail)/pi_lo
 ck(J<Q('124.417'),'whole circle J')
 return J

def row_guards():
 # q=scaled bare principal distance; for h<=1 the remainder bound
 # [0.99+.4(q-h)_+²]^{-3/2} integrated by Taylor; nearest term ≤.99^-1.5.
 # Other centers on two rays ≥(j-.75)*lambda, lambda>51.
 # Sum (j-.75)^-3 ≤ 64+∫_1^∞(x-.75)^-3 dx =72.
 second=1/(Q('.99')*(squp(Q('.99'))-Q(1,10**60)))+2*72/(Q('.4')*(squp(Q('.4'))-Q(1,10**60))*51**3)
 ck(second<Q('1.1'),'small displacement second derivative')
 # Source full difference row: h<=lambda/4 nearest h/.99 and tail
 # 5h/lambda² * sum(j-.75)^-2≤100h/lambda², via integral test 16+4=20.
 ck(1/Q('.99')+Q(100,51**2)<Q('1.05'),'small row')
 # h>=lambda/4 at most 2h/lambda+3 centers cost 2.01 each, far tail 10h/lambda².
 # Replace 3/h≤12/lambda, so total per h≤28.14/lambda +10/lambda².
 ck(Q('2.01')*14/51+Q(10,51**2)<Q('1.05'),'large row')
 # Initial derivative row is the small-h limit: ≤1.05 h.
 return {'second_derivative_small_upper_e12':ce(second,10**12)}

def level(n,J):
 N=41**n;T=5*N//41;s=Q(N,10**80);E,g,delta,L=gauge(n);kap=s*s*T;dmax=8*n+1
 lam=Q(82,5)*pi_hi
 u=lam*E/4;v2=(Q(41,5)*g)**2;Y=Q(41,5)*180*kap/(squp(L)-Q(1,10**60))
 # Fourier linear term: primitive A0 traces vanish at all 5|m, else
 # normalized Weyl traces have modulus 1/N (Parseval, invertible cat).
 # Bare b_m = 1/N + sum_{j=0}^{n-1} (41^-j-41^-(j+1))1_{T/41^j|m}.
 # Exact weighted sum ≤1+8n, or ≤1 after restriction to 5∤m.
 linear=2*((1+8*n)*(u+Y)+Q(1151,1000)*s)
 # Row remainder per assigned pair all h: ≤2.1 N min(h,h²)
 # with h=2 max |x_a|. phi=min(h,h²) is 2-Lipschitz, phi(h)≤h².
 # |x_a|≤|u_a|+|v_a|: phi(h)≤4|u_a|+4v_a².
 remainder=Q(84,5)*dmax*(u+v2)
 D=linear+remainder
 # Source exact bare-resolvent bound <97/50 and J integral.
 ck(D*Q(97,50)<1,'strict inverse bridge')
 H=J*D/(1-Q(97,50)*D)+Q(1,10**13)
 return {'n':n,'linear_upper_e18':ce(linear,10**18),'remainder_upper_e18':ce(remainder,10**18),'D_upper_e18':ce(D,10**18),'H_upper_e12':ce(H,10**12)},H

if __name__=='__main__':
 J=J_bound()
 rows=[]
 for n in (30,31):
  row,H=level(n,J);rows.append(row)
  ck(H<Q({30:'0.000002',31:'0.002'}[n]),'strengthened total first return')
  V=Q({30:'21.74011',31:'21.73752'}[n])
  row['full_multireturn_lower_e12']=flo(V-H,10**12)
  row['true_nonzero_contact_multireturn_lower_e12']=flo(V-H-Q('2.08'),10**12)
 print(json.dumps({'row_guards':row_guards(),'J_upper_e12':ce(J,10**12),'levels':rows},sort_keys=True,indent=2))
