import sys
from fractions import Fraction as F
from itertools import product
from math import gcd
def demand(q):
 if not q:raise ArithmeticError('counterexample to '+sys.argv[1])
m=sys.argv[1]
if m=='wrong_block_component':
 # h divisible by L -> all determinant exponents zero, quotient only L.
 L=h=7;ell=L//gcd(L,h*h);demand(L*ell**2==L**3)
elif m=='flat_removed':
 # identity conjugate of intra-block Euv gives no cross-block elementary entry.
 u,v,x,y=0,1,0,3
 demand(int(u==x)*int(v==y)!=0)
elif m=='dark_poles_omitted':
 # Closed U=I, d=1; all N−1 compression eigenvalues are unit-circle dark.
 # Integral d/(2π) on full circle minus N without dark has magnitude N−1>d.
 N=7;d=1;demand(abs(d-N)<=d)
elif m=='low_weight_direction_fixed':
 # Block Gram diagonal (100,0) has trace high, min eigenvalue zero, so low weight
 # certificate applies in a chosen eigen-direction but not every direction.
 demand(100<=1 and 0<=1)
elif m=='same_probe_cycle':
 # U=I, q=3, same isotropic unit vector repeated => Z=N² not 1.
 N=3;q=3;demand(N**(q-1)==1)
elif m=='ignore_rectangular_null':
 # B0=diag(1/2,0): I−B0 norm1, unrestricted ambient Neumann diverges.
 demand(max(F(1,2),F(1))<1)
elif m=='one_anchor_all_modes':
 # Bracket among collinear k,l has det0, cannot create second mode.
 a=(1,0);b=(2,0);demand(a[0]*b[1]-a[1]*b[0]!=0)
elif m=='unbalanced_fixed_total':
 # single block charges +1,+1 and other −1,−1 => sum 2x−2y nonconstant.
 x=F(1,7);y=F(0);demand((2*x-2*y)%1==0)
elif m=='exact_character_required':
 # finite two-label superposition has no simultaneous phase eigenvalue when phases differ.
 a,b=1,-1;demand(a==b)
else:raise ValueError(m)
raise RuntimeError('mutant unexpectedly passed')
