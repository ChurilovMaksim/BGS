"""Independent finite tests for true ordered-frame traces, adaptive sparse compression and quasimodes."""
import json,itertools,math
from collections import Counter
import numpy as np
rng=np.random.default_rng(20261230471);C=Counter();M={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
def unitary(n):
 U,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 return U@(np.diag(np.diag(R)/abs(np.diag(R))))
for n in (3,5,7):
 x=np.arange(n);labels=list(itertools.product(range(n),repeat=2))
 w=np.array([np.diag(np.exp(2j*np.pi*a*x/n))@np.roll(np.eye(n),b,axis=0) for a,b in labels])
 g=sum(np.exp(-np.pi*(x+k*n)**2/n) for k in range(-4,5));g/=np.linalg.norm(g);G=w@g
 U=unitary(n)
 for h in range(1,5):
  F=np.linalg.matrix_power(U,h);W=F@w@F.conj().T
  L=np.einsum('iab,jab->ij',w.conj(),W)/n
  for d in rng.integers(len(labels),size=9):
   A=(F@w[d]@G.T).T
   for e in rng.integers(len(labels),size=11):
    B=(w[e]@F@G.T).T
    v=np.einsum('xy,xy->',B.conj(),A)/n**2
    peak('ordered-identity',abs(v-L[e,d]));ck('physical-ordered-one-frame-vs-independent-trace',abs(v-L[e,d])<1.6e-14)
    v2=np.einsum('xy,xy->',(B@G.conj().T).conj(),A@G.conj().T)/n**3
    ck('true-two-frame-Choi-convolution',abs(v2-L[e,d])<1.6e-14)
    if abs(v-L[d,e])>.08:C['wrong-time-order-or-index-swap-fails']+=1
  if h!=1:continue
  # The prospective sparse lists below depend on a common orbit. The finite Schur bound
  # is valid for such adaptive choices; no evolution with inserted projectors is taken.
  for r in (1,2) if n==3 else (1,):
   Q=L if r==1 else np.kron(L,L);d=len(Q);q=unitary(d)[:,0];D=Q.conj().T
   for H in range(2,7):
    blocks=[];xs=q.copy()
    for j in range(H):
     xs=Q@xs; lst=np.argsort(np.where(np.arange(d)>0,abs(xs),-1.))[-min(2,d-1):]
     blocks.append(np.linalg.matrix_power(D,j+1)[:,lst])
    eps=max(np.linalg.norm(blocks[i].conj().T@blocks[j],2) for i in range(H) for j in range(i))
    syn=np.concatenate(blocks,axis=1);op=syn@syn.conj().T
    ck('adaptive-synthesis-Schur-operator-bound',np.linalg.eigvalsh(op)[-1]<=1+(H-1)*eps+2e-13)
    ck('full-scalar-defect-exact',np.linalg.norm(op[:,0])<1e-13)
    ind=np.arange(d);mask=ind%3==0;mask[0]=True;P=np.diag(mask.astype(float));q0=q.copy();q0[0]=0;q0/=np.linalg.norm(q0)
    err=np.linalg.norm(Q@q0-q0);direct=np.mean([np.linalg.norm((np.eye(d)-P)@np.linalg.matrix_power(Q,j)@q0)**2 for j in range(1,H+1)])
    ck('full-quasimode-direct-sum-bound',math.sqrt(direct)<=np.linalg.norm((np.eye(d)-P)@q0)+H*err+2e-13)
# Single tensor core check incl spectators free.
for r in range(1,9):
 for bits in itertools.product((0,1),repeat=r):
  ck('full-tensor-core-and-one-scalar-lower-inequalities',1-math.prod(bits)>=sum(1-b for b in bits)/r and sum(1-b for b in bits)>=1-math.prod(bits))
print(json.dumps({'source':'555649711bffb1d21032e30e518a5e339a2c20d158805dbf362f9a3749240cc6','controls':dict(C),'maxima':M,'scope':'finite quantitative input identities and adverse chronological/gauge controls; not a numerical asymptotic fixed-coupling high-chord rate'},indent=2,sort_keys=True))
