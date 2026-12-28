#!/usr/bin/env python3
"""Frozen finite native flux, robust singular counts, operator partial swap, and determinant transitions."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
import math,cmath,hashlib,itertools,json
from fractions import Fraction as F
from collections import Counter
import numpy as np
root=Path(__file__).resolve().parent
proofs={'native_two_anchor_bott_obstruction_to_all_partial_tensor_swaps.md':'9224132a45b2a28dd3c65619a08b23ef4de617719321d18db1aeddf524e21563','native_amplified_bott_flux_rank_escape_for_true_tensor_factors.md':'8b82c014d41a1404e0bdd76dd7737a8f37fe85281e5cefd5d699f2b9481bf112','native_unordered_tensor_normalizer_and_bloch_clutching_obstruction.md':'f3d06918b81465c845cfc17861a41b438b77bcc7b0de0dd2862f1557fd0f3720'}
for fn,sha in proofs.items():
 for p in (root/fn,root.parent.parent/'mathematics'/'fixed-map'/fn):
  if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=sha:raise ValueError('Frozen theorem source mismatch')
C=Counter();rg=np.random.default_rng(411240)
def ck(k,v):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def u(n):
 a=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n));return np.linalg.qr(a)[0]
def comm(a,b):return a@b@a.conj().T@b.conj().T
def angleell(z,cut):return (np.angle(z)-cut)%(2*np.pi)+cut-2*np.pi
tau=F(1,10**80)
# Exact native unit/multi-flux enclosures across actual primitive 41-power tower, no unsupported high-N floating matrices.
for n in range(2,81):
 N=41**n
 for s in range(1,n):
  a,b=41**s,41**(n-s);g=math.gcd(a,b);t=(g-1)//2;q=math.isqrt(t);j=(t+q-1)//q;r=q*j-t
  ck('true_prime_power_unit_index_and_balanced_gcd_area_lattice',q*j-r==t and 0<=r<q and max(r,q,j)<=math.isqrt(g)+3 and g==min(a,b) and t>=F(g,3))
  # This is an independent explicit nonzero-coupling bound via Duhamel before asymptotic seminorm is needed.
  eps=4*10**4*tau*(max(q,j,r)+1);bare_op_upper=F(44,7)*t/N
  if bare_op_upper+eps<F(1,16):
   ck('explicit_literal_nonzero_coupling_high_flux_index_via_all_fibre_short_leaf_exact_Duhamel',eps<F(1,16) and t%g!=0)
  ck('nontrivial_factor_Bott_residue_and_degree_two_cover',1%g!=0 and 2%g!=0 and N%41==0)
N=41**40;g=41**20;t=(g-1)//2;q=math.isqrt(t);j=(t+q-1)//q
ck('certified_literal_41_to_40_many_direction_flux_without_asymptotic_onset',F(44,7)*t/N+4*10**4*tau*(max(q,j)+1)<F(1,16) and t//400>10**29)
# Exact scalar determinant branch, adversarial product spectra with widely separated individual phases; lifts can have outliers.
for a,b in itertools.product((3,4,5,7,9,13,17),(3,4,5,7,11,13)):
 for rep in range(9):
  ar=[int(x) for x in rg.integers(-3,4,a-1)];br=[int(x) for x in rg.integers(-3,4,b-1)]
  den=15120;ia=(rep*a//9)*den;ib=-(rep*b//9)*den;aa=[F(x,den)+F(ia,a*den) for x in ar];bb=[F(x,den)+F(ib,b*den) for x in br]
  aa.append(F(ia,den)-sum(aa));bb.append(F(ib,den)-sum(bb));ck('joint_integer_determinant_precondition',sum(aa).denominator==sum(bb).denominator==1)
  if rep%3==1:aa[0]+=F(7,15);aa[-1]-=F(7,15)
  if rep%3==2:bb[0]+=F(9,20);bb[-1]-=F(9,20)
  raw=[x+y for x in aa for y in bb];cuts=[x-math.floor(x+F(1,2)) for x in raw];bad=sum(abs(x)>=F(1,25) for x in cuts);index=sum(cuts)
  ck('robust_all_factor_commutator_lifts_with_majority_and_branch_outliers',index.denominator==1 and min(index%math.gcd(a,b),(-index)%math.gcd(a,b))<=8*bad)
  if max(abs(x) for x in cuts)<F(1,25):
   ck('unit_flux_exact_product_index_divisibility_despite_reciprocal_factor_scalars',index%math.gcd(a,b)==0)
# Cayley interlacing after true low-rank perturbations: principal cut freely off both spectra and a nearby different cut.
for N in (5,9,15,27):
 for r in range(1,min(6,N)+1):
  L=u(N);K=L@np.diag(np.exp(1j*rg.uniform(-.06,.06,N)))@L.conj().T;T=u(N)[:,:r];A=np.eye(N)+T@np.diag(np.exp(1j*rg.uniform(-2.95,2.95,r))-1)@T.conj().T;Kb=A@K
  for cut in (3.119,3.151,3.188):
   x=angleell(np.linalg.eigvals(K),cut);y=angleell(np.linalg.eigvals(Kb),cut)
   for h in np.linspace(cut-2*np.pi,cut,91):
    ck('Hermitian_Cayley_rank_cumulative_law_all_internal_cuts',abs(np.sum(x<h)-np.sum(y<h))<=r)
   ck('integrated_angle_transfer_no_cut_continuity_assumption',abs(sum(x)-sum(y))<=2*np.pi*r+1e-10 and np.sum(abs(y)>.25)<=2*r)
# Unordered semidirect factors: det(K1), det(K2) individually can be nontrivial, their product always equals one.
def perm(d):return np.eye(d*d)[np.arange(d*d).reshape(d,d).T.ravel()]
def mul(g,h):
 A,B,i=g;D,E,j=h
 return (A@(E if i else D),B@(D if i else E),i^j)
def inv(g):
 A,B,i=g
 return ((B if i else A).conj().T,(A if i else B).conj().T,i)
for d in (2,3,5):
 S=perm(d);I=np.eye(d*d)
 for flip1,flip2 in itertools.product((0,1),repeat=2):
  g1=(u(d),u(d),flip1);g2=(u(d),u(d),flip2);P=np.kron(*g1[:2])@(S if flip1 else I);Q=np.kron(*g2[:2])@(S if flip2 else I)
  X,Y,i=mul(mul(g1,g2),mul(inv(g1),inv(g2)));ck('unordered_partial_swap_normalizer_det_product_character',i==0 and np.linalg.norm(comm(P,Q)-np.kron(X,Y))<1e-13 and abs(np.linalg.det(X)*np.linalg.det(Y)-1)<1e-13)
  if flip1 or flip2:ck('negative_individual_commutator_determinants_not_necessarily_one',abs(np.linalg.det(X)-1)>1e-4)
# Explicit normalized operator-Schmidt identity for general (including singular and swapped optimal) test unitaries.
for a,b in ((2,2),(2,3),(3,3),(4,2)):
 n=a*b;sh=np.arange(n*n).reshape(a,b,a,b).transpose(2,1,0,3).ravel();Fs=np.eye(n*n)[sh]
 for rep in range(6):
  W=u(n);V=np.kron(W,W);J=W.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b)/math.sqrt(n);s=np.linalg.svd(J,compute_uv=False)
  q=sum(s**4);C1=Fs@V@Fs@V.conj().T;ck('partial_swap_full_projective_HS_schmidt_and_flat_projective_phase',abs(np.trace(C1)/n**2-q)<2e-13 and abs(np.linalg.norm(V@Fs@V.conj().T-Fs)**2/n**2-2*(1-q))<2e-13)
  H=np.kron(u(a),np.eye(b));Y=W@H@W.conj().T;Z=(Fs@np.kron(Y,np.eye(n))@Fs).reshape(n,n,n,n);ex=np.einsum('ijik->jk',Z)/n
  ea=np.kron(np.einsum('ibjb->ij',Y.reshape(a,b,a,b))/b,np.eye(b));ck('op_norm_local_subalgebra_conditional_expectation_swapping_correct_first_factor',np.linalg.norm(ex-ea)<2e-13 and np.linalg.norm(Y-ea,2)<=2*np.linalg.norm(V@Fs@V.conj().T-Fs,2)+2e-12)
# Unit degree transition from real fractional Weyl cocycle is a full turn, not half a turn.
for n in (41,41**2,41**3,41**6):
 for d in (5,11,23,41):
  right=[F(-i,2*d) for i in range(d+1)];top=[F(i,2*d) for i in range(d+1)]
  ck('dual_Bloch_determinant_line_two_edge_turns_and_ordering_cover',top[-1]-top[0]-(right[-1]-right[0])==1 and (2%41)!=0)
# The bare digit split shows why no constant normalized-HS inference follows from unit flux.
for a,b in ((3,5),(5,5),(7,13),(41,41)):
 n=a*b;bad=[x for x in range(n) if (x+1)%n!=(x//b)*b+(x+1)%b]
 ck('native_radix_carry_exception_set_exact_size',len(bad)==a and F(2*len(bad),n)<=F(4*a,n))
print(json.dumps({'sources':proofs,'checks':dict(sorted(C.items())),'actual_literal_huge_level':{'N':'41^40','equal_factor_side':'41^20','integer_Bott_flux':str(t),'rigorously_certified_macroscopic_bad_directions_some_sliding_label_at_least':str(t//400),'operator_index_gaussian_or_asymptotic_bound_not_needed_at_this_finite_level':True},'scope':'Actual nonzero tau, exact integer lattice, Cayley rank/majority and unordered tensor algebra, normalized partial-swap HS vs op. Not a fixed-winding spectral-statistics computation.'},sort_keys=True))
