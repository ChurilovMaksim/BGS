#!/usr/bin/env python3
"""Recovered cycle35 hybrid label moments sharpen full TRACE1017 n32."""
from fractions import Fraction as Q
from math import factorial
from cycle35_input import gauge,pi_lo,pi_hi,ck,flo,ce
import json
n=32;N=41**n;T=5*N//41;E,g,delta,L=gauge(n);u=E/4;v2=(g/(2*pi_lo))**2;dmax=8*n+1
groups=[(dmax,1)]+[(8*(j+1),T//41**j-max(1,T//41**(j+1))) for j in range(n-1,-1,-1)]
ck(sum(s for d,s in groups)==T and sum(d*s for d,s in groups)==N,'multiplicity group census')
def fractional_same(threshold):
 # Split hybrid Markov condition. Each ordered same-center pair consumes
 # at least a1 in first absolute displacement sum or a2²/2 in variance sum.
 def cap(budget,cost):
  mass=Q(0)
  for d,s in groups:
   # Per endpoint 2(d-1) incidences; cost E_pair/(2(d-1)).
   used=min(budget,Q(s*d,N)*cost/2)
   mass+=used*2*(d-1)/cost;budget-=used
  return mass
 results=[]
 for k in range(1,100):
  a1=threshold*Q(k,100);a2=threshold-a1
  results.append((cap(u,a1)+cap(v2,a2*a2/2),k))
 return min(results)
# actual pi/3..pi lobe: lower threshold a, upper b for cross center.
a=Q(5,246);b=Q(5,82)
same,k=fractional_same(a);cross=8*dmax*(2*u+2*v2/(1-b))/(1-b)
lobe=same+cross;ck(lobe<Q('.174282'),'improved lobe')
# Same-center far |u_rad|>pi uses threshold b, and worst u_rad^-2≤pi^-2.
sf,ks=fractional_same(b);same_far=sf/pi_lo**2
# Collapsed cross-center far D≥1 implies q>D/4≥1/4.
# Original budget 16*dmax * mean(q 1_{q>1/4}) / pi².
collapsed=16*dmax*(2*u+4*v2)/pi_lo**2
regular=Q(8)*Q('8.401')*Q(5,3)/(Q(82,5)*pi_lo)**2
ck(same_far<Q('.083') and collapsed<Q('.041') and regular<Q('.043'),'far split')
# Use conservative safe outward rational caps for direct g(y).
farA=Q(ce(same_far+collapsed,7),10**7);farB=Q('0.043')
B=Q('7.6105');core=Q('.999')*B;cut=Q('.7');cot=Q('0.000001')
# Source tail beyond 1e6 still applies (old all-radius envelope unchanged).
def f(y):return Q('.0001')+Q('1.001')*y*(farA/(1-(y/Q('3.14'))**2)+farB/(1-(y/25)**2))
def gg(y):return core/y-f(y)-cut-cot
def trig(x):
 co=sum(((-1)**j*x**(2*j)/factorial(2*j) for j in range(17)),Q(0))
 si=sum(((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(16)),Q(0))
 err=x**33/factorial(33)
 return co,si,err
# Same source I=[1.05,2.8], exact endpoint cosine maximization and Lipschitz.
step=Q(1,1000);S=10**14;total=0
s=Q(7,2);rhoerr=Q('1.0001');M=Q(133,50)
on=0;den_on=0
def P(y):return 2*s/(s*s+y*y)
for j in range(1750):
 l=Q(21,20)+j*step;r=l+step;G=gg(r);ck(G>0,'negative boundary g')
 if l<Q('2.1'):ck(G>2,'early endpoint phase')
 cs,sn,err=trig(3*l/2);den=G*G+Q(1,4);hr=(G*G-Q(1,4))/den;hn=G/den
 top=max(cs,hr*cs+hn*sn)+2*err+Q(3,2)*step
 total+=flo(step*max(Q(0),1-top),S)
 on+=ce(step*P(l)*(1-cs+err+Q(3,2)*step),S)
 den_on+=flo(step*P(r)**2*(1+l*l/80)/M,S)
inside=Q('2.60')*(Q(total,S)-lobe/cut)/pi_hi
# Radial source: H(rho) lower from true improved tiny count; ideal phase
# expectation <.0053; tail per law <.00223; explicit relative error .0001.
C=Q(1,2)+B*s*(1-s/N)/(s*s+Q('.01'));H0=1-1/C
mis=H0-Q('.0053')-2*Q('.00223')-Q('.0002')
J0=rhoerr**2*(1/s+s/80)/M;abs_gain=mis**2/(2*J0)
on_upper=rhoerr*Q(on,S)/pi_lo
outside_bound=rhoerr**2*((1/s+s/80)/M-Q(den_on,S)/pi_hi);gap=mis-on_upper;ck(gap>0 and outside_bound>0,'disjoint radial')
outside=gap**2/(2*outside_bound);Hu=16-inside-outside;Habs=16-abs_gain
ck(Hu<Q('13.728') and Habs<Q('14.57'),'improved n32 first return')
V=Q('21.45230')
print(json.dumps({'n':32,'same_lobe_split_percent':k,'same_far_split_percent':ks,'lobe_upper_e12':ce(lobe,10**12),'same_far_upper_e12':ce(same_far,10**12),'collapsed_far_upper_e12':ce(collapsed,10**12),'regular_far_upper_e12':ce(regular,10**12),'inside_gain_lower_e12':flo(inside,10**12),'outside_gain_lower_e12':flo(outside,10**12),'radial_absolute_gain_lower_e12':flo(abs_gain,10**12),'H_signed_upper_e12':ce(Hu,10**12),'H_absolute_upper_e12':ce(Habs,10**12),'full_multireturn_lower_e12':flo(V-Hu,10**12),'true_nonzero_contact_multireturn_lower_e12':flo(V-Hu-Q('2.08'),10**12)},indent=2,sort_keys=True))
