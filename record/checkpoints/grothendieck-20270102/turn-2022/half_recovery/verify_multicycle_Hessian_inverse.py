import json, random
import sympy as sp
import numpy as np
rng=random.Random(3101); J=sp.Matrix([[0,1],[-1,0]]); I=sp.eye(2)
checks=0; max_sig_error=0
for q in range(2,7):
 for n in range(8):
  A=[]
  for i in range(q):
   x=sp.Rational(rng.randint(-2,2),100); y=sp.Rational(rng.randint(-2,2),100); lam=sp.Rational(rng.randint(3,8))
   A.append(sp.Matrix([[1,x],[0,1]])*sp.diag(lam,1/lam)*sp.Matrix([[1,0],[y,1]]))
  S=[(a-I).inv() for a in A]
  for s in S: assert s*J+J*s.T==-J; checks+=1
  H=sp.zeros(2*(q-1))
  # Independent xi_j to dv_i; gap dw_i=A_i S_i dv_i-S_{i+1}dv_(i+1), cumulative j..q-2.
  for col in range(2*(q-1)):
   v=[sp.zeros(2,1) for i in range(q)]; v[col//2]=J[:,col%2]; v[-1]=-v[col//2]
   w=[A[i]*S[i]*v[i]-S[(i+1)%q]*v[(i+1)%q] for i in range(q)]
   for j in range(q-1):
    z=sum(w[j:q-1],sp.zeros(2,1)); H[2*j:2*j+2,col]=z
  assert H==H.T; checks+=1
  P=I
  for a in A: P=a*P
  det_ratio=(P-I).det()/sp.prod((a-I).det() for a in A)
  assert abs(H.det())==abs(det_ratio); checks+=1
  ev=np.linalg.eigvalsh(np.asarray(H,dtype=float)); assert sum(ev>0)==q-1 and sum(ev<0)==q-1; checks+=1
  assert H.inv()*H==sp.eye(2*(q-1)); checks+=1
print(json.dumps({'scope':'exact rational noncommuting near-cone multicycle block symmetry/determinant/inverse and finite signature checks only','checks':checks,'signature_failures':max_sig_error},indent=2))
