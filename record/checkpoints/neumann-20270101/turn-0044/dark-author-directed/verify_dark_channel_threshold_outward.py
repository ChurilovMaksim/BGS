#!/usr/bin/env python3
"""True original-unitary transmission rank pencils with the same five-port, exact beta law, direct Gaussian root counts."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.linalg import eigvals
from scipy.integrate import quad
from scipy.special import betainc
import hashlib,json,sys
P=Path(__file__).resolve().parent;c=Counter();rng=np.random.default_rng(202701024777);mut=sys.argv[1] if len(sys.argv)>1 else ''
def ck(k,t):
 if not bool(t):raise RuntimeError(k)
 c[k]+=1
ck('freeze',hashlib.sha256((P/'literal_optimal_coherent_transmission_dark_channel_threshold.md').read_bytes()).hexdigest()=='87bc6f7c1e22730b4726b673ba23b3286154542bdcee0d258ec5f964b195d744')
def standard(shape):return (rng.normal(size=shape)+1j*rng.normal(size=shape))/np.sqrt(2)
nw=0;marked=0
for N in [8,11,14,19,23]:
 for ii in range(32):
  U=np.linalg.qr(standard((N,N)))[0];A=np.array([0,1,2]);B=np.array([3,4]);E=np.arange(5);R=np.arange(5,N)
  I=np.eye(N);u=U.conj().T
  def block(q):
   M=I-q*u;G=np.linalg.inv(M)[np.ix_(E,E)];S=np.eye(5)-np.linalg.inv(G);return M,S
  sN=int(rng.integers(1,4));a=A[:sN];ch=rng.uniform(.08,.95)*np.exp(1j*rng.uniform(0,6.27));M,S=block(ch)
  w=M[np.ix_(np.r_[a,R],np.r_[B,R])];mr=M[np.ix_(R,R)]
  sc=-M[np.ix_(a,B)]+M[np.ix_(a,R)]@np.linalg.solve(mr,M[np.ix_(R,B)])
  ck('true_original_pencil_schur_entries_with_spectator',np.max(abs(sc-S[np.ix_(a,B)]))<3e-13)
  ck('unweighted_rectangular_original_rank_relation',np.linalg.matrix_rank(w)==len(R)+np.linalg.matrix_rank(sc))
  if sN==2:ck('exact_square_pencil_determinant',abs(np.linalg.det(sc)-np.linalg.det(w)/np.linalg.det(mr))<1e-13)
  rows=np.r_[A[:2],R];cols=np.r_[B,R];M0=I[np.ix_(rows,cols)];M1=u[np.ix_(rows,cols)]
  ev=eigvals(M0,M1);vals=ev[np.isfinite(ev)&(abs(ev)>.08)&(abs(ev)<.97)]
  for q in vals:
   M,S=block(q);small=S[np.ix_(A[:2],B)];full=S[np.ix_(A,B)]
   _,val,vv=np.linalg.svd(small);v=vv[-1,:].conj()
   ck('finite_genuine_interior_two_output_dark_input',val[-1]<3e-11 and np.linalg.norm(small@v)<3e-11)
   ck('same_sample_third_output_does_not_vanish',abs(full[-1,:]@v)>1e-6 and np.linalg.svd(full,compute_uv=False)[-1]>1e-7)
   ck('pencil_zero_not_root_of_original_closed_unitary',np.min(abs(q-np.linalg.eigvals(U)))>1e-3)
   nw+=1
  marked+=bool(len(vals))
ck('not_all_random_finite_matrices_artificially_forced_to_have_a_zero',50<marked<160 and nw>155)
# Truly uncoupled degenerate finite example is allowed, but not the limiting Gaussian law.
U=np.diag(np.exp(1j*np.linspace(.05,5,9)));q=.31+.55j;M=np.eye(9)-q*U.conj().T;G=np.linalg.inv(M)[:5,:5];s=np.eye(5)-np.linalg.inv(G)
ck('separate_probability_vanishing_identically_zero_finite_case',np.count_nonzero(s[:2,3:5])==0)
# Reference hyperbolic modes: independent numerical quadrature checks on top of exact fractions.
for p in range(1,6):
 for j in range(12):
  for r in [.16,.32,.5,.75]:
   a=quad(lambda x:x**j*(1-x)**(p-1),0,r*r,epsabs=1e-16)[0]
   b=quad(lambda x:x**j*(1-x)**(p-1),0,1.)[0]
   ck('restricted_reference_modes_by_radial_integral',abs(a/b-betainc(j+1,p,r*r))<4e-15)
for j in range(120):
 lam=Q(3*j+7,4**(j+2));dc=Q(3*j+8,12*4**j)-Q(3*(j+1)+8,12*4**(j+1))
 ck('exact_probability_and_infinite_tail_telescope',lam==dc)
 ck('genuine_two_input_shape_not_scalar',float(lam)>Q(1,4**(j+1)) if mut!='rank' else float(lam)==Q(1,4**(j+1)))
prod=Q(1)
for j in range(26):prod*=1-Q(3*j+7,4**(j+2))
tail=Q(3*26+8,12*4**26);low=1-prod;hi=1-prod*(1-tail)
ck('rigorous_hole_complement_interval',Q(5594140483807,10**13)<low<hi<Q(5594140483809,10**13) if mut!='hole' else Q(5594140483807,10**13)<prod<Q(5594140483809,10**13))
# Directed decimal display of the rigorous interval: nearest binary float is not an interval method.
digits=16;scale=10**digits
dlo=(low.numerator*scale)//low.denominator
dhi=-((-hi.numerator*scale)//hi.denominator)
def decimal_string(k):return str(k//scale)+'.'+str(k%scale).zfill(digits)
lo_text,hi_text=decimal_string(dlo),decimal_string(dhi)
if mut=='rounding':lo_text,hi_text=str(float(low)),str(float(hi))
ck('exact_outward_display_contains_both_rational_endpoints',Q(lo_text)<=low<hi<=Q(hi_text))
# Independent reference analytic zero count of truncated iid 2-by-2 matrix polynomial via the argument principle.
# Double angular grid resolves close boundary roots; this simulation is not used as the error certificate.
K=28;R=.5;L=192;nodes=R*np.exp(2j*np.pi*np.arange(2*L)/(2*L));ev=nodes[:,None]**np.arange(K)[None,:];out=[];bad=0;hist=Counter()
for _ in range(62):
 n=64;co=standard((K,4*n));a=(ev@co).reshape(2*L,n,4);det=a[:,:,0]*a[:,:,3]-a[:,:,1]*a[:,:,2]
 def count(d):return np.rint(np.sum(np.angle(np.roll(d,-1,axis=0)/d),axis=0)/(2*np.pi)).astype(int)
 fine=count(det);coarse=count(det[::2]);bad+=np.count_nonzero(fine!=coarse)
 out+=list(fine>0);hist.update(fine.tolist())
ck('direct_iid_matrix_analytic_zero_count_not_scalar_GAF',abs(np.mean(out)-float(low))<.035 and bad<18 and min(hist)==0)
ck('dark_event_probability_not_cold_eigenphase_statement',np.mean(out)>.49)
# Linear-algebraic small-ball certificate of the quantitative continuum bound.
for m,p in [(2,2),(3,2),(4,2),(5,3),(7,4)]:
 for j in range(230):
  a=standard((m,p));_,sv,vv=np.linalg.svd(a,full_matrices=False);v=vv[-1].conj();ii=np.argmax(abs(v));others=np.delete(a,ii,1);u=np.linalg.qr(others)[0];dist=np.linalg.norm(a[:,ii]-u@(u.conj().T@a[:,ii]))
  ck('threshold_column_distance_for_optimized_coherent_v',dist<=np.sqrt(p)*sv[-1]+1e-13)
  ck('real_energy_covers_cost_two_dimensions_not_one',2*(m-p+1)-2==2*(m-p) if mut!='net' else 2*(m-p+1)-1==2*(m-p))
  ck('complex_projection_codimension',np.linalg.matrix_rank(np.eye(m)-u@u.conj().T,tol=3e-11)==m-p+1)
print(json.dumps({'checks':sum(c.values()),'sections':dict(sorted(c.items())),'finite_actual_unitary_pencil_roots':nw,'matrices_with_checked_interior_witness':marked,'outward_decimal_event_interval':[lo_text,hi_text], 'rational_interval_numerators_denominators':[[str(low.numerator),str(low.denominator)],[str(hi.numerator),str(hi.denominator)]],'reference_iid_matrix_winding_samples':len(out),'reference_empirical_P_dark':float(np.mean(out)),'grid_disagreements':bad,'count_histogram':dict(sorted(hist.items())),'scope':'finite tests only; literal fixed-strength theorem from frozen prior GAF, not from Haar input/finite simulation'},sort_keys=True,default=int))
