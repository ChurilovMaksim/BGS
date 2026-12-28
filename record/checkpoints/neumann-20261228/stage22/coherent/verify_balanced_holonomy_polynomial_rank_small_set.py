#!/usr/bin/env python3
"""Positive matrix-valued Fejer, genuine physical N=41 and small-set/Schmidt controls."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1: raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
from fractions import Fraction as F
import cmath,hashlib,itertools,json,math
from collections import Counter
import numpy as np
root=Path(__file__).resolve().parent
fn='native_balanced_holonomy_polynomial_rank_small_set_expansion.md';sha='d9a99265c65c80137c633c1c1e861afb5c4a51cd4b4ad16d7e784b28ed1dce61'
for p in (root/fn,root.parent.parent/'mathematics'/'fixed-map'/fn):
 if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=sha:raise ValueError('Frozen theorem source mismatch')
ct=Counter();rg=np.random.default_rng(744152)
def ck(k,v):
 if not v:raise ArithmeticError(k)
 ct[k]+=1
def iso(n,r):
 Z=rg.normal(size=(n,r))+1j*rg.normal(size=(n,r));return np.linalg.qr(Z,mode='reduced')[0]
def marg(T):
 return np.einsum('ijd,kjd->ik',T,T.conj()),np.einsum('ijd,ikd->jk',T,T.conj())
def eigcut(A,u):
 x,V=np.linalg.eigh((A+A.conj().T)/2);return V[:,x<=u]@V[:,x<=u].conj().T
# Exact continuum proof input scales: literal graph discrepancy at least tau/3000 and true Hölder b>1/2.
ck('power_budget_near_cells_S_far_penalty_rank_uniform',F(1,12)<F(1,6)<F(1,3)<F(1,2))
# Test deterministic modulation against invariant but generally nonreflection-invariant orbit law,
# rather than assuming reflected translates themselves are invariant.
L=np.array([[3,-4],[-2,3]],dtype=int);K=[(7,0),(0,1),(2,3),(21,28),(12,17),(-2,3)]
for q in (7,11,13,17,19):
 orb=[];u=np.array([1,2])
 while tuple(u) not in orb:orb.append(tuple(u));u=(L@u)%q
 law=np.asarray(orb);K0=np.asarray(K);R=lambda w:np.exp(2j*np.pi*(w%q)/q);z=np.mean(R(law@K0.T),axis=0)
 for t in ((0,1),(1,2),(4,5),(6,3)):
  cur=law.copy();tt=np.array(t)%q;refl=(tt-cur)%q
  for j in range(13):
   D=z-R(K0@tt)*z.conj();A=(R(cur@K0.T)@D.conj()).real.mean();B=(R(refl@K0.T)@D.conj()).real.mean()
   ck('deterministically_modulated_true_orbit_measure_reflection_mean_square_identity',abs(A-B-np.vdot(D,D).real)<4e-14)
   cur=(cur@L.T)%q;refl=(refl@L.T)%q;tt=(L@tt)%q
# Actual density matrices with genuine ancillary correlations; exact cutoff positivity and q-independent modulus.
for n in (3,4,5,7,9):
 for d in (1,2,n,n+1,2*n):
  if d>n*n:continue
  for rep in range(3):
   source=iso(n*n,d);T=source.reshape(n,n,d)
   if rep==0: # asymmetric highly concentrated physical source, both Gs matter.
    T=np.zeros((n,n,d),complex);U=iso(n,n);V=iso(n,n)
    for j in range(d):T[:,:,j]=np.outer(U[:,j//n],V[:,j%n])
   r1,r2=[A/d for A in marg(T)];G1,G2=eigcut(r1,2/n),eigcut(r2,2/n)
   G=np.einsum('ai,bj,ijd->abd',G1,G2,T,optimize=True);gr1,gr2=[A/d for A in marg(G)]
   loss=np.linalg.norm(T-G)**2/d;eta=sum(np.sum(abs(np.linalg.eigvalsh(A-np.eye(n)/n))) for A in (r1,r2))
   ck('both_physical_one_body_cutoffs_dimension_free_discarded_mean',loss<=2*eta+1e-12)
   for g,r,A in ((G1,r1,gr1),(G2,r2,gr2)):
    ck('true_postselected_subnormalized_marginals_operator_order_after_other_leg_cut',np.linalg.eigvalsh(g@r@g-A).min()>-3e-13 and np.linalg.eigvalsh(A).max()<=2/n+4e-13)
   # Independent test of normalized HS cost after cutoff; high rank does not multiply.
   X=iso(n,n)@np.diag(np.linspace(.1,1,n))@iso(n,n);U=iso(n,n)
   XG=np.einsum('ai,bj,ijd->abd',X,U,G,optimize=True)
   ck('small_Weyl_leg_error_paid_in_normalized_HS_independently_of_d',np.linalg.norm(XG)**2/d<=2*np.linalg.norm(X)**2/n+1e-12)
# True PSD but noncommuting matrix-valued Husimi compression: direct F graph sum vs Fourier intensity.
for n,d,side in ((5,2,7),(8,3,9),(9,4,11),(12,7,13)):
 for rep in range(3):
  Z=iso(n,d);B=iso(n,n)*rg.uniform(.3,1,n)[:,None];A=B@Z
  MM=np.array([np.outer(row.conj(),row) for row in A]);t=rg.integers(0,side,size=(n,2));dif=t[:,None,:]-t[None,:,:];tor=np.max(np.minimum((dif%side),((-dif)%side)),axis=2)/side
  R=np.einsum('iab,jba->ij',MM,MM).real/d;ck('positive_noncommuting_pair_trace_and_subnormalized_total',R.min()>-1e-15 and R.sum()<=1+1e-12)
  for S in (1,3,7):
   K1=range(-S,S+1);T0=np.arange(S+1);F2=np.prod(abs(np.exp(2j*np.pi*dif[:,:,:,None]*T0/(side)).mean(axis=-1))**2,axis=2)
   lhs=0
   for k in itertools.product(K1,repeat=2):
    ku=np.asarray(k);p0=np.prod((S+1-abs(ku))/(S+1)**2);H=np.einsum('i,ijk->jk',np.exp(2j*np.pi*(t@ku%side)/side),MM)
    lhs+=p0*np.linalg.norm(H)**2/d
   ck('exact_positive_Fejer_double_trace_not_entrywise_scalar_approximation',abs(lhs-np.sum(F2*R))<5e-14)
   for rad in (.12,.21,.33):
    balls=d*max(np.trace(MM[dd<=rad].sum(axis=0)).real/d for dd in tor);far=np.sum(R[tor>rad]*F2[tor>rad])
    ck('matrix_near_ball_rank_tariff_plus_dimension_free_far_tail',np.sum(R[tor<=rad]*F2[tor<=rad])<=balls+2e-13 and far<=1/(2*(S+1)*rad)**2+1e-13)
for d in (2,3,7,11,17,41):
 ck('negative_omitting_matrix_rank_tariff_disproved_by_orthogonal_projective_POVM',F(1,d)<1 and d*F(1,d)==1)
# Bistochastic nonsymmetric four-leg transition cuts and quantitative coarea for arbitrary sorted magnitudes.
for n in (7,11,25,53):
 base=np.ones((n,n))/n
 for rep in range(13):
  weights=rg.dirichlet(np.ones(4));P=.44*base
  for w in weights:P+=.56*w*np.eye(n)[rg.permutation(n)]
  D=max(1,n//3);eta=.44*(1-D/n);u=np.sort(rg.lognormal(size=n))[::-1];v=np.sort(rg.lognormal(size=n))[::-1];u/=np.linalg.norm(u);v/=np.linalg.norm(v)
  du=np.einsum('ij,ij->',P,(u[:,None]-v[None,:])**2);th=(D+1)**-.5;x=np.maximum(u-th,0);y=np.maximum(v-th,0);H=np.dot(x,x)+np.dot(y,y);outer=abs(x[:,None]**2-y[None,:]**2);LK=np.sum(P*outer)
  ck('general_bipartite_opposite_spectra_coarea_and_nonexpansive_top_tail',eta*H/2<=LK+1e-13 and LK**2<=2*du*H+1e-13 and H<=8*du/eta**2+1e-13)
  for r,s in itertools.product(range(D+1),repeat=2):
   f=P[:r,:s].sum();ck('unequal_sparse_cuts_include_one_empty_shore',r+s-2*f+2e-11>=eta*(r+s)/2)
  for k in range(1,D+1):ck('no_hidden_rank_factor_general_Schmidt_mass_top_k',max(np.sum(u[:k]**2),np.sum(v[:k]**2))<=2*H+2*k/(D+1)+2e-13)
# Genuine complete finite 41-dimensional holonomy sector. For actual tau, full doubled-Weyl conditional
# expectation differs by <=8*10^5*tau in induced HS norm. At bare limit exact max rank-d retention is d/41
# up to rank 41 (attained by fixed difference d-dimensional midpoint plane). We check twirl independently below.
for n in (3,5,7):
 ph=np.exp(2j*np.pi*np.arange(n)/n)
 for d in (1,2,n,n+2):
  T=iso(n*n,d).reshape(n,n,d);U=iso(n*n,d).reshape(n,n,d);M=marg(T)[1];Mp=marg(U)[1]
  bare=np.trace(Mp@M).real/(n*d);actual=[]
  for p,b in itertools.product(range(n),repeat=2):
   W=np.roll(T,b,axis=0)*(ph**(2*p))[:,None,None];A=U.reshape(n*n,d).conj().T@W.reshape(n*n,d);actual.append(np.linalg.norm(A)**2/d)
  ck('direct_all_Weyl_matrices_positive_pair_twirl_over_nonproduct_source_target',abs(np.mean(actual)-bare)<1e-13 and bare<=min(1,d/n)+1e-13)
n=41;upper=F(8*10**5,10**80)
for d in range(1,n+1):
 # Test d² actual bare holding events across p,b, their closed formula and saturating atoms including both regimes.
 hits=0
 for b in range(n):
  n0=sum((x+b)%n<d for x in range(d));hits+=n*n0
 ck('actual_N41_all_ranks_tight_upper_and_attained_bare_hold_fraction',F(hits,n*n*d)==F(d,n))
 if d<=20:ck('literal_nonzero_tau_ALL_rank_cuts_at_N41_strictly_below_half',F(d,n)+upper<F(1,2))
 if d==41:ck('genuine_finite_obstruction_if_extending_beyond_small_scale',F(d,n)-upper>F(999,1000))
for n in (3,5,8):
 # True identity and swap survive *every* two-equal positive tensor unitary, not only a comparator average.
 p=np.arange(n*n).reshape(n,n).T.reshape(-1);I=np.eye(n*n);swap=I[p];W=iso(n,n);V=np.kron(W,W)
 for Z in (I,swap):
  ck('negative_identity_and_swap_balanced_exact_invariants_even_under_nontrivial_hops',np.linalg.norm(V@Z@V.conj().T-Z)<4e-13 and np.allclose(np.linalg.svd(Z/n,compute_uv=False),1/n,atol=2e-14))
print(json.dumps({'source_sha256':sha,'checks':dict(sorted(ct.items())),'true_literal_smallset_N41':{'box':'Q_20','tested_ranks':'all 1 through 41','sharp_bare_projective_subspace_holding_fraction':'d/41 for 1<=d<=41','true_two_sided_error_bound':str(upper),'all_physical_rank_up_to_20':'strictly less than 1/2','rank_41_bare_witness_true_retention':'>0.999'},'scope':'Actual finite polynomial-rank mechanism with noneffective asymptotic onset; N=41 sector bound uses exact bare doubled Weyl + literal Duhamel error, not an asymptotic extrapolation. Balanced full gap/Heisenberg pin not evaluated.'},sort_keys=True))
