"""Finite diagnostics: Casimir clipping adversaries, Gaussian moments and four-slot Lie trees."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json
from math import prod

def basis(n):
 B=[];I=np.eye(n,dtype=complex)
 for i in range(1,n):
  x=np.zeros(n);x[:i]=1;x[i]=-i;x*=np.sqrt(n/(i*(i+1)));B.append(np.diag(x))
 for i in range(n):
  for j in range(i):
   E=np.outer(I[i],I[j]);B.extend([(E+E.T)*np.sqrt(n/2),1j*(E-E.T)*np.sqrt(n/2)])
 return np.array(B)
def J(A):
 I=np.eye(len(A));P=np.kron(A,I)+np.kron(I,A);Q=-np.kron(A.T,I)-np.kron(I,A.T)
 return np.kron(P,np.eye(len(A)**2))+np.kron(np.eye(len(A)**2),Q)
def comm(A,B):return 1j*(A@B-B@A)
def main():
 rng=np.random.default_rng(411117);clip=cas=ward=bracket=counts=gauss=0;worst=0.
 for n in (3,5,8,11):
  allB=basis(n);B0=allB.reshape(len(allB),-1);assert np.linalg.norm(B0@B0.conj().T/n-np.eye(len(allB)))<1e-10
  for d in (1,min(3,n),min(n-1,len(allB)),len(allB)//3,len(allB)):
   for mode in (0,1):
    if mode: select=rng.choice(len(allB),size=d,replace=False)
    else:select=np.arange(d)
    A=allB[select]/np.sqrt(d);S=sum(X@X for X in A);vals,F=np.linalg.eigh(S);Q=F[:,vals<=4]@F[:,vals<=4].conj().T if np.any(vals<=4) else np.zeros_like(S)
    X=Q[None,:,:]@A@Q[None,:,:];X-=np.trace(X,axis1=-2,axis2=-1)[:,None,None]*np.eye(n)[None,:,:]/n
    err=sum(np.linalg.norm(X[i]-A[i])**2 for i in range(d))/n;tail=np.trace(S@(np.eye(n)-Q)).real/n;sr=F@np.diag(np.sqrt(np.maximum(0,vals)))@F.conj().T;flat=np.linalg.norm(sr-np.eye(n))**2/n
    assert err<=4*tail+1e-9 and tail<=4*flat+1e-9;clip+=1
    Sx=sum(Ai@Ai for Ai in X);assert max(np.linalg.eigvalsh(Sx))<=10+1e-9
    Z=X.reshape(d,-1)/np.sqrt(n);cov=Z.conj().T@Z;assert max(np.linalg.eigvalsh(cov))<=1/d+1e-9;cas+=1
    if n<=5:
     JA=np.array([J(Ai) for Ai in X]);rho= rng.normal(size=n**4)+1j*rng.normal(size=n**4);rho/=np.linalg.norm(rho)
     expectation=sum(np.linalg.norm(Jx@rho)**2 for Jx in JA)
     for _ in range(10):
      B=[sum(z*Ai for z,Ai in zip(rng.normal(size=d),X)) for i in range(4)]
      C=comm(B[0],B[1]);D=comm(B[2],B[3]);W=comm(C,D);JV=J(W);assert np.linalg.norm(J(W)-comm(J(C),J(D)))<1e-8;ward+=1
      w=[np.linalg.norm(J(Bi)@rho) for Bi in B];norms=[np.linalg.norm(Bi,ord=2) for Bi in B];cap=4**3*sum(w[i]*prod(norms[j] for j in range(4) if j!=i) for i in range(4));e=np.linalg.norm(JV@rho);assert e<=cap+1e-8;bracket+=1
      worst=max(worst,e/max(1e-15,cap))
     # Independent Wick exact fourth trace check: E B^4 from all 3 pairings.
     m4=0.
     for Ai,Aj in product(X,repeat=2):m4+=np.trace(Ai@Ai@Aj@Aj+Ai@Aj@Ai@Aj+Ai@Aj@Aj@Ai).real
     assert m4<=3*10*np.trace(Sx).real+1e-8;gauss+=1
 print(json.dumps(dict(Casimir_clipping_fixtures=clip,positive_second_moment_covariance=cas,exact_four_slot_Lie_checks=ward,independent_leaf_deterministic_tree_checks=bracket,exact_Gaussian_Wick_fourth_moments=gauss,max_normalized_tree_bound=worst),sort_keys=True))
if __name__=='__main__':main()
