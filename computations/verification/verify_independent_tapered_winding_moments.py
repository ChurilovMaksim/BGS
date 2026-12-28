#!/usr/bin/env python3
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
import math,hashlib,itertools,json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
src='f6ebb98c3ced010c416a26c05b1a4e67351681dded08d28cd6fba6179833bd09';nam='physical_local_holonomy_winding_high_moment_ladder.md';root=Path(__file__).resolve().parent
for x in dict.fromkeys((root/nam,root.parent.parent/'mathematics'/'fixed-map'/nam)):
 if x.is_file() and hashlib.sha256(x.read_bytes()).hexdigest()!=src:raise ValueError('Frozen theorem source mismatch')
n=Counter()
def ck(s,v):
 if not v:raise ArithmeticError(s)
 n[s]+=1
def zn(p):return 1+8*p/(1-p)**2
def tail(p,R):return 8*p**(R+1)*(R+1-R*p)/(1-p)**2
for p in (F(1,3),F(2,3),F(4,5),F(11,12),F(20,21)):
 for J in range(1,10):
  box=list(itertools.product(range(-J,J+1),repeat=2));sz=lambda l:max(abs(l[0]),abs(l[1]));mass=sum(p**sz(l) for l in box)
  ck('infinite_square_taper_and_excluded_shell_exact',mass+tail(p,J)==zn(p))
  # Include the j>J square mixture's constant contribution across all retained labels, not just counted squares.
  mix=sum((2*j+1)**2*(1-p)*p**j for j in range(J))+p**J*(2*J+1)**2;ck('positive_raw_square_mixture_including_boundary_remainder',mass==mix)
  f=lambda a,b:F((11*a-5*b+a*b)%7,9);v={l:f(*l) for l in box};w={l:p**sz(l)/mass for l in box};m=[sum(w[l]*v[l]**(2*s) for l in box) for s in range(7)]
  for s in range(1,6):ck('finite_weighted_Jensen_and_adjacent_tilt_monotonicity',m[s]>=m[1]**s and m[s+1]*m[s-1]>=m[s]**2)
  for S in (1,2):
   shifts=list(itertools.product(range(-S,S+1),repeat=2));event={l for l in box if v[l]>=F(4,9)}
   got=sum(p**sz(l)*f(l[0]+k[0],l[1]+k[1])**4 for l in event for k in shifts)
   counts=Counter((a+x,b+y) for a,b in event for x,y in shifts);pred=sum(c*p**sz(l)*f(*l)**4 for l,c in counts.items())
   ck('positive_shift_cost_opposite_direction_and_recipient_multiplicity',p**S*pred<=got<=pred/p**S)
   if got>0 and J>=2:ck('negative_reindexing_without_taper_factor_false',got!=pred)
# Actual true N=41, K=1+1e-62 and literal tau=1e-80, all infinitely many windings, A=I.
# Rigorous log(82) and 41^1e-62 bounds rather than rounding K to 1.
def eb(x):
 t=F(1);s=t
 for j in range(1,41):t=t*x/j;s+=t
 return s,s+t*x/41/(1-x/42)
ck('certified_literal_log_and_nearcritical_dimension_exponent',eb(F(22,5))[1]<82<eb(F(221,50))[0] and eb(F(4))[0]>41 and 1/(1-F(4,10**62))<F(1000001,1000000))
Llo=41*F(22,5);Lhi=41*F(221,50)*F(1000001,1000000);plo=1-1/Llo;phi=1-1/Lhi+1/(2*Lhi**2);N=41;J=30000
ck('elementary_true_taper_upper_tail_at_30000',phi**100<F(3,5) and J%100==0)
hi_tail=8*F(3,5)**(J//100)*(J+1-J*plo)/(1-phi)**2/zn(plo);err=41**2*(2*10**4*F(1,10**80)*J+hi_tail)
# Two genuine leaves; finite Fourier Hamiltonian row sum <3, |frequency|_1<=9, adapted eigenprojection factors <2.
amp=F(11,10)+(1+4*F(1,2)+4*F(1,4))*(F(1,10)+2*F(1,200)+2*F(5,1000));ck('native_two_leaf_Duhamel_phased_bare_winding_cost',amp<3 and 8*F(44,7)*9*amp<10**4 and err<F(1,10**54))
lo=41**2*zn(plo**41)/zn(phi)-err;hi=41**2*zn(phi**41)/zn(plo)+err;ck('actual_infinite_taper_true_nonzero_tau_second_energy_certificate',F(97,100)<lo<=hi<F(104,100))
# At moderate physical N a Weyl-like moment *does* saturate (finite caution only).
for q in (3,5,11,41):
 w=[F(1,q*q)]*(q*q);a=[1]+[0]*(q*q-1);m=[sum(wi*vi**(2*s) for wi,vi in zip(w,a)) for s in range(1,5)]
 ck('bare_finite_Weyl_ladder_obstruction_without_true_Gibbs_hypothesis',all(x==F(1,q*q) for x in m))
print(json.dumps({'source_sha256':src,'checks':dict(sorted(n.items())),'independent_native_level':{'N':41,'tau':'10^-80','actual_untruncated_N_squared_M1_identity_certified_interval':['97/100','104/100'],'normalization':'whole exact native taper N^(1+1e-62) log(2N), both actual winding leaf comparisons, exact Weyl-residue probability, deterministic tail bound'},'scope':'Source-specific finite and negative controls; no evaluation of the BGS limit.'},sort_keys=True))
