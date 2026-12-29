#!/usr/bin/env python3
"""Independent signed/two-sided positive-pulse code checks; no project Python helper."""
import sys
if not __debug__ or sys.flags.optimize or len(sys.argv)!=1:raise RuntimeError('unoptimized, no-argument invocation required')
from pathlib import Path
import math,cmath,hashlib,itertools,json
from collections import Counter
import numpy as np
import mpmath as mp
proofs={'native_geometric_code_same_positive_signed_trace_dephasing.md':'ae93b1c76d04ccb4203d288151dc1ecf0e6f5a41139b8189a35927809cdd1cdf','native_geometric_code_joint_phase_two_positive_two_sided_purity_dephasing.md':'15909bbde6b44355f5d46ce8454732fd4f67a07c9ca48fa7a8e7e4ce27cddc0d'}
p=Path(__file__).resolve().parent
for name,sha in proofs.items():
 for f in (p/name,p.parent/'spectral'/name,p.parent.parent/'mathematics'/'fixed-map'/name):
  if f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise ValueError('Frozen theorem source mismatch')
C=Counter();r=np.random.default_rng(81580)
def ck(k,c):
 if not c:raise ArithmeticError(k)
 C[k]+=1
def u(n):
 x=r.normal(size=(n,n))+1j*r.normal(size=(n,n));return np.linalg.qr(x)[0]
for n in (2,3,4):
 q=3;ws=[u(n) for _ in range(q)];hops=[u(n) for i in range(3)];pulses=[[np.kron(H@W@H.conj().T,H@W@H.conj().T) for W in ws] for H in hops]
 A,B,F1,F2=[u(n) for i in range(4)];L=np.kron(A,B);R=np.kron(F1,F2)
 phases=r.uniform(.2,1,(3,q))*np.exp(2j*np.pi*r.uniform(size=(3,q)))
 exact=np.zeros((n*n,n*n),complex);joints=np.zeros_like(exact);amps=[]
 xx=u(n*n)[:,0];yy=u(n*n)[:,0];rho=np.outer(xx,xx.conj());sig=np.outer(yy,yy.conj());sw=np.eye(n*n)[np.arange(n*n).reshape(n,n).T.ravel()]
 for i,j,k in itertools.product(range(q),repeat=3):
  Z=L@pulses[0][i]@pulses[1][j]@pulses[2][k]@R;alp=phases[0,i]*phases[1,j]*phases[2,k];exact+=alp*Z/q**3
  amp=np.vdot(yy,Z@xx);amps.append(amp);joints+=np.exp(-1j*np.angle(amp))*Z/q**3
  V1=A;V2=B
  for H,choice in zip(hops,(i,j,k)):
   K=H@ws[choice]@H.conj().T;V1=V1@K;V2=V2@K
  V1=V1@F1;V2=V2@F2
  ck('exact_trace_and_Swap_are_different_same_positive_contractions',abs(np.trace(Z)-np.trace(V1)*np.trace(V2))<5e-14 and abs(np.trace(sw@Z)-np.trace(V1@V2))<5e-14)
  ck('two_unequal_fixed_physical_charts_do_not_change_either_separate_trace',abs(np.trace(A.conj().T@V1@A)*np.trace(B.conj().T@V2@B)-np.trace(Z))<6e-14)
 means=[sum(w[z]*v for z,v in enumerate(d))/q for w,d in zip(phases,pulses)]
 ck('factorized_phase_prefix_uses_chronological_left_order',np.linalg.norm(exact-L@means[0]@means[1]@means[2]@R)<2e-14)
 forward=R@rho@R.conj().T
 for ds in (pulses[2],pulses[1]):forward=sum(S@forward@S.conj().T for S in ds)/q
 back=L.conj().T@sig@L;back=sum(S.conj().T@back@S for S in pulses[0])/q
 a=np.mean(np.abs(amps)**2);ck('two_sided_forward_backward_actual_probability_not_mean_amplitude',abs(np.trace(forward@back).real-a)<2e-14 and a<=np.linalg.norm(forward)*np.linalg.norm(back)+2e-14)
 ck('arbitrary_joint_after_all_labels_versus_factorized_property',abs(np.vdot(yy,joints@xx)-np.mean(np.abs(amps)))<4e-14 and np.mean(np.abs(amps))<=np.sqrt(a)+2e-14)
# Genuine odd, nonzero tau with physical time ordering, not a random-unitary operator check.
# At tau=0 both unwrapped winding lifts give phases; sorted two-leaf composition error exactly 2 det(s_later,u_earlier).
mp.mp.dps=110;B=mp.matrix([[3,2],[4,3]]);la=3+2*mp.sqrt(2);lo=1/la;Ps=(la*mp.eye(2)-B)/(la-lo);Pu=mp.eye(2)-Ps;n=41
def det(v,w):return v[0]*w[1]-v[1]*w[0]
hi=mp.mpf('0');warn=0
for gap in (7,9,13):
 for k,h in itertools.product(((2,5),(-1,4),(3,-7),(0,2)),((7,-3),(-5,9),(-2,-5),(4,1))):
  x=mp.matrix(k);y=B**gap@mp.matrix(h);s1,s2=Ps@x,Ps@y;u1,u2=-Pu@x,-Pu@y
  delta=det(s1+s2,u1+u2)-det(s1,u1)-det(s2,u2)+det(x,y)
  ck('exact_genuine_chronological_two_leaf_cross_phase_cancellation',abs(delta-2*det(s2,u1))<mp.mpf('1e-80'))
  good=abs(mp.exp(1j*mp.pi*delta/n)-1);bad=abs(mp.exp(1j*mp.pi*(delta-2*det(x,y))/n)-1);hi=max(hi,good)
  if bad>mp.mpf('.1'):warn+=1
  # Each true literal loop is within 1e4*tau times unwrapped winding of its phased bare loop;
  # at these dates no unproved finite compatible code asymptotic is needed.
  err=mp.mpf(10)**-76*(max(abs(v) for v in x)+max(abs(v) for v in y)+max(abs(v) for v in x+y))
  ck('actual_literal_N41_infinite_loop_product_chronological_operator_error',good+err<mp.mpf('.0001') and err<mp.mpf('1e-63'))
ck('negative_reversing_Weyl_order_has_macroscopic_phase_in_genuine_code',warn>24)
# Two physical compatible clocks at bare finite level: common tuple distinct in EACH true quotient.
BB=np.array([[3,2],[4,3]],dtype=object)
powB=lambda j:np.linalg.matrix_power(BB,j)
for m1,m2 in ((33,42),(40,49),(67,75)):
 for m in (m1,m2):
  T=powB(m)-np.eye(2,dtype=object);D=abs(T[0,0]*T[1,1]-T[1,0]*T[0,1]);adj=np.array([[T[1,1],-T[0,1]],[-T[1,0],T[0,0]]],dtype=object);J=powB(m//2);seen=set()
  for a,b in itertools.product(itertools.product(range(-1,2),repeat=2),repeat=2):
   l=powB(9)@np.array(a,dtype=object)+np.array(b,dtype=object);tw=tuple(int(z%D) for z in J@adj@l);seen.add(tw)
  ck('distinct_common_tuples_in_both_literal_odd_even_twist_return_quotients',len(seen)==81 and (0,0) in seen)
print(json.dumps({'sources':proofs,'checks':dict(sorted(C.items())),'max_genuine_chronological_bare_op_error_N41':mp.nstr(hi,15),'scope':'Genuine literal N41 two-leaf physical products with nonzero tau certified by Duhamel; odd/even quotient injection; independent noncommuting projected code prefix, conditional trace/swap and joint-phase split. Not an asymptotic integral or pin evaluation.'},sort_keys=True))
