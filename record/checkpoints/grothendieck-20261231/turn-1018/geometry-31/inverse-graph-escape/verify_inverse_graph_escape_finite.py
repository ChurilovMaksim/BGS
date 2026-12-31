#!/usr/bin/env python3
import numpy as np, json, itertools, math

def require(c,m):
 if not c:raise AssertionError(m)
def randU(n,rng):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def weyl(n,p,q):
 W=np.zeros((n,n),dtype=complex)
 for i in range(n):W[i,(i+q)%n]=np.exp(2j*np.pi*p*i/n)
 return W

def main():
 rng=np.random.default_rng(42);ct=0;worst=0.;lower=2.;wrong=0
 # Exactly tight ordinary Weyl frame suffices to replay the contraction-test algebra;
 # it is NOT taken in place of the actual physical frame in the proof.
 for n in (3,5,7,9):
  Uset=[weyl(n,p,q) for p,q in itertools.product(range(n),repeat=2)]
  eye=np.eye(n,dtype=complex)
  for _ in range(7):
   J=randU(n,rng);eta=np.exp(2j*np.pi*rng.random())
   def T(X):return J@X.T@J.conj().T
   def Ta(X):return (J.conj().T@X@J).T
   lhs=np.mean([np.linalg.norm(T(W)-eta*W,'fro')**2/n for W in Uset])
   rhs=np.mean([np.linalg.norm(Ta(G)-eta.conjugate()*G,'fro')**2/n for G in Uset])
   trT=sum(T(np.outer(eye[:,a],eye[:,b]))[a,b] for a,b in itertools.product(range(n),repeat=2))
   ref=2-2*np.real(np.conj(eta)*np.trace(J@J.conj())/n**2)
   require(abs(trT-np.trace(J@J.conj()))<1e-10,'transpose superoperator trace')
   require(abs(lhs-rhs)<1e-10 and abs(lhs-ref)<1e-10,'contraction test average')
   require(lhs>=2-2/n-1e-10,'transpose defect lower')
   # Compute double contraction test on a subset to verify identity directly.
   for G in Uset[::max(1,n//2)]:
    A=Ta(G)-eta.conjugate()*G
    a=np.mean([abs(np.trace(A.conj().T@W))**2 for W in Uset])
    require(abs(a-np.linalg.norm(A,'fro')**2/n)<1e-10,'ordinary tight frame check')
    b=np.mean([abs(np.trace(G.conj().T@(T(W)-eta*W)))**2 for W in Uset])
    require(abs(a-b)<1e-10,'adjoint trace pairing')
    ct+=1
   wrong+=int(abs(trT-np.trace(J@J.T))>.01)
   lower=min(lower,lhs);worst=max(worst,abs(lhs-ref),abs(lhs-rhs))
 require(wrong>0,'wrong conjugation trace control')
 print(json.dumps({'double_contraction_checks':ct,'min_defect':lower,'max_error':worst,'wrong_transpose_trace_rejected':wrong,'status':'PASS'},sort_keys=True))
if __name__=='__main__':main()
