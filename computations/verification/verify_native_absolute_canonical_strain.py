#!/usr/bin/env python3
"""Finite canonical checks. Requires mpmath; direct exact tuple arithmetic where stated."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses -O/-OO')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as Q
from random import Random
import mpmath as mp
rng=Random(7081341);C=Counter()
def ck(b,key):
 if not b:raise AssertionError(key)
 C[key]+=1
def w(x):return 16*max(0,1-4*abs(x-Q(3,2)))**2
def direct_kernel(n,x):
 return sum(mp.mpf(v.numerator)/v.denominator*mp.exp(1j*m*x) for m in range(5*n//4,7*n//4+2) if (v:=w(Q(m,n))))
def W(r):
 if r==0:return mp.mpf(8)/3
 return mp.exp(3j*r/2)*(256/r**2-1024*mp.sin(r/4)/r**3)
# Independently sum polynomial weights on each of the two integer intervals,
# not the Poisson formula used in the proof. Moments sum_{j=0}^{k-1} j^s z^j.
def geom(z,ang,k,j):
 t=mp.exp(1j*(k*ang));D=1-z
 if j==0:return (1-t)/D
 if j==1:return (z-k*t+(k-1)*t*z)/D**2
 return (z+z*z-k*k*t+(2*k*k-2*k-1)*t*z-(k-1)**2*t*z*z)/D**3
def closed(n,ang):
 z=mp.exp(1j*ang);ans=0
 for lo,hi,c,b in [((5*n+3)//4,3*n//2,-5,Q(4,n)),(3*n//2+1,7*n//4,7,Q(-4,n))]:
  b=mp.mpf(b.numerator)/b.denominator;c=c+b*lo;k=hi-lo+1
  if k:ans+=16*mp.exp(1j*(lo*ang))*(c*c*geom(z,ang,k,0)+2*c*b*geom(z,ang,k,1)+b*b*geom(z,ang,k,2))
 return ans
mp.mp.dps=90
for n,ang in it.product((3,7,9,16,19,41,97,128),(mp.mpf('0.009'),mp.mpf('.21'),mp.mpf('1.11'),mp.mpf('-2.27'),mp.pi)):
 v=direct_kernel(n,ang);ck(abs(v-closed(n,ang))<mp.mpf('1e-68'),'independent_geometric_quadratic_clock_kernel')
 ck(abs(v-n*W(n*ang))<mp.mpf(200)/n,'poisson_alias_remainder')
 qd=mp.quad(lambda x:16*(1-4*abs(x-mp.mpf('1.5')))**2*mp.exp(1j*n*ang*x),[mp.mpf('1.25'),mp.mpf('1.5'),mp.mpf('1.75')]);ck(abs(qd-W(n*ang))<mp.mpf('1e-73'),'actual_squared_tent_fourier_transform')
# Direct finite summed pair kernels versus physical time evaluation after
# deterministic and centered smooth angular strains, all with degree-one lifts.
for n in (7,11,19,41):
 angles=[mp.mpf(rng.randrange(-400,401))/97 for _ in range(n)]
 def V(t):
  return sum(mp.mpf(v.numerator)/v.denominator*abs(sum(mp.exp(1j*m*x) for x in t)/n)**2 for m in range(5*n//4,7*n//4+2) if (v:=w(Q(m,n))))
 f=lambda x:mp.sin(x)+mp.cos(2*x)/5
 for eta in [mp.mpf('.018'),mp.mpf('.051')]:
  pairs=0;z=0;d1=0;d2=0
  for x,y in it.product(angles,repeat=2):
   t=x-y;h=eta*(f(x)-f(y));u=n*abs(mp.fmod(t+mp.pi,2*mp.pi)-mp.pi);ds=mp.mpf('1.4')*eta
   kp=direct_kernel(n,t+h);k0=direct_kernel(n,t);km=direct_kernel(n,t-h)
   centered=(kp+km)/2-k0;d1+=kp-k0;d2+=centered
   ck(abs(kp-k0)<=4e5*n*min(1,ds*u)/(1+u)**2+mp.mpf('1e-79'),'per_pair_linear_strain_envelope')
   ck(abs(centered)<=4e5*n*min(1,(ds*u)**2)/(1+u)**2+mp.mpf('1e-79'),'per_pair_centered_strain_envelope')
  plus=[x+eta*f(x) for x in angles];minus=[x-eta*f(x) for x in angles];raw=V(angles)
  ck(abs(d1/n**2-(V(plus)-raw))<mp.mpf('1e-75') and abs(d2/n**2-((V(plus)+V(minus))/2-raw))<mp.mpf('1e-75'),'true_canonical_clock_and_pair_equalities')
# Exact cluster sum all ordered pairs: nonzero time traces have q|m and
# reduce to a one-degree geometric kernel in M, no tail estimates at all.
# At large N direct geometrical finite sums (closed above) test the two
# distinct theoretical boundary constants and the alias tuning.
records=[]
for level in (6,12,22,38,64):
 mp.mp.dps=11*level+90
 n=41**level;q=1
 while 41*q<=mp.log(n):q*=41
 m=n//q;l=m//2;rr=m-l;coeff=mp.mpf(2*l*rr)/m**2
 ck(m*q==n and l+rr==m and q<=mp.log(n)<41*q,'exact_prime_tower_cluster_populations')
 r0=mp.mpf('0.25');a=q;delta=mp.mpf(a)/q*mp.sin(q*r0/n)
 lin=coeff*(closed(m,mp.mpf(q)*(r0+delta)/n)-closed(m,mp.mpf(q)*r0/n)).real
 ltarget=r0*mp.diff(lambda z:W(z).real,r0)/2
 ck(abs(lin-ltarget)<mp.mpf('2e-6'),'unbiased_full_grid_deterministic_boundary_limit')
 a=mp.sqrt(n*q);r0=4*mp.pi/3*mp.nint((mp.mpf(n)/a)/(4*mp.pi/3));delta=a/q*mp.sin(q*r0/n)
 phi=lambda rr:closed(m,mp.mpf(q)*rr/n).real
 cen=coeff*((phi(r0+delta)+phi(r0-delta))/2-phi(r0));target=128*(mp.cos(mp.mpf(3)/2)-1)
 ck(abs(cen-target)<mp.mpf('.12'),'centered_boundary_concrete_exact_time_sum')
 near=coeff*(n*W(r0)).real/q
 ck(abs(near-128)<mp.mpf('.14'),'positive_clock_summed_pair_tail_near_cluster')
 records.append([level,q,mp.nstr(lin,13),mp.nstr(cen,13)])
print(json.dumps({'status':'PASS','finite':dict(C),'actual_squared_tent_boundary_replays':records,'scope':'universal estimates and sharp nonnative comparisons, not a physical limit calculation'},sort_keys=True))
