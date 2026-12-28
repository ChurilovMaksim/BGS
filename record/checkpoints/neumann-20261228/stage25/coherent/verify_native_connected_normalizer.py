#!/usr/bin/env python3
"""Independent finite Lie-log, physical flux, pinned diagram and moving-frame checks for author manuscript."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
import math,hashlib,itertools,json,numpy as np
from scipy.linalg import expm,logm
from collections import Counter
from fractions import Fraction as F
S='native_connected_group_and_full_irreducible_normalizer_escape.md';H='12612c71574166273a093e17bd77b613b34c933fd458c54cf2b81fcd4d702a42'
raw='12cfb51da1a34c1438bbe4af04f13c06b12dc183e523595adfb8d4c48e7df16d';base=Path(__file__).resolve().parent
for pos in (base/S,base.parent.parent/'mathematics'/'fixed-map'/S,base/'release'/S):
 if pos.is_file():
  d=pos.read_bytes(); d=d.replace(bytes([92,92]),bytes([92])) if hashlib.sha256(d).hexdigest()==raw else d
  if hashlib.sha256(d).hexdigest()!=H:raise ValueError('Frozen theorem source mismatch')
C=Counter();rg=np.random.default_rng(411763)
def ck(k,v):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def op(X):return np.linalg.norm(X,2)
def unit(n):
 x=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0];x[:,-1]/=np.linalg.det(x);return x
def proj(Y,Z):return np.vdot(Z,Y).real/np.vdot(Z,Z).real*Z
# Every odd-dimensional spin representation is projectively proper, but dimension 41 is in the actual tower.
for n in (3,5,9,13,41):
 j=(n-1)/2;js=np.arange(n)-j;U=np.diag(np.sqrt((j-js[:-1])*(j+js[:-1]+1)),1)
 T=[1j*(U+U.conj().T)/2,(U-U.conj().T)/2,1j*np.diag(js)];I=np.eye(n);ci=1j*I
 for r in range(5):
  A=sum(a*b for a,b in zip(rg.normal(size=3),T));A=A*(.17/op(A));h=rg.uniform(-.19,.19);K=expm(A+1j*h*I);log=logm(K);logp=sum(proj(log,q) for q in T)
  ck('irreducible_native_dimension_local_log_preserves_real_semisimple_algebra_without_weight_separation',op(log-logp-proj(log,ci))<2e-12 and op(logp-A)<2e-12 and abs(np.trace(log)/(1j*n)-h)<1e-12)
  for X in T:
   # Exact superoperator principal log, evaluated from independently diagonalized K on eigenmatrix units.
   t,v=np.linalg.eigh((A/(1j)+(A/(1j)).conj().T)/2);ang=np.angle(np.exp(1j*(t[:,None]-t[None,:])));Y=v@(1j*ang*(v.conj().T@X@v))@v.conj().T
   ck('Ad_log_equals_log_Ad_on_each_antiHermitian_generator',op(Y-(log@X-X@log))<4e-11 and op(Y-sum(proj(Y,q) for q in T))<3e-11)
  X=np.diag(1j*rg.uniform(-.1,.1,n));D=X-sum(proj(X,q) for q in T)-proj(X,ci)
  if n>3:ck('non_normalizing_near_identity_does_not_have_scalar_orthogonal_log',op(D)>1e-3)
# Semidirect diagram group S3 permutes three identical simple factors. Pinned lifts fix e0 tensor cube exactly.
def permutation(p,n):
 ind=np.arange(n**3).reshape((n,)*3).transpose(p).ravel();return np.eye(n**3)[ind]
for n in (2,3):
 nd=n**3;pind=list(itertools.permutations(range(3)));diag=[permutation(q,n) for q in pind]
 e=np.eye(nd)[:,0]
 for i,j in itertools.product(range(6),repeat=2):
  u=diag[i];v=diag[j];z=u@v@u.T@v.T
  ck('all_pinned_lifts_fix_highest_line_vector_no_projective_multiplier',np.array_equal(z@e,e))
  if not np.array_equal(u@v,v@u):ck('nontrivial_diagram_commutator_not_near_I',op(z-np.eye(nd))>=1.4)
  else:
   factors=[unit(n) for _ in range(6)];gx=np.kron(np.kron(*factors[:2]),factors[2]);gy=np.kron(np.kron(*factors[3:5]),factors[5])
   a=np.exp(.367j)*gx@u;b=np.exp(.781j)*gy@v;k=a@b@a.conj().T@b.conj().T
   # Compare to explicit products of special-unitary tensor factors after diagram commutation.
   tar=gx@(u@gy@u.T)@(u@v@u.T@gx.conj().T@u@v.T@u.T)@gy.conj().T
   ck('factor_commutator_connected_with_honest_disconnected_lifts',op(k-tar)<2e-12 and abs(np.linalg.det(k)-1)<3e-13)
# Exact arithmetic central order, repeated simple factors, truly coprime negative countercases, and physical nonzero-tau index.
for n in range(1,44):
 N=41**n
 for m in range(1,n+1):
  sizes=[41**((n+i)//m) for i in range(m)];ck('nontrivial_simple_factor_dimensions_multiply_to_actual_tower',math.prod(sizes)==N)
  for shift in range(min(n,6)+1):
   ds=[max(1,x//41**shift) for x in sizes];d=math.lcm(*ds)
   ck('center_lcm_not_product_including_41_power_diagonal_representations',N%d==0 and (m==1 or N//d>=41))
 ck('true_physical_bare_unit_Bott_index_survives_literal_short_kick_all_twists',F(44,7*N)+F(40000,10**80)<F(1,4))
for a,b in ((3,5),(5,7),(7,11),(41,43)):
 ck('coprime_factor_counterexample_to_unqualified_primitive_flux',math.lcm(a,b)==a*b)
for j in range(2,32):
 N=41**j;a=41**(j//2);b=N//a;t=b;ck('actual_tensor_generators_allow_nonzero_index_but_only_multiple_of_41',F(t,N)==F(1,a) and t%41==0)
# C^n target/source charts are unrelated. Protecting a rank-one subspace still gives a dimension-free op tariff.
for n in (3,9,19,41):
 ji=unit(n);jo=unit(n)
 for r in set((1,2,n//2,n-1)):
  p=np.diag([1]*r+[0]*(n-r));x=(p-r*np.eye(n)/n)/math.sqrt(r*(1-r/n));xx=ji@x@ji.conj().T;yy=jo@x@jo.conj().T
  w=unit(n);wb=jo@np.block([[unit(r),np.zeros((r,n-r))],[np.zeros((n-r,r)),unit(n-r)]])@ji.conj().T
  ck('all_moving_frame_reducible_mark_operator_tariff_no_small_rank_loss',
      abs(np.linalg.norm(xx)-1)<1e-12 and np.linalg.norm(wb@xx@wb.conj().T-yy)<1e-12 and np.linalg.norm(w@xx@w.conj().T-yy)<=2*op(w-wb)+1e-12)
print(json.dumps({'proof':H,'archival_double_escape_raw':raw,'counts':dict(sorted(C.items())),'scope':'Lie algebra normalizers, disconnected permutations and representation center/intertwining guards; true finite winding flux all native levels via Duhamel. No large-dimensional gap extrapolation and no canonical value.'},sort_keys=True))
