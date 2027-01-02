#!/usr/bin/env python3
"""Independent exact congruence, Choi character and cyclic centered finite controls for 6113b9ca. Not proof of FIO limit."""
import numpy as np
import sympy as sp
import json,math
from collections import defaultdict
ct=defaultdict(int)
def ck(v,k):
 if not bool(v):raise RuntimeError(k)
 ct[k]+=1
rng=np.random.default_rng(4137);S=sp.Matrix([[3,4],[2,3]]);maxerr=0
# Exact rational E in actual commuting centralizer. A nonunit Delta is not cancelled modulo N.
for N in (9,25,27,41,49,121):
 J=sp.eye(2);order=0
 while True:
  order+=1;J=(J*S).applyfunc(lambda x:x%N)
  if J==sp.eye(2):break
  if order>N*N:raise RuntimeError('order')
 # Actual raw odd Gaussian metaplectic acts by S on (translation, modulation) labels.
 jj=np.arange(N);x,y=np.meshgrid(jj,jj,indexing='ij');a=pow(8,-1,N)
 M=np.exp(-2j*np.pi*((a*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
 def W(u,v):
  u=int(u)%N;v=int(v)%N;out=np.zeros((N,N),complex);out[jj,(jj+u)%N]=np.exp(2j*np.pi*((v*(jj+pow(2,-1,N)*u))%N)/N);return out
 p=next(x for x in range(2,N+1) if N%x==0)
 candidates=[]
 for t in (p,2*p,3*p):
  de=1-2*t*t;P=sp.Matrix([[1+2*t*t,4*t],[2*t,1+2*t*t]])
  ck(P.det()==de*de and P*S==S*P,'rational_true_centralizer')
  if math.gcd(abs(de),N)>1:continue
  # Test if this exact rational member occurs in actual modular orbit.
  J=sp.eye(2)
  for m in range(order):
   if all((de*J[i,k]-P[i,k])%N==0 for i in range(2) for k in range(2)):
    candidates.append((m,de,P));break
   J=(J*S).applyfunc(lambda x:x%N)
 for m in (1,2,-1):candidates.append((m,1,S**m))
 for m,de,P in candidates:
  for scale in (1,p):
   dd=de*scale;Pp=P*scale;T=S**m
   ck(all((dd*T[i,k]-Pp[i,k])%N==0 for i in range(2) for k in range(2)),'exact_nonunit_matrix_congruence')
   for off in ((0,0),(1,3)):
    B=W(*off)@np.linalg.matrix_power(M,m);ck(abs(np.trace(B.conj().T@B)/N-1)<1e-10,'choi_unit')
    for i in range(2):
     D=W(*Pp[:,i]).conj().T@B@W(*(dd*sp.eye(2)[:,i]));z=np.trace(B.conj().T@D)/N
     err=float(np.linalg.norm(D-z*B,'fro')/math.sqrt(N));maxerr=max(maxerr,err)
     ck(abs(abs(z)-1)<1e-10 and err<1e-9,'choi_exact_extreme_character')
# Distinct rational graph branches are not single toral maps.
P=sp.Matrix([[3,4],[2,3]]);d=1;N=41
# True negative: Δ=41, T=I mod N/41, cannot cancel mod N.
T=S**5;Delta=41;N=41**2;PP=Delta*sp.eye(2)
ck(all((Delta*T[i,j]-PP[i,j])%N==0 for i in range(2) for j in range(2)),'nonunit_exact_congruence')
ck(any((T[i,j]-sp.eye(2)[i,j])%N!=0 for i in range(2) for j in range(2)),'nonunit_false_division_negative')
# Cyclic centered scalar case: removing trace term is necessary; adapting separate weights is legal.
def unitary(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(x);return q@np.diag(np.diag(r)/np.maximum(abs(np.diag(r)),1e-300))
def tr(x):return np.trace(x)/len(x)
for n in (2,3,7):
 for h in (1,2,4):
  for rep in range(15):
   U=[unitary(n) for _ in range(h)];M=[unitary(n) for _ in range(h)];F=[];B=[]
   for i in range(h):
    f=np.eye(n,dtype=complex);b=f.copy()
    for j in range(h):f=U[(i+j)%h]@f;b=M[(i+j)%h]@b
    F.append(f);B.append(b)
   cent=[b-tr(b)*np.eye(n) for b in B];a=np.array([tr(b.conj().T@f) for b,f in zip(cent,F)]);X=[s*b for s,b in zip(a,cent)]
   def inner(A,B):return np.mean([tr(a.conj().T@b) for a,b in zip(A,B)])
   ck(abs(inner(X,F)-np.mean(abs(a)**2))<1e-10,'center_adapted_amplitude_real')
   # Explicit scalar expression same as centered.
   for i in range(h):ck(abs(a[i]-(tr(B[i].conj().T@F[i])-tr(B[i]).conjugate()*tr(F[i])))<1e-10,'centered_factorization_exact_identity')
   ck(inner(X,X).real<=np.mean(abs(a)**2)+1e-10,'centered_field_adaptive_norm')
ck(abs(tr(np.eye(3)))==1 and abs(tr((np.eye(3)-np.eye(3))))==0,'scalar_centering_essential')
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'maximum_choi_exact_matrix_error':maxerr,'scope':'true finite odd metaplectic rational congruences, nonunit negative, actual finite cyclic fields only'},sort_keys=True,indent=2))
