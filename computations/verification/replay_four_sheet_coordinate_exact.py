#!/usr/bin/env python3
"""Physical HJ jets by independent rational Laurent arithmetic, exact deck/alias relations, Haar expectations and two-copy mass identity."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from collections import defaultdict
import json
def ck(ok,msg):
 if not ok: raise ArithmeticError(msg)
z=(Q(0),Q(0))
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def times(q,a):return q*a[0],q*a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def addpoly(*seq):
 out=defaultdict(lambda:z)
 for A in seq:
  for h,v in A.items():out[h]=plus(out[h],v)
 return {k:v for k,v in out.items() if v!=z}
def conv(A,B):
 out=defaultdict(lambda:z)
 for (p,l),a in A.items():
  for (k,v),b in B.items():out[p+k,l+v]=plus(out[p+k,l+v],mul(a,b))
 return {k:v for k,v in out.items() if v!=z}
def base():
 one={(0,0):(Q(1),0)};cs=lambda k:{(k,0):(Q(1,2),0),(-k,0):(Q(1,2),0)}
 coeff=lambda a,A:{h:times(a,v) for h,v in A.items()}
 r=conv(addpoly(one,coeff(-1,cs(7))),addpoly(one,cs(1)))
 d=conv(r,{(0,0):(Q(1,10),0),(1,0):(0,Q(-1,200)),(-1,0):(0,Q(1,200))})
 B={h:times(-1 if h[0]%2 else 1,s) for h,s in r.items()}
 h=conv(B,{(0,1):(Q(-3,1000),Q(-4,1000)),(0,-1):(Q(-3,1000),Q(4,1000))})
 return addpoly(cs(7),coeff(Q(-1,10),one),d,h)
def hj():
 g=base();a={h:times(h[1],v) for h,v in g.items()};b={h:times(h[0]-Q(3,4)*h[1],v) for h,v in g.items()}
 R={h:times(Q(-1,2),v) for h,v in conv(a,b).items()};c=g[8,1];ck(c==(Q(3,4000),Q(4,4000)) and R[16,2]==times(Q(-29,8),mul(c,c)),'native top order-two HJ coefficient from all ordered pairs')
 raw=sum((p-Q(3,4)*l)**2*l*l*(x*x+y*y) for (p,l),(x,y) in g.items());ck(raw==Q(2481,1280000),'positive integrated intensity deficit divided by pi squared')
 return dict(seed_count=len(g),order_1_plus8_l1_c=[str(v) for v in c],order_2_p16_l2=[str(v) for v in R[16,2]],squared_deficit_over_pi_squared=str(raw))
def roots(h):return (1,1j,-1,-1j)[h%4]
def intdeck():
 seen=0;aliased=0
 for n in product(range(-7,8),repeat=4):
  s=sum(n);v=sum(b*roots(r) for r,b in enumerate(n));w=sum((-1)**r*b for r,b in enumerate(n));ck(bool(s or v or w)==any(n),'no unobserved four-mode residue');seen+=1
  if s==0 and v==0:
   a=n[0];ck(n==(a,-a,a,-a) and w==4*a,'only harmonic-two obstruction after first randomization');aliased+=1
 grid=0
 for N in range(3,70,2):
  for j,k in product(range(N),repeat=2):
   p=sum(2*(-1)**r*(-3*j*j+2*j*(k+N*r)-3*(k+N*r)**2) for r in range(4))
   ck(p%(8*N)==4*N,'doubled alternating actual bare phase = -1');grid+=1
 return dict(integer_records=seen,parity_only=aliased,exact_bare_odd_grid_cells=grid)
def comps(k):return [(a,b,c,k-a-b-c) for a in range(k+1) for b in range(k+1-a) for c in range(k+1-a-b)]
def phasormom():
 out=[]
 for k in range(1,11):
  A={x:factorial(k)//prod(factorial(i) for i in x) for x in comps(k)}
  full=sum(v*v for v in A.values());partial=0
  for x,v in A.items():
   for a in range(-k,k+1):
    y=tuple(x[r]-2*a*(-1)**r for r in range(4));partial+=(1 if a%2==0 else -1)*v*A.get(y,0)
  out.append([k,str(Q(full,4**k)),str(Q(partial,4**k))])
 ck(out[1]==[2,'7/4','7/4'] and out[3]==[4,'679/64','661/64'],'exact moments including first visible second-stage difference')
 return out
def prod(seq):
 a=1
 for x in seq:a*=x
 return a
def fourier():
 # Exact Gaussian-integer quadrature: cube roots would alias fourth moments,
 # while 4th roots already suffice for this two-copy pairing.
 ntests=0;cases=0
 for amp in [(1,1,1,1),(1,2,3,4),(1,3,1,2)]:
  for h in product(range(4),repeat=3):
   eta=[1]+[roots(i) for i in h];W=sum(a*a for a in amp);d=W*W-sum(a**4 for a in amp);K=sum(a*a*v for a,v in zip(amp,eta));target=d+int(K.real*K.real+K.imag*K.imag);s=0
   for v in product([1,1j,-1,-1j],repeat=3):
    ph=[1]+list(v);f=sum(a*b for a,b in zip(amp,ph));g=sum(a*b*c for a,b,c in zip(amp,ph,eta));s+=int(round((f.real*f.real+f.imag*f.imag)*(g.real*g.real+g.imag*g.imag)));ntests+=1
   ck(s==64*target,'finite exact two-offset shared-phase pair mass');cases+=1
 return dict(shared_phase_configurations=ntests,amplitude_offset_cases=cases)
def main():return dict(scope='exact physical action coefficients, deck aliases, phasor moments and shared-phase identity; not numerical diagonalization or a spectral law',HJ=hj(),deck=intdeck(),moments_full_and_intermediate=phasormom(),joint=fourier())
if __name__=='__main__':print(json.dumps(main(),indent=2))
