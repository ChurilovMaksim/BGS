"""Independent spectral-head/trace stability/actual complex spectator and finite frame conditional information tests."""
import json,math,numpy as np
from collections import Counter
C=Counter();E={};rng=np.random.default_rng(433831)
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def err(k,x,t=2e-10):
 z=float(np.max(abs(x)));E[k]=max(E.get(k,0),z);ck(k,z<t)
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def norm1(x):return np.linalg.svd(x,compute_uv=False).sum()
for n in [5,9,17,29]:
 for h in range(10):
  x=np.geomspace(.9,.003*(h+1)/10,n);x/=x.sum()
  lT=x[min(n-1,max(2,2*n//3))]*1.0001;hT=x[max(1,n//4)]*.9999;B=hT/lT
  hi=x>hT;lo=x<=lT;mid=~(hi|lo);lam=np.sqrt(lT*hT);g=np.sqrt(x/(x+lam))
  A=unit(n);V=unit(n);W=unit(n);row=unit(n);col=unit(n)
  rho=(A*x)@A.conj().T;M=(A*np.sqrt(x))@V;H=(A*(np.sqrt(x)*hi))@V;L=(A*(np.sqrt(x)*lo))@V;F=(A*(np.sqrt(x)*g))@V
  # Restore full pure state actually represented by M before applying a non-Hermitian Fourier spectator.
  err('purified_marginal_actual',M@M.conj().T-rho)
  err('soft_filter_reduced_state',F@F.conj().T-(A*(x*x/(x+lam)))@A.conj().T)
  ck('soft_to_sharp_vector_squared_loss',np.linalg.norm(F-H)**2<=1/B+sum(x[mid])+B**-.5+1e-12)
  cross=np.vdot(H,row@L@col.T)
  ck('actual_complex_bipartite_interference_uses_small_eigenvalue',abs(cross)**2<=lT*sum(hi)+1e-12)
  ck('orthogonality_does_not_remove_nondiagonal_spectator',abs(cross)>1e-9)
  mrho=W@rho@W.conj().T
  for lam in [1e-4,.03,.8,2.1]:
   def f(d):return d-lam*np.eye(n)+lam**2*np.linalg.inv(d+lam*np.eye(n))
   ck('noncommuting_soft_head_uniform_trace_norm',norm1(f(mrho)-f(rho))<=2*norm1(mrho-rho)+1e-11)
  # Condition on projective outcome on the other endpoint of the finite-rank sharp component, then feed the selected endpoint into independent POVM.
  P=(A*hi)@A.conj().T;H/=np.linalg.norm(H);measurement=unit(n);out=unit(n)
  joint=abs(measurement.conj().T@H@out.conj())**2;py=joint.sum(0);pw=joint.sum(1)
  ref=np.real(np.diag(measurement.conj().T@P@measurement))/sum(hi)
  cond=joint/py
  ck('conditional_law_supported_inside_true_head',np.all(cond<=sum(hi)*ref[:,None]+1e-11))
  mi=np.sum(joint*np.log(joint/(pw[:,None]*py[None,:])))
  ck('I_word_spectator_dimension_not_spectator_outcome_count',mi<=math.log(sum(hi))+1e-11)
  # Time averaging gives defect only at moving endpoints, no power of dimension.
  for ell in [3,7,12]:
   S=np.zeros((n,n),complex);U=rho
   for _ in range(ell):S+=U/ell;U=W@U@W.conj().T
   err('true_time_telescope_endpoints',W@S@W.conj().T-S-(U-rho)/ell)
   ck('2_over_L_stationarity',norm1(W@S@W.conj().T-S)<=2/ell+1e-11)
# Close eigenvalues can switch an entire rank-one *hard* head, even for arbitrarily small input defect.
for e in [1e-2,1e-5,1e-9]:
 B=np.diag([.5+e,.5-e]);D=B[::-1,::-1]
 ck('sharp_cutoff_uniform_trace_Lipschitz_negative',2/norm1(B-D)>.4/e)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'scope':'independent true complex finite purification and trace-ideal tests; not an entropy theorem'},indent=2,sort_keys=True))
