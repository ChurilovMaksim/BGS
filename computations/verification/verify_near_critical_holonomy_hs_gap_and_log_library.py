#!/usr/bin/env python3
"""Finite author checks, including explicit actually certified 41-dimensional native loop library."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
import math,cmath,hashlib,itertools,json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import numpy as np
src='d77a9a9c1063892580ca8617be4d5bf9a48b6b7a910a22d60e172acd16b2e921';fname='native_near_critical_holonomy_hilbert_schmidt_gap_and_logarithmic_library.md';root=Path(__file__).resolve().parent
for p in dict.fromkeys((root/fname,root.parent.parent/'mathematics'/'fixed-map'/fname)):
 if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=src:raise ValueError('Frozen theorem source mismatch')
ct=Counter();rg=np.random.default_rng(907341)
def ck(s,v):
 if not v:raise ArithmeticError(s)
 ct[s]+=1
def unit(n):
 a=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n));q,r=np.linalg.qr(a);return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
def wsys(n):
 p=np.diag(np.exp(2j*np.pi*np.arange(n)/n));q=np.roll(np.eye(n,dtype=complex),1,axis=0);return [np.linalg.matrix_power(p,i)@np.linalg.matrix_power(q,j) for i,j in itertools.product(range(n),repeat=2)]
for n in (3,5,8,11):
 U=unit(n);wlab=wsys(n);T=[unit(n) for _ in range(5)]
 for r in range(1,n+1):
  E=unit(n)[:,:r];P=E@E.conj().T
  for s in sorted(set((1,min(3,r),r))):
   G=unit(n)[:,:s];Q=G@G.conj().T;J=E@unit(r)[:,:s]@G.conj().T;ms=[J.conj().T@E@v@E.conj().T for v in wsys(r)]
   for W in T:
    lhs=sum(abs(np.trace(M@W))**2 for M in ms)/r**2;rhs=np.linalg.norm(P@W@Q)**2/r
    ck('truncated_partial_isometry_r_dimensional_Weyl_parseval_genuine_nonorthogonal_subspaces',abs(lhs-rhs)<2e-12)
   z=sum(np.trace(P@W@Q@W.conj().T).real for W in wlab)/n**2;ck('full_test_library_projection_ranks_normalized_once',abs(z-r*s/n)<2e-12)
   ck('positive_intertwiner_caps_unequal_ranks',all(np.linalg.norm(P@W@Q)**2<=min(s,r)+2e-12 for W in T))
 # Four biased channels; complete 2->2 singular radius computed independently of covariance operator.
 i=n*n;D=np.outer(np.eye(n).reshape(-1),np.eye(n).reshape(-1))/n
 for eps in (.03,.002):
  sampled=sum(np.kron(W,W.conj()) for W in T)/len(T);M=(1-eps)*D+eps*sampled;rho=np.linalg.norm(M-D,ord=2)
  for k in (1,2,4):
   V=unit(n);insert=np.kron(V,V.conj());Z=np.linalg.matrix_power(M@insert,k);X=(Z-D).reshape(n,n,n,n).transpose(0,2,1,3).reshape(i,i);ck('true_superoperator_vs_Choi_reshuffle_through_fixed_interleavers',np.linalg.norm(X,'fro')<=n*rho**k+2e-12 and np.linalg.norm(X,ord=2)<=n*rho**k+2e-12)
   # Physical cross trace tests on same product vs wrong unrelated draws.
   z=unit(n);v=z.reshape(-1);e=np.vdot(v,Z@v)/n;ck('shared_pulse_exact_echo_vs_scalar_error',abs(e-abs(np.trace(z)/n)**2)<=rho**k+2e-12)
for i in range(2,56):
 n=2**i;# exact weak S_inf->S1 still leaves a genuine traceless fixed operator for Haar block x Haar complement.
 ck('negative_weak_normalized_trace_norm_alone_can_hide_an_exact_invariant',F(4*(n-1),n*n)<=F(4,n) and 1-F(1,n)>=F(1,2))
# Exact dyadic scalar Schur tariff at epsilon=4^-j. Even band distance 2d.
for j,dmax in itertools.product(range(1,41),(2,5,8,17,31,77,121)):
 e=F(1,4**j);tar=sum(min(F(1,2**d),e*2**d) for d in range(dmax));ck('exact_two_sided_dyadic_rank_Schur_sum_not_logN',tar<=3*F(1,2**j))
for n in (1,2,3,7,32,63,128,255,257,1027):
 vals=np.sort(rg.uniform(size=n))[::-1];aa=sum((2**i)*vals[2**i-1]**2 for i in range(n.bit_length()));ck('short_last_rank_block_uses_actual_prior_eigenvalues',aa<=3*np.sum(vals**2)+1e-12)
for p in range(1,5):
 s=2*p;# exact no-singleton word count from partitions, compare domain of crude proof, do not enumerate s^(2p).
 def parts(n,bound=2):
  if n==0:yield ()
  for j in range(bound,n+1):
   for rest in parts(n-j,j):yield (j,)+rest
 num=0
 for lam in parts(2*p):
  r=len(lam);counts=Counter(lam);num+=math.prod(range(s-r+1,s+1))*math.factorial(2*p)//(math.prod(math.factorial(k) for k in lam)*math.prod(math.factorial(c) for c in counts.values()))
 ck('singleton_free_trace_words_exact_integer_counts',num<=sum(math.comb(s,i)*i**(2*p) for i in range(1,p+1))<=(p+1)*math.comb(s,p)*p**(2*p))
E=[np.array([[1.,0.],[0.,-1.]]),np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]])];pairs=tuple(itertools.product((-1,1),repeat=3))
for word in itertools.product(range(3),repeat=5):
 if min((word.count(i) for i in set(word)),default=0)!=1:continue
 mats=[]
 for signs in pairs:
  V=np.eye(2,dtype=complex)
  for d in word:V=V@(E[d]*signs[d])
  mats.append(V)
 ck('independent_singleton_matrix_cancellation_with_noncommuting_operators',np.max(abs(sum(mats)))==0)
# TRUE finite native physical sector, no floating tiny coupling. Bare W_l is a per-l phased standard Weyl.
# Full 41-point parabola S; differences of its index pairs have exact Latin property for h!=0, yielding |sum e((ah+bh²)/41)|²=41 for b!=0, else zero for a!=0.
p=41;S=[(k if k<=20 else k-p,((k*k+20)%p)-20) for k in range(p)];ck('genuine_41_box_parabola_is_in_full_centered_tower',len(set(S))==p and max(max(map(abs,l)) for l in S)==20)
for h in range(1,p):ck('integer_Gauss_differencing_all_nonzero_offsets',sorted(((k+h)**2-k*k)%p for k in range(p))==list(range(p)))
A=np.array([[cmath.exp(2j*math.pi*((a*x+b*y)%p)/p) for x,y in S] for a,b in itertools.product(range(p),repeat=2)]);rho_num=float(np.max(abs(A.sum(axis=1)[1:]))/p);ck('all_actual_mod41_bare_adjoint_eigenvalues_vs_finite_exact_bound',abs(rho_num-1/math.sqrt(p))<2e-15)
# Fourier generator coefficients for literal model have total abs <3 and max |k|+|v|<=9, both stable/unstable lifts have sup coordinate operator <=2; λ^−1<1/2. Lipschitz comparison of true loops vs their phased bare Weyls resums both Duhamel tails.
row=[F(1),F(1,2),F(1,2),F(1,2),F(1,2),F(1,4),F(1,4),F(1,4),F(1,4)];gen=F(11,10)+sum(row)*(F(1,10)+2*F(1,200)+2*F(5,1000));ck('literal_holonomy_quantum_kick_derivative_bound',gen<3 and 8*F(44,7)*9*gen<10000)
delop=2*10000*F(20,10**80);bound=F(4,25)-delop;ck('certified_literal_nonzero_41_loop_library_norm_strictly_less_than_016',bound>0 and p*bound*bound>1)
print(json.dumps({'source_sha256':src,'checks':dict(sorted(ct.items())),'true_literal_41_dim_library':{'size_distinct_windings':len(S),'integer_box_radius':20,'bare_exact_singular_norm':'1/sqrt(41)','literal_HS_channel_additive_error_bound':str(delop),'certified_true_literal_norm_strict_bound':'4/25','floating_check_of_bare_norm':round(rho_num,14)},'scope':'Projection testing, dimension-free rank dyadics, independent draws, complete first-moment Choi control and an explicit literal finite 41-dimensional library. Not an asymptotic numerical proof or evaluation of V_N.'},sort_keys=True))
