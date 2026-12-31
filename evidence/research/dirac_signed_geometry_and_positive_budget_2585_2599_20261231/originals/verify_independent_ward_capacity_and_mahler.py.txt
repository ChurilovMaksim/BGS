"""Independent exact Jensen--pair sums and numerical finite polynomial transfer."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import exp,sinh,pi,cos,log,sqrt,cosh,acosh
from cmath import exp as cexp
import json
from random import Random

def jensen():
 r=Random(6751);q=32;checks=0
 for seen in ([1,1,1,11,11,22,22,22],[2,2,7,10,10,17,22,29],*[list(r.randrange(q) for _ in range(13)) for i in range(30)]):
  for l in (1,2,4):
   dist=lambda x,y:min((x-y)%q,(y-x)%q);qvec=[[max(0,l+1-dist(x,y)) for y in seen] for x in range(q)];B=max(sum(v>0 for v in row) for row in qvec);n=len(seen);a=[];b=[];c=[];z=lambda h:F(1,2**h)
   for row in qvec:
    v=[1-z(B*h) for h in row if h>0]; vv=sum((x*x for x in v),F(0))/B-(sum(v,F(0))/B)**2; surplus=1-z(2*sum(row))-sum((1-z(2*B*h)) for h in row)/B; assert vv>=0 and surplus>=vv;a.append(vv);b.append(surplus);c.append(v)
   kernel=[1-z(B*max(0,l+1-dist(x,0))) for x in range(q)];norm=sum(a*a for a in kernel);corr=[sum(kernel[x]*kernel[(x+i)%q] for x in range(q)) for i in range(q)];pair=sum(corr[(x-y)%q] for x in seen for y in seen)
   assert sum(a)==F(n,B)*norm-F(1,B*B)*pair;assert sum(b)>=sum(a)>=0;checks+=q
 return dict(exact_local_jensen_surpluses=checks)

def fejer():
 fs=0
 for G,s in ((4,5),(5,4),(7,3),(8,5)):
  N=G*s;x=[j/G for j in range(G) for _ in range(s)];hp=G;ps=lambda m:sum(cexp(2j*pi*m*t) for t in x)
  for d in (0,.013,.292,.999):
   Fh=lambda y: abs(sum(cexp(2j*pi*k*y) for k in range(G)))**2/G
   assert abs(sum(Fh(y-d) for y in x)-N)<5e-12;fs+=1
  # Mesoscopic comb Fourier weights at m/G; Palm period; all sectors inclusive.
  for m in range(-4*G,4*G+1):
   assert abs(abs(ps(m))**2/N**2-int(m%G==0))<1e-12;fs+=1
 return dict(complete_clock_fejer_or_diffraction_modes=fs)

def origin():
 bundles=0;err=0
 for N in (2,3):
  for s in (.0004,.018,.13,.8):
   h=exp(2*pi*pi*s*(N-1)/N**2);c=(h if N==2 else (3*h-1)/2);pos=c+sqrt(c*c-1);neg=1/pos;zz=2*pi/N; expected=log(pos)
   D=(lambda x:(1-2*h*x+x*x) if N==2 else (1-x)*(1+(1-3*h)*x+x*x));assert abs(D(neg))<1e-10;assert abs(D(pos))<1e-6*max(1,pos**N);assert abs(exp(-zz*log(pos)/zz)-neg)<1e-13
   L=24000; av=sum(log(abs(D(cexp(2j*pi*(j+.5)/L)))) for j in range(L))/L; # if N=3 the fixed unit root contributes exactly log(2)/L
   assert abs(av-expected-(log(2)/L if N==3 else 0))<3e-10;err=max(err,abs(av-expected));bundles+=1
   # Each root enters a unit horizontal window with probability exactly 1/N.
   count=sum((((F(2,7)-F(i,3003*N)*N)%N)<1) for i in range(3003*N));assert count==3003
 return dict(actual_finite_selfinversive_polynomial_annulus_fixtures=bundles,largest_discrete_jensen_error=err)
if __name__=='__main__':print(json.dumps(dict(jensen(),**fejer(),**origin()),sort_keys=True))
