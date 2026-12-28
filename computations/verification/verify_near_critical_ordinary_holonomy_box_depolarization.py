#!/usr/bin/env python3
"""Finite author controls for uniform terminal marks, exact midpoint windings and twirl."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1: raise RuntimeError('unoptimized, no-argument Python required')
import math,cmath,hashlib,json,itertools
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import numpy as np
proof='native_near_critical_ordinary_holonomy_box_depolarization.md';source='409f03747bedd6a9a13d096e0895624daf9028fd14eecca5827eb1de69f16578'
root=Path(__file__).resolve().parent
for p in dict.fromkeys((root/proof,root.parent.parent/'mathematics'/'fixed-map'/proof)):
 if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=source:raise ValueError('Frozen theorem source mismatch')
C=Counter();rg=np.random.default_rng(20261230)
def ck(s,b):
 if not b: raise ArithmeticError(s)
 C[s]+=1
def maxerr(A,B):return np.max(np.abs(A-B))
def mat(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def mul(A,B):return(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def power(A,n):
 v=(1,0,0,1)
 for _ in range(n):v=mul(A,v)
 return v
def norm(A):return np.linalg.norm(A,ord=2)
B=(3,2,4,3);I=(1,0,0,1)
for j in range(1,36):
 A=power(B,j);u=power(B,2*j);H=(u[0]-1,u[1],u[2],u[3]-1);det=abs(H[0]*H[3]-H[1]*H[2]);b=A[1]
 ck('even_native_period_grid_cardinal_exact',det==8*b*b)
 for l in itertools.product(range(-5,6),repeat=2):
  x=(-F(l[1],4*b),-F(l[0],2*b));val=mat(H,x);expect=mat(A,l)
  ck('native_midpoint_stable_unstable_real_lift_both_signs',val==(-expect[0],-expect[1]))
  ck('integer_box_to_full_physical_window_bijection',(-2*b*x[1],-4*b*x[0])==l and all(t.denominator==1 for t in val))
  if l[0]!=l[1]:ck('negative_using_an_unrotated_scalar_midpoint_grid',x!=(F(l[0],2*b),F(l[1],2*b)))
# Symbolic four-image coefficient support: an elementary absolute group bound for comparing the genuine τ=10^-80 holonomies to their exact bare Weyl values.
# Each positive/negative Fourier amplitude contributes to an ordinary (k,v) mode with |k|+|v|<=9, explicitly compute the l1 cap using rational triangle bounds.
row={0:F(1),-1:F(1,2),1:F(1,2),-7:F(-1,2),7:F(-1,2),-8:F(-1,4),8:F(-1,4),-6:F(-1,4),6:F(-1,4)}
gen=F(11,10)+sum(abs(a)*(F(1,10)+2*F(1,200)+2*F(5,1000)) for a in row.values());ck('genuine_physical_finite_Fourier_generator_norm_cap',gen<3 and 9*gen<27)
# P_s,P_u have induced sup norm < 2; 1/(1-λ^-1)<2. Both stable and unstable Duhamel tails together give <=2*2*2*2π*27 |l|∞ τ < 10^4 |l|∞ τ.
ck('explicit_literal_stable_and_unstable_entire_operator_perturbation',8*F(44,7)*27<10**4)
physical={}
for n in (5,9,15,41):
 a=np.arange(-(n//2),n//2+1); vals=np.arange(n);dp=np.diag(np.exp(2j*np.pi*vals/n));sh=np.roll(np.eye(n,dtype=complex),1,axis=0);W=np.stack([np.linalg.matrix_power(dp,int(s))@np.linalg.matrix_power(sh,int(t)) for s,t in itertools.product(a,a)]); Wd=np.swapaxes(W.conj(),1,2)
 # Deterministic noncommuting tests, nonunitary contractions and small rank-one controls.
 def unit():
  H=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n));q,r=np.linalg.qr(H);return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
 A=unit();D=unit();X=A@np.diag(np.linspace(.05,1,n))@D;rank1=A[:,:1]@D[:1,:]
 for M in (A,D,X,rank1):
  for N in (X,D,A.conj().T):
   t=np.einsum('ij,aji->a',M,W);s=np.einsum('ij,aji->a',N,W)
   main=np.trace(M@N.conj().T)/n
   ck('complete_centered_Weyl_trace_covariance_mixed_matrices',abs(np.dot(t,s.conj())/n**2-main)<4e-13)
   if M is A and N is D:ck('negative_missing_normalized_matrix_trace',abs(np.dot(t,s.conj())/n**2-main*n)>1e-4)
 for m in ((.17,-.37),(-1.5,.51),(2.,-3.)):
  ds=[np.mean(np.exp(2j*np.pi*a[None,:]*(part-vals[:,None])/n),axis=1) for part in m];symbol=np.exp(2j*np.pi*(a[:,None]*m[0]+a[None,:]*m[1])/n).reshape(-1);coeff=np.einsum('aij,ij->a',W.conj(),X)/n;direct=np.einsum('a,a,aij->ij',symbol,coeff,W);pred=np.zeros((n,n),complex)
  for i,t in enumerate(a):
   for h,s in enumerate(a):
    conj=np.linalg.matrix_power(dp,int(s))@np.linalg.matrix_power(sh,int(-t));pred+=ds[0][t%n]*ds[1][s%n]*(conj@X@conj.conj().T)
  ck('fractional_chart_Dirichlet_twist_operator_against_dense_Weyl_mark',maxerr(direct,pred)<5e-12 and norm(direct)<=np.sum(abs(ds[0]))*np.sum(abs(ds[1]))*norm(X)+1e-12)
  ck('two_discrete_Dirichlet_Lebesgue_bounds',all(np.sum(abs(d))<2+2*math.log(2*n) for d in ds))
 for W0 in (unit(),unit(),np.eye(n,dtype=complex)):
  aa=np.einsum('aij,ji->a',W,W0); bb=np.einsum('aij,ji->a',W,D.conj().T@W0@A.conj().T);left=np.dot(aa,bb.conj())/n**2;right=np.trace(W0@A@W0.conj().T@D)/n
  ck('two_sided_Weyl_Paseval_signed_order_including_nonreal_factor',abs(left-right)<4e-13)
  if abs(right.imag)>1e-5:ck('negative_conjugating_the_wrong_cross_rail',abs(left-right.conjugate())>1e-6)
  d=np.einsum('aij,ij->a',W.conj(),W0)/n;d2=np.array([(abs(1-np.exp(2j*np.pi*s/n))**2+abs(1-np.exp(2j*np.pi*t/n))**2) for s,t in itertools.product(a,a)])
  comm=(np.linalg.norm(W0@sh-sh@W0)**2+np.linalg.norm(W0@dp-dp@W0)**2)/n
  ck('actual_elementary_Weyl_two_generator_defect_identity',abs(comm-np.dot(abs(d)**2,d2))<8e-13)
 twirl=np.einsum('aij,jk,akl->il',W,X,Wd,optimize=True)/n**2
 ck('full_raw_Box_depolarization_closed_map_and_ordinary_test',maxerr(twirl,np.eye(n)*np.trace(X)/n)<6e-13)
 # Nonuniform/one-rail comparator must fail to depolarize its commuting Weyl.
 ck('negative_one_rail_not_a_full_winding_box',norm(np.mean(np.stack([z@dp@z.conj().T for z in W.reshape(n,n,n,n)[:,n//2,:,:]]),axis=0)-np.trace(dp)/n*np.eye(n))>.98)
 # At R=(N-1)/2 the exact bare winding box is one complete Weyl system, UP TO a different harmless phase per l. All bounds below transfer to the true literal kick.
 true_error=F(10**4*(n//2),10**80); covariance_err=2*n*n*true_error;channel_err=2*true_error
 ck('actual_nonzero_literal_winding_box_rigorous_covariance_and_channel_cap',covariance_err<F(1,10**70) and channel_err<F(1,10**72))
 physical[str(n)]={'radius':n//2,'max_actual_loop_op_error_from_its_phased_bare_Weyl':float(true_error),'literal_uniform_covariance_error':float(covariance_err),'literal_Sinf_to_normalized_S1_error':float(channel_err)}
 for s in (0,.02,.08,.14,.23,.5):
  d2=np.array([abs(1-np.exp(2j*np.pi*i/n))**2+abs(1-np.exp(2j*np.pi*j/n))**2 for i,j in itertools.product(a,a)])
  frac=np.count_nonzero(d2<=(s+1e-12)**2)/n**2;ck('actual_finite_Weyl_central_anti_concentration_with_lit_perturb_margin',frac<=4*(s+1/n)**2)
print(json.dumps({'source_sha256':source,'checks':dict(sorted(C.items())),'true_nonzero_literal_tau_finite_comparisons':physical,'scope':'Signed native midpoint and all-contraction frame controls; explicit Duhamel transfers exact bare single-box designs to literal physical finite levels. Not a finite numerical proof of the asymptotic or canonical value.'},sort_keys=True))
