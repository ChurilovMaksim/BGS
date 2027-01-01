import json, numpy as np, hashlib
from pathlib import Path
if not __debug__: raise RuntimeError('optimized execution forbidden')
rng=np.random.default_rng(8157)
I=lambda d: np.eye(d,dtype=complex)
HS=lambda X:np.linalg.norm(X,'fro')
OP=lambda X:np.linalg.norm(X,2)
TN=lambda X:np.linalg.svd(X,compute_uv=False).sum()
counts={'gram_bound':0,'physical_stack':0,'relative':0,'defect':0,'stationary_anchor':0,'adverse':0}
def mat(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def rec(A,a):return np.linalg.inv(I(A.shape[1])+a*A.conj().T@A)
def pt(M,N):return np.trace(M.reshape(N,N,N,N),axis1=1,axis2=3)
def stack(Y,N):return np.vstack([Y[:,j::N] for j in range(N)])
def psqrt(M):
 d,U=np.linalg.eigh((M+M.conj().T)/2); assert d.min()>-1e-8
 return (U*np.sqrt(np.maximum(d,0)))@U.conj().T
for n in range(1,11):
 for m in [1,2*n,3*n+1]:
  for a in [.001,.1,1,7,100]:
   for scale in [.01,1,10,1e3]:
    A=scale*mat(m,n); B=A+.3*mat(m,n); R=rec(A,a); Rp=rec(B,a)
    ratio=TN(R-Rp); bound=np.sqrt(a*n)*HS(A-B)
    assert ratio<=bound+1e-8*max(1,bound);counts['gram_bound']+=1
for N in range(2,8):
 for _ in range(12):
  d=N*N; Y=mat(2*d,d); Yp=Y+.1*mat(2*d,d)
  A=stack(Y,N); B=stack(Yp,N); assert HS(A.conj().T@A-pt(Y.conj().T@Y,N))<1e-8*HS(A.conj().T@A)
  assert abs(HS(A-B)-HS(Y-Yp))<1e-8; counts['physical_stack']+=1
  # Actual W=U⊗bar U, with zero stationary overlap removed only after phase transfer.
  U,_=np.linalg.qr(mat(N,N)); th=rng.uniform(-np.pi,np.pi,N); W=U@np.diag(np.exp(1j*th))@U.conj().T
  WW=np.kron(W,W.conj()); stationary=np.column_stack([np.kron(U[:,j],U[:,j].conj()) for j in range(N)])
  E0=stationary@stationary.conj().T; inds=[i*N+j for i in range(N) for j in range(N) if i!=j]; Q=I(d)[:,inds]; E=Q.conj().T@E0@Q; H=I(len(inds))-E
  vals,vecs=np.linalg.eigh(E); F=vecs[:,vals>1e-8]@vecs[:,vals>1e-8].conj().T
  assert np.linalg.matrix_rank(F,tol=1e-8)<=N
  assert np.trace(F@H).real<=N-np.trace(E).real+1e-8
  assert HS(pt(E0,N)-I(N))<1e-8;counts['stationary_anchor']+=1
  for r in [.5,.99]:
   c=r*np.exp(.4j*(1-r)); Z=np.linalg.inv(I(d)-c*WW); G=(1-r)**2*Z.conj().T@Z
   Gnon=Q.conj().T@(G-(1-r)**2/abs(1-c)**2*E0)@Q
   Y=psqrt(Gnon); Yp=Y@(I(len(inds))-F)
   assert HS(Y-Yp)**2<=np.trace(F@H).real+1e-8
   f1=(1-r)**2/abs(1-c)**2
   comb=np.vstack([np.sqrt(f1)*psqrt(E),Y])@Q.conj().T; combp=np.vstack([np.sqrt(f1)*psqrt(E),Yp])@Q.conj().T
   a=1.; err=TN(rec(stack(comb,N),a)-rec(stack(combp,N),a))
   assert err<=np.sqrt(N)*HS(comb-combp)+1e-8; counts['defect']+=1
# Relative phase perturbation identity and order envelope, arbitrary noncommuting B,E
for d in [2,3,7,12]:
 for r in [.5,.9,.99,.99999]:
  for scale in [.1,1,1e3,1e5]:
   for shift in [-1,0,2]:
    c=r*np.exp(1j*shift*(1-r)); V=mat(d,d); B=scale*(V+V.conj().T)/2; G=mat(d,d); E=.001*(G+G.conj().T)/2
    P=lambda X:(1+c)*I(d)-1j*(1-c)*X
    K=lambda X:(1-r)*(I(d)-1j*X)@np.linalg.inv(P(X))
    M=-2j*c*np.linalg.inv(P(B+E))@E@np.linalg.inv(I(d)-1j*B)
    assert HS(K(B+E)-(I(d)+M)@K(B))<1e-7*max(1,HS(K(B)))
    delta=OP(M); assert delta<1
    Y=K(B); Yp=K(B+E)
    G=Y.conj().T@Y; Gp=Yp.conj().T@Yp
    assert np.linalg.eigvalsh(Gp-(1-delta)**2*G).min()>-1e-7
    assert np.linalg.eigvalsh((1+delta)**2*G-Gp).min()>-1e-7;counts['relative']+=1
# Raw trace instability but bounded inverse stability; benchmark trace ~N²/2.
for N in [100,1000,10000]:
 r=1-1/N; f=((1-r)/(1+r))**2; h=.5; hp=.5+1/N
 g=1-h+h*f; gp=1-hp+hp*f
 raw=N*abs(g-gp); sens=abs(1/(1+N*g)-1/(1+N*gp))
 assert raw>.98 and sens<1/N;counts['adverse']+=1
print(json.dumps({'counts':counts,'source_sha256':hashlib.sha256((Path(__file__).parent/'reciprocal_rank_critical_erasure_addendum.md').read_bytes()).hexdigest()},sort_keys=True,indent=2))
