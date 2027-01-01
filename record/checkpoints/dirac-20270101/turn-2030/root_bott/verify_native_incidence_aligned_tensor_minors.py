if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations, product
from pathlib import Path
import json, numpy as np
rng=np.random.default_rng(413704)
def native(N):
 p=np.arange(N);x=p/N;h=pow(2,-1,N);ang=(-3-4j)/5
 rr=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
 A=np.diag((np.cos(14*np.pi*x)+rr(x)*(.1+.01*np.sin(2*np.pi*x))-.1).astype(complex));a=rr(((p+h)%N)/N)*ang/200
 for j in range(N):A[j,(j+1)%N]+=a[j];A[(j+1)%N,j]+=a[j].conjugate()
 u=p[:,None];v=p[None,:];M=np.exp(-2j*np.pi*((3*u*u-2*u*v+3*v*v)*pow(8,-1,N)%N)/N)/np.sqrt(N)
 return A,M

def block(V,X,Y,conj):
 X=np.array(X);Y=np.array(Y);K=np.ones((len(X),len(Y)),complex)
 for j,flip in enumerate(conj):
  B=V.conj() if flip else V;K*=B[X[:,j,None],Y[None,:,j]]
 return K

def check(M):
 # Scale independently by row then column norm; numerical witness not a uniform conditioning claim.
 A=M/np.linalg.norm(M,axis=1)[:,None];A=A/np.linalg.norm(A,axis=0)[None,:];s=np.linalg.svd(A,compute_uv=False);assert s[-1]>1e-10;return float(s[-1])
mins=schur=tensors=gram=0;worst=0.;smallest=1.
for N in (3,5,9):
 A,M=native(N);e,R=np.linalg.eigh(A)
 for t in (.7,1.3,3.2):
  U=(R*np.exp(1j*t*e))@R.conj().T@M;z,V=np.linalg.eig(U);V/=np.linalg.norm(V,axis=0);assert np.linalg.norm(V.conj().T@V-np.eye(N))<1e-8
  for d in range(1,N+1):
   if N<=5: pairs=product(combinations(range(N),d),repeat=2)
   else:pairs=[(sorted(rng.choice(N,d,replace=False)),sorted(rng.choice(N,d,replace=False))) for _ in range(18)]
   for xs,ys in pairs:
    for p,q in ((1,0),(1,1),(2,2),(2,1)):
     Z=V**p*V.conj()**q;B=Z[np.ix_(xs,ys)];smallest=min(smallest,check(B));mins+=int((p,q)==(1,0));schur+=int((p,q)!=(1,0))
  for k in (2,3,4,5):
   for _ in range(18):
    n=N**k;d=min(9,int(rng.integers(1,n+1)));X=np.array(np.unravel_index(rng.choice(n,d,replace=False),(N,)*k)).T
    sigma=rng.permutation(N);Y=sigma[X];mix=rng.integers(0,2,size=k).astype(bool);K=block(V,X,Y,mix);smallest=min(smallest,check(K));tensors+=1
    B=np.zeros((d,d),complex)
    for y in Y:
     item=np.ones((d,d),complex)
     for j in range(k):
      v=V[:,y[j]];P=np.outer(v,v.conj());P=P.T if mix[j] else P;item*=P[np.ix_(X[:,j],X[:,j])]
     B+=item
    err=float(np.max(abs(B-K@K.conj().T)));assert err<1e-12;worst=max(worst,err);gram+=1
# Incompatible incidence: swapped physical tuples and all-equal spectral labels force identical rows in ordinary tensor.
for N in (3,5,7):
 V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 K=block(V,[(0,1),(1,0)],[(0,0),(1,1)],[False,False]);assert np.linalg.matrix_rank(K,tol=1e-12)==1
out=dict(moderate_native_eigenvector_minors=mins,mixed_schur_minors=schur,matched_tensor_blocks=tensors,projector_gram_controls=gram,adverse_incompatible_incidence=3,min_normalized_finite_singular=smallest,max_gram_error=worst,scope='moderate t numerical controls; exact result uses native full flag and proved S_N Galois transfer')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
