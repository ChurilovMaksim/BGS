#!/usr/bin/env python3
"""Independent all-positive-vertical HJ recursion by direct word compositions, exact rank-two reduction and rational complex-pair isolation."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from math import factorial,isqrt
import json
def ck(x,s):
 if not x:raise ArithmeticError(s)
def validcomps(n):
 if n==0:yield ()
 for j in range(1,n+1):
  for tail in validcomps(n-j):yield (j,)+tail
def conv(A,B):
 C=defaultdict(Q)
 for k,x in A.items():
  for j,y in B.items():C[k+j]+=x*y
 return dict(C)
def plus(A,B):
 C=defaultdict(Q,A)
 for k,v in B.items():C[k]+=v
 return dict(C)
def scale(a,A):return {k:a*v for k,v in A.items()}
def physical():
 # strip common factor (-3-4i)/1000 from every positive-vertical seed.
 C={0:Q(1),-1:Q(-1,2),1:Q(-1,2),-7:Q(1,2),7:Q(1,2),-6:Q(-1,4),6:Q(-1,4),-8:Q(-1,4),8:Q(-1,4)};r=[{}];v=[{}]
 for n in range(1,5):
  G={}
  for comp in validcomps(n-1):
   U={0:Q(1)}
   for j in comp:U=conv(U,v[j])
   G=plus(G,scale(Q(1,factorial(len(comp))),U))
  r.append(scale(Q(1,n),conv(C,G)));v.append({p:(Q(3*n,4)-p)*x for p,x in r[n].items()})
 # (-3-4i)^4 = -527-336i. The fourth top C coefficient is the physical c=(3+4i)/4000.
 c4=(Q(-527,10**12),Q(-336,10**12))
 D={p:tuple(4*k*x for k in c4) for p,x in v[4].items()}
 A,B=D[4],D[2];s=2*sum(abs(x)+abs(y) for x,y in D.values());e8=2*2**8*(A[0]**2+A[1]**2+B[0]**2-B[1]**2)
 ck(e8==Q(6890365153,737280000000000000000000000),'variance eighth-order coefficient');ck(s==Q(459321753871,768000000000000) and s*Q(44,7)**4<1,'exact full Fourier L1 bound');
 # fourth primitive zero-deck witness on the unaveraged S, not on w
 ck(r[4][32]==-Q(24389,96)*C[8]**4,'nonseparable highest zero-deck mixed witness')
 return A,B,e8,s
def atan(q,K):
 a=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(K));h=Q(1,(2*K+1)*q**(2*K+1));return(a-h,a+h)
def root(a):
 D=10**100;r=isqrt(a.numerator*D**2//a.denominator);return Q(r,D),Q(r+1,D)
def mul(I,J):
 a=[v*w for v in I for w in J];return min(a),max(a)
def digits(I,d=29):
 s=10**d;f=lambda n:('-' if n<0 else '')+str(abs(n)//s)+'.'+str(abs(n)%s).zfill(d)
 return [f(I[0].numerator*s//I[0].denominator),f(-((-I[1].numerator*s)//I[1].denominator))]
def main():
 A,B,e8,s=physical();u,v=atan(5,76);x,y=atan(239,24);pi=(16*u-4*y,16*v-4*x);gamma=tuple((2*w)**4 for w in pi);Re=mul((B[0],B[0]),gamma);disc=B[1]**2-A[0]**2-A[1]**2;ck(disc>0,'non-real conjugate resonances of actual fourth top operator');Im=mul(root(disc),gamma);mod=mul(root(B[0]**2+disc),gamma);co=mul((e8,e8),[v**8 for v in pi]);ck(Re[0]>Q(-263,10**9) and Re[1]<Q(-261,10**9) and Im[0]>Q(155,10**9) and Im[1]<Q(157,10**9) and Q(3,10**7)<mod[0]<mod[1]<Q(31,10**8),'Riesz geometry');
 # For every phase angle, five consecutive clocks sample both signs strongly.
 # cos(theta)=Re mu/|mu| around -.859: certify 2.60<theta<2.61 via Taylor for cosine.
 def cosI(t,n=62):
  p=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(n));h=t**(2*n)/factorial(2*n);return p-h,p+h
 cs=mul(Re,(1/mod[1],1/mod[0]));# account for changing coordinates in disks twice the stated radius
 ck(cosI(Q(261,100))[1]<cs[0]-Q(1,10**8) and cs[1]+Q(1,10**8)<cosI(Q(26,10))[0],'true angles in the open interval even with perturbation');
 lo,hi=Q(26,10),Q(261,100);slo,shi=pi
 # ascending offsets 0,3theta-2pi,theta,4theta-2pi,2theta,2pi.
 G=[3*hi-2*slo,2*shi-2*lo,3*hi-2*slo,2*shi-2*lo,2*shi-2*lo]
 ck(max(G)<Q(31,20) and cosI(Q(31,40))[0]>Q(7,10),'all five-clock shifts contain both cosine signs of magnitude >.7');
 kd=6*3000**5*Q(1,10**80)
 ck(kd<Q(15,10**63) and kd*34*10**59<Q(51,1000) and 2*kd+kd**2<Q(3,10**62),'improved wide-tube remainder, Riesz product and eighth normalized error')
 fl=Q(32747385534148057004551,78993058924161992954307);fr=Q(41101795207422555659666,99145518878847354461411)
 ck(fr.numerator*fl.denominator-fl.numerator*fr.denominator==1 and fl.denominator+fr.denominator>10**23,'Farey adjacency rules out all rational rotations of denominator at most 10^23')
 # on [0,pi] cosine decreases; use worst outward bound on each rational 2pi endpoint.
 clo=cosI(2*pi[1]*fl)[0];chi=cosI(2*pi[0]*fr)[1]
 eps=2*Q(1,10**53)/Q(299,10**9)
 ck(cs[1]+eps<clo and chi<cs[0]-eps,'whole literal limiting resonance angle remains strictly between the two Farey neighbors')
 return dict(scope='standalone independent top-order formal-word recurrence, slow resolvent and sign-on-five constants are analytic proof inputs; no finite dimension at which the literal resonance becomes visible is claimed',A_and_B_over_2pi_to_4=[list(map(str,A)),list(map(str,B))],fourier_L1_over_2pi_to_4=str(s),normalized_variance_coefficient_over_pi8=str(e8),normalized_variance_coefficient_outward=digits(co,38),normalized_limiting_mu_plus=dict(real=digits(Re),imaginary=digits(Im),absolute_value=digits(mod)),maximum_gap_among_five_resonance_angles='<1.55 radians',Farey_neighbors=[str(fl),str(fr)],denominator_sum=str(fl.denominator+fr.denominator),Cauchy_error_rescaled_less_than='1.5e-62',Riesz_radius='1e-53',fourth_native_mixed_witness='[t^4]R_{32,4}=-(2pi)^2 24389/96 c_{8,1}^4')
if __name__=='__main__':print(json.dumps(main(),indent=2))
