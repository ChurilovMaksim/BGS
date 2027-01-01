#!/usr/bin/env python3
"""Independent finite checks for the normalized Choi low-Kraus inverse, not actual native asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, numpy as np
from collections import Counter
rng=np.random.default_rng(6253101);counts=Counter();worst=0.
def ck(t,k):
 if not t: raise AssertionError(k)
 counts[k]+=1
def unit(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(a)[0]
def hs(a):return float(np.linalg.norm(a))
def trnorm(a):return float(np.linalg.svd(a,compute_uv=False).sum())
def herm(a):return (a+a.conj().T)/2
def vw(a,b):return np.outer(a,b.conj())
def choi(U):
 n=U.shape[0];v=U.reshape(-1)/math.sqrt(n);return vw(v,v)
def root(A):
 v,U=np.linalg.eigh(herm(A));assert v.min()>-1e-8;return (U*np.sqrt(np.maximum(v,0)))@U.conj().T
def mp(X,n):
 X=X.reshape(n,n,n,n);return n*np.trace(X,axis1=1,axis2=3), n*np.trace(X,axis1=0,axis2=2).T
def close(a,b,t=2e-8):return hs(a-b)<t
for n in (3,4,5,7):
 eye=np.eye(n);omega=eye.reshape(-1)/math.sqrt(n);O=vw(omega,omega);I=np.eye(n*n);W=[]
 for a in range(n):
  for b in range(n):W.append(np.roll(eye,a,axis=0)@np.diag(np.exp(2j*np.pi*b*np.arange(n)/n)))
 A=herm(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));A-=eye*np.trace(A)/n;A*=math.sqrt(n)/hs(A)
 for _ in range(10):
  g=unit(n);C=g@A@g.conj().T;X=sum(choi(w@C@w.conj().T) for w in W)/len(W)
  for saved in range(3):
   # Additional genuine arbitrary adjoint conjugation walks preserve both marginals.
   h=unit(n);U=np.kron(h,h.conj());X=(X+U@X@U.conj().T)/2
   S,T=mp(X,n);ck(close(S,eye) and close(T,eye),'bistochastic_Choi_diffusion')
   vals,vec=np.linalg.eigh(herm(X))
   for k in (0,1,n,n*n-1):
    z=vals[-k:] if k else np.array([]);V=vec[:,-k:] if k else np.empty((n*n,0),complex)
    z=np.maximum(z,0);Y=(V*z)@V.conj().T;beta=1-np.trace(Y).real
    S,T=mp(Y,n);ck(close(S,T),'Hermitian_covariance_marginal_equality')
    B=root(eye-S);J=Y+choi(B);s1,s2=mp(J,n)
    ck(close(s1,eye) and close(s2,eye),'exact_both_marginals_one_repair')
    ck(np.linalg.matrix_rank(J,tol=1e-8)<=k+1 and trnorm(J-X)<=2*beta+2e-8,'rank_trace_loss_repair')
    P=V@V.conj().T if k else np.zeros_like(I)
    # Ignore numerical null modes: the positive eigenmode range lies in traceless space.
    positive=z>1e-9;P=V[:,positive]@V[:,positive].conj().T
    for a in (0.,.31,1.):
     Q=a*O+(1-a)*(I-O)/(n*n-1);ck(trnorm(J-Q)+1e-8>=2*(np.trace(P@(J-Q)).real),'global_covariance_binary_bound')
    g=unit(n);G=np.kron(g,g.conj());D=herm(G@J@G.conj().T-J);d,Q=np.linalg.eigh(D)
    Dp=(Q*np.maximum(d,0))@Q.conj().T;Dm=(Q*np.maximum(-d,0))@Q.conj().T
    def twirl(Z):return sum(np.kron(w,w.conj())@Z@np.kron(w,w.conj()).conj().T for w in W)/len(W)
    _,Sp=mp(twirl(Dp),n);_,Sm=mp(twirl(Dm),n)
    ck(close(Sp,np.trace(Dp)*eye) and close(Sm,np.trace(Dm)*eye),'shared_twirl_positive_input_marginals')
    ck(abs(np.linalg.norm(Sp,2)+np.linalg.norm(Sm,2)-trnorm(D))<2e-8,'controlled_all_input_CP_sum')
    # independent random projected subspace: Ky Fan trace maximum
    Q=unit(n*n);P2=Q[:,:k]@Q[:,:k].conj().T
    ck(np.trace(P2@X).real <= np.trace(Y).real+2e-8,'noncommuting_Ky_Fan')
 # Localized unitary conjugate channels exhibit raw diamond not bounded by small normalized Choi distance.
 if n>=4:
  a=np.eye(n);a[[0,1]]=a[[1,0]];b=np.eye(n);b[[2,3]]=b[[3,2]]
  D=choi(a)-choi(b);pred=2*math.sqrt(1-(1-4/n)**2)
  ck(abs(trnorm(D)-pred)<1e-8,'raw_Choi_exact_local_swap_formula')
  rho=vw(eye[:,0],eye[:,0]);ck(trnorm(a@rho@a.T-b@rho@b.T)>2-1e-10,'raw_diamond_two_on_single_input')
print(json.dumps({'status':'PASS','checks':dict(counts)},sort_keys=True,indent=2))
