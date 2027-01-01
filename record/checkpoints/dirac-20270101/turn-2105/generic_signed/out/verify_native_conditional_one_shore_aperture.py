"""Finite transported conditional and sparse block positive aperture controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
import json,numpy as np

def main():
 rng=np.random.default_rng(202701011825);counts=Counter();worst=defaultdict(float)
 def unit(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*(np.diag(r)/abs(np.diag(r)))
 def tn(A):return float(np.linalg.svd(A,compute_uv=False).sum())
 def blocks(A,n):return A.reshape(n,n,n,n).transpose(1,3,0,2)
 def coh(A,n):return sum(tn(b) for b in blocks(A,n).reshape(n*n,n,n))
 def pt(A,n):return np.trace(A.reshape(n,n,n,n),axis1=1,axis2=3)
 for n in (3,5,7,9):
  for trial in range(6):
    E=unit(n);lam=np.exp(1j*rng.uniform(-np.pi,np.pi,n));U=(E*lam)@E.conj().T;W=np.kron(U,U.conj());Q=np.kron(E,E.conj());ph=np.angle(np.tile(lam.conj(),n)*np.repeat(lam,n))
    tests=[]
    D=np.zeros((n*n,n*n),complex)
    for y in range(n):
        H=unit(n);r=rng.uniform(0,1,n);ids=np.arange(n)*n+y;D[np.ix_(ids,ids)]=(H*r)@H.conj().T
    tests.append((D,False));counts['conditional_masks']+=1
    for k in (1,2,min(3,n)):
        P=np.zeros_like(D)
        for y in range(0,n,k):
            yy=np.arange(y,min(n,y+k));ids=(np.arange(n)[:,None]*n+yy).ravel();H=unit(len(ids));rr=rng.integers(1,len(ids)+1);P[np.ix_(ids,ids)]=H[:,:rr]@H[:,:rr].conj().T
        d=float(np.trace(P).real);assert coh(P,n)<=k*d+1e-8;counts['hard_sparse_block_coherence']+=1
        tests.append((P,True))
    for a,u in ((.1,.3),(.7,-.9),(5,.1)):
        phi=2*np.pi*u/n;f=1/(1+(a*n)**2*np.sin((ph+phi)/2)**2);B=(Q*f)@Q.conj().T
        for D,hard in tests:
            if hard:P=D;J=np.eye(n*n)-D
            else:
                vals,H=np.linalg.eigh(D);J=(H*np.sqrt(np.maximum(0,1-vals)))@H.conj().T;P=np.eye(n*n)-J
            d=float(np.trace(D).real);l=coh(P,n)
            if not hard:assert abs(l-np.trace(P).real)<1e-8
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));X/=np.linalg.norm(X,2);XX=np.kron(X,np.eye(n));PX=XX@P@XX.conj().T;assert coh(PX,n)<=l+1e-8
            for m in (1,2,4):
                Wm=np.linalg.matrix_power(W,m);Um=np.linalg.matrix_power(U,m);cap=np.max(abs(Um));assert abs(np.trace(PX@Wm))<=l*cap+1e-8;counts['exact_coherence_trace_bound']+=1
                K=np.pi**2/(4*m)*(d+2*l*sum(np.max(abs(np.linalg.matrix_power(U,j))) for j in range(1,m)))+np.pi**2*m*m*d/(a*a*n*n)
                Bp=np.trace(P@B).real;Bx=np.trace(PX@B).real;assert Bp<=K+1e-8 and Bx<=K+1e-8
                z=abs(np.trace(XX@P@B));assert z<=np.sqrt(max(0,Bp*Bx))+1e-8
                assert tn(pt(B-J@B@J,n))<=3*K+1e-8;counts['transport_dual_erasure']+=1
            if not hard:
                for y in range(n):
                    ids=np.arange(n)*n+y;BB=B[np.ix_(ids,ids)];check=np.linalg.eigvalsh(BB)[-1];assert check<=1+1e-8;counts['physical_conditional_operator']+=1
 print(json.dumps({'status':'PASS','counts':dict(counts)},sort_keys=True))
if __name__=='__main__':main()
