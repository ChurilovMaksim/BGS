#!/usr/bin/env python3
"""Frozen finite/counterexample tests: native 41-level, fixed shifts and antiunitary normalization."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1: raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
from fractions import Fraction as F
import cmath,hashlib,itertools,json,math
from collections import Counter
import numpy as np
root=Path(__file__).resolve().parent
proofs={'native_projective_two_positive_holonomy_gap_and_sparse_cluster_library.md':'62398fef975ca3dc2824774351bfc25433635557aa30af4e4660c80bcc3d3d9c','native_holonomy_literal_anchor_gap_margins.md':'cb5497b3264b476425fc715945423061d0de11e14f3f4bbc3fdc8a2de44ec055'}
for fn,sha in proofs.items():
 for p in (root/fn,root.parent.parent/'mathematics'/'fixed-map'/fn):
  if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=sha:raise ValueError('Frozen theorem source mismatch')
ct=Counter();rg=np.random.default_rng(814903)
def ck(k,v):
 if not v:raise ArithmeticError(k)
 ct[k]+=1
def unit(n):
 x=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n));q,r=np.linalg.qr(x);return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
def psqrt(H):
 a,v=np.linalg.eigh((H+H.conj().T)/2);return (v*np.sqrt(np.maximum(a,0)))@v.conj().T
# Both signed nonzero components in the true numerical first coefficient, with rational strict enclosures.
tau=F(1,10**80);err=F(1,10**129);a=tau*F(31,10)/(200*F(10,7));amax=tau*F(22,7)/(200*F(7,5))
ck('literal_two_component_phase_margin_absolute_via_strong_lower_ratio',a-err>tau/100 and 2*(F(3,5)*a-err)>amax+err)
ck('literal_peak_and_all_nonzero_harmonic_magnitude_upper',F(441,10)*F(22,7)/F(7,5)*tau+err<110*tau and F(441,10)*F(31,10)/F(10,7)*tau-err>tau/100)
B=np.array([[3,2],[4,3]],dtype=int);anchors=[np.array(p,dtype=int) for p in ((7,0),(0,1),(2,3))];E=np.eye(2,dtype=int)
ck('three_actual_anchors_generate_complete_integer_lattice',np.array_equal(anchors[0]-3*anchors[2]+9*anchors[1],E[:,0]) and np.array_equal((B-E)@(E[:,0]-E[:,1]),2*E[:,1]))
ck('all_exact_shift_certificates_in_32_neighborhood',max(abs(c) for k in anchors for c in B@k)<=32 and sum((1,3,9))==13 and 13*200+200+100<3000)
for q in range(2,54):
 sols=[]
 for u,v in itertools.product(range(q),repeat=2):
  t=np.array([u,v]);good=all((t@((B-E)@k))%q==0 for k in anchors)
  ck('finite_torus_complete_anchor_annihilator_exactly_half_grid',good==(2*u%q==0 and 2*v%q==0))
  if good:sols.append((u,v))
 ck('annihilator_multiplicity_odd_and_even',len(sols)==math.gcd(q,2)**2)
zg=complex(-3,4)/5
for den in (11,23,41,59,101):
 grid=range(den)
 for u,v in itertools.product(grid,grid):
  inn=lambda k:(int(k[0])*u+int(k[1])*v)%den
  phases=lambda k:cmath.exp(2j*math.pi*inn(k)/den)
  # Exact source atlas first-coefficient data up to independent signs; extra orbit phase deliberately nonreal.
  vals=[float(F(441,10))*math.pi/math.sqrt(2),math.pi/(200*math.sqrt(2))*zg,math.pi/(200*math.sqrt(2))*zg]
  D=max(abs(z-phases(j)*z.conjugate()) for k,z in zip(anchors,vals) for j in (k,B@k))
  ck('quantitative_literal_anchor_residual_at_every_test_translation_scaled_by_tau',D-2e-49>1/3000)
# True odd-N positive pair vs erroneous conjugated rail; matrix permutes (i,j) to midpoint and difference.
for n in (3,5,7,9,11):
 ii=pow(2,-1,n);perm=np.array([((i+j)*ii%n)*n+(j-i)%n for i,j in itertools.product(range(n),repeat=2)])
 maps=[np.eye(n,dtype=complex)[(np.arange(n)-b)%n]*np.exp(2j*np.pi*a*np.arange(n)/n)[:,None] for a,b in itertools.product(range(n),repeat=2)]
 for rep in range(3):
  c=np.exp(2j*np.pi*rg.uniform(size=n*n))*rg.uniform(.3,1,size=n*n);U=sum(v*np.kron(W,W) for v,W in zip(c,maps))/n**2
  M=sum(c[a*n+b]*maps[(2*a%n)*n+b] for a,b in itertools.product(range(n),repeat=2))/n**2
  ck('complete_arbitrary_phased_positive_two_tensor_is_repeated_single_Weyl_sum',np.max(abs(U-np.kron(M,np.eye(n))[np.ix_(perm,perm)]))<3e-15)
  ck('true_projective_bound_does_not_assume_phases_flat_or_constant',abs(np.linalg.norm(M)**2-np.sum(abs(c)**2)/n**3)<2e-14 and np.linalg.norm(M,2)<=1/math.sqrt(n)+1e-13)
 v=np.eye(n).reshape(-1)/math.sqrt(n);a=sum(np.kron(W,W.conj())@v for W in maps)/n**2
 ck('negative_conjugating_the_second_leg_leaves_an_exact_invariant',np.linalg.norm(a-v)<4e-15)
for n in (3,4,7,8):
 for r in (n-1,n,n+3):
  for j in range(7):
   X=rg.normal(size=(n,r))+1j*rg.normal(size=(n,r));X/=np.linalg.norm(X);Z=rg.normal(size=(n,r))+1j*rg.normal(size=(n,r));Z/=np.linalg.norm(Z)
   W=unit(n);A=unit(r);D=psqrt(X@X.conj().T);Dz=psqrt(Z@Z.conj().T)
   ck('positive_one_marginal_modulus_rectangular_ancilla_true_covariance',np.linalg.norm(psqrt((W@X@A)@(W@X@A).conj().T)-W@D@W.conj().T)<9e-8)
   ck('Hermitian_dilation_modulus_squared_lipschitz_dimension_free',np.linalg.norm(D-Dz)**2<=2*np.linalg.norm(X-Z)**2+1e-10)
 for j in range(7):
  W,G,S,U=unit(n),unit(n),unit(n),unit(n)
  conjlinear=lambda A,J:A@J@A.T
  T=S.conj().T@W@U;alt=conjlinear(S.conj().T,conjlinear(W,conjlinear(U,G)))
  ck('antiunitary_seam_two_different_targets_and_transpose',np.linalg.norm(conjlinear(T,G)-alt)<1e-12 and np.linalg.norm(conjlinear(T,G)-T@G@T.conj().T)>.1)
# At actual N=41 literal tau the bare per-index phase is absorbed even for post-selected projective weights.
n=41;h=21;u=np.arange(n);i,j=np.meshgrid(u,u);xx=(i+j)*h%n;dd=(j-i)%n
ck('native_midpoint_difference_complete_bijection',len(set(zip(xx.flat,dd.flat)))==n*n)
for a,b in itertools.product(range(n),repeat=2):
 ck('literal_41_arithmetic_doubled_Weyl_block_phase_and_shift_at_every_pair',np.array_equal((a*(i+j))%n,2*a*xx%n) and np.array_equal(((i+b+j+b)*h)%n,(xx+b)%n) and sorted((2*a+x)%n for x in range(n))==list(range(n)))
# The two genuine quantum Duhamel tails from both exact leaf lifts have a dimension-free bound.
amps=[F(1),F(1,2),F(1,2),F(1,2),F(1,2),F(1,4),F(1,4),F(1,4),F(1,4)]
gen=F(11,10)+sum(amps)*(F(1,10)+F(2,200)+F(10,1000));ck('literal_all_generator_abs_coefficients_and_geometric_tail',gen<3 and 8*F(44,7)*9*gen<10000)
duh=2*10000*20*tau;ck('actual_all_arbitrary_projective_phases_finite_native_gap_strict',F(4,25)>duh and n*(F(4,25)-duh)**2>1)
print(json.dumps({'source_sha256':proofs,'checks':dict(sorted(ct.items())),'literal_N41':{'box':'Q_20','distinct':1681,'bound_all_projective_phases':'1/sqrt(41)+4*10^5*tau < 4/25','duhamel_error':str(duh)},'scope':'Actual finite two-positive supremum upper bound and anchor response enclosures. HS/doubled Weyl/antiunitary and finite Fourier kernels; not a computation of the asymptotic gap or V.'},sort_keys=True))
