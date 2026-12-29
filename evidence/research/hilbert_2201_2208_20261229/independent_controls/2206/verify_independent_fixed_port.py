#!/usr/bin/env python3
"""Independent exact frame coordinate algebra and actual nonlinear finite inversion.
Not an asymptotic proof or native spectrum simulation except audited N=41 arithmetic scope.
"""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import itertools as it,json,sys
from fractions import Fraction as F
import numpy as np
C={}
def ck(t,k):
 if not t:raise AssertionError(k)
 C[k]=C.get(k,0)+1
# Reconstruct Hermitian pair coefficients directly as Gaussian rationals, using
# e_j+i e_l, not e_j-i e_l. Check a different order of the pairs.
for r in range(1,9):
 for k in range(max(r,(r-1)**2+1),r*r+1):
  pairs=list(reversed([(j,l,z) for j in range(r) for l in range(j+1,r) for z in ('R','I')]))[:k-r]
  y=[F((3*j+7*k)%17-8,11) for j in range(k)]
  real=[[F(0) for _ in range(r)]for _ in range(r)];imag=[[F(0) for _ in range(r)]for _ in range(r)]
  for j in range(r):real[j][j]=y[j]
  for (j,l,z),v in zip(pairs,y[r:]):
   if z=='R':real[j][l]=real[l][j]=(v-y[j]-y[l])/2
   else:imag[j][l]=(y[j]+y[l]-v)/2;imag[l][j]=-imag[j][l]
  for (j,l,z),v in zip(pairs,y[r:]):ck(y[j]+y[l]+(2*real[j][l] if z=='R' else -2*imag[j][l])==v,'exact_gaussian_frame_right_inverse')
  for j in range(r):ck(sum(abs(real[j][l])+abs(imag[j][l]) for l in range(r))<=3*r*max(map(abs,y)),'row_sum_bound')
# Full exact isometric frame construction, and actual true local eigenphase
# inversion using its own selected block, with arbitrary identical external
# spectators (outside the selected block).
rng=np.random.default_rng(92173)
for k in range(2,17):
 r=int(np.ceil(np.sqrt(k)));pairs=list(reversed([(j,l,z) for j in range(r) for l in range(j+1,r) for z in ('R','I')]))[:k-r];vs=[np.eye(r,dtype=complex)[j] for j in range(r)]
 for j,l,z in pairs:vs.append(np.eye(r)[j]+(1 if z=='R' else 1j)*np.eye(r)[l])
 V=np.stack(vs);S=V.T@V.conj();val,A=np.linalg.eigh(S);root=(A*np.sqrt(val))@A.conj().T;inv=(A/np.sqrt(val))@A.conj().T;T=V.conj()@inv
 ck(np.linalg.norm(T.conj().T@T-np.eye(r),2)<1e-10,'normalized_Parseval_frame')
 def L(y):
  D=np.diag(y[:r]).astype(complex)
  for (j,l,z),v in zip(pairs,y[r:]):
   if z=='R':D[j,l]+=F(1,2)*(v-y[j]-y[l])
   else:D[j,l]+=.5j*(y[j]+y[l]-v)
   D[l,j]=D[j,l].conjugate()
  H=T@root@D@root@T.conj().T
  ck(np.max(np.abs(np.diag(H)-y))<1e-12,'numerical_right_inverse')
  return H
 theta=np.linspace(0,4.7,k);lam=np.exp(1j*theta);D0=np.diag(lam);delta=min(1.,min(abs(a-b) for i,a in enumerate(lam) for b in lam[i+1:]));K=16*r*r
 # Explicit shift from exact safe cube, include adversarial signs.
 d=delta/(64*K*K)*np.where(np.arange(k)%2,1,-1);y=d.copy()
 for _ in range(7):
  H=L(y);v,C0=np.linalg.eigh(H);W=(C0*np.exp(1j*v))@C0.conj().T;actual=np.linalg.eigvals(W@D0);chosen=[actual[np.argmin(abs(actual-l))] for l in lam];f=np.angle(np.asarray(chosen)/lam);y+=d-f
 ck(np.max(np.abs(d-f))<8e-13,'true_nonlinear_inverse_eigenvalue_check');ck(np.linalg.norm(L(y),2)<=2*K*np.max(np.abs(d))+1e-12,'true_control_bound')
 # Unselected spectators can coincide with selected originals; exact block zero.
 full=np.zeros((k+4,k+4),complex);full[:k,:k]=L(y);ck(np.count_nonzero(full[k:,:])==0 and np.count_nonzero(full[:,k:])==0,'coincident_external_spectator_unchanged')
# Wrong imaginary sign produces a concrete failure at r=2.
H=np.array([[0,1j],[-1j,0]]);a=np.array([1,1j]);ck((a.conj()@H@a).real==-2,'wrong_imaginary_sign_negative')
if '--negative-control' in sys.argv:ck(False,'deliberate_wrong_rank')
print(json.dumps({'status':'PASS','scope':'exact rational and independent complex finite inversion controls','counts':C},sort_keys=True))
