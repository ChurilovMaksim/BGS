#!/usr/bin/env python3
"""Finite noncommuting Volterra identities, Schatten cuts, and exact QE in T≫r regime."""
import json
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def adj(x): return x.conj().T
def hs(x): return np.linalg.norm(x,'fro')
def op(x): return np.linalg.norm(x,2)
def upper(label,x,y,tol=3e-8):
    counts[label]=counts.get(label,0)+1
    maxerr[label]=max(maxerr.get(label,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol*np.maximum(1,np.abs(y))): raise RuntimeError((label,x,y))
def equal(label,x,y,tol=2e-8):
    counts[label]=counts.get(label,0)+1
    e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[label]=max(maxerr.get(label,0),e)
    if not np.allclose(x,y,atol=tol,rtol=tol): raise RuntimeError((label,e))
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
for n in range(2,8):
  I=np.eye(n)
  for T in range(1,9):
    Bs=[]; Rs=[]
    for j in range(T):
      V=haar(n)
      # include endpoint eigenvalues 0,1 and noncommuting random directions
      d=rng.random(n); d[0]=0.; d[-1]=1.
      B=V@np.diag(d)@adj(V); Bs.append(B)
      Rs.append(V@np.diag(np.sqrt(d))@adj(V))
    R=np.concatenate(Rs,axis=1); S=R@adj(R); L=np.zeros((n*T,n*T),complex)
    for j in range(T):
      for k in range(j): L[j*n:(j+1)*n,k*n:(k+1)*n]=Rs[j]@Rs[k]
    P=np.eye(n,dtype=complex); E=np.zeros((n,n),complex)
    old=[P.copy()]
    for B in Bs:
      P=(I-B)@P; old.append(P.copy())
    LT=np.eye(n*T)+L; Z=np.linalg.inv(LT); M=Z@L
    equal("volterra_product",P,I-R@Z@adj(R))
    equal("volterra_remainder",P-I+S,R@M@adj(R))
    diag=np.zeros_like(L)
    for j in range(T): diag[j*n:(j+1)*n,j*n:(j+1)*n]=Bs[j]
    equal("accretivity_identity",L+adj(L),adj(R)@R-diag)
    upper("accretivity_lower",.5,np.min(np.linalg.eigvalsh((LT+adj(LT))/2)))
    upper("inverse_cap",op(Z),2.)
    upper("remainder_op",op(M),3.)
    upper("HS_L",hs(L)**2,.5*hs(S)**2)
    for j in range(T):
      for k in range(j): E+=Bs[j]@Bs[k]@old[k]
    equal("ordered_overlap_remainder",P-I+S,E)
    upper("overlap_remainder_bound",hs(P-I+S),T*hs(S))
    for j in range(1,T+1):
      St=sum(Bs[:j])
      upper("incomplete",hs(old[j]-I),2*hs(St))
    alpha=np.trace(S).real/n/2
    d,V=np.linalg.eigh(S); Pbad=(V*(d>2*alpha))@adj(V); Q=I-Pbad
    upper("bad_mass",hs(Pbad@S@Pbad),2*hs(S-alpha*I))
    X=R@M@adj(R)
    bbound=3*np.sqrt(hs(Pbad@S@Pbad)*hs(S))
    upper("bad_row",hs(Pbad@X),bbound)
    upper("bad_col",hs(X@Pbad),bbound)
    upper("good_block",hs(Q@X@Q),4*alpha*hs(L))
# Exact QE, rank-two projector per large T block, replicated b times.
# dimension N=b*T, rank r=2b, T/r=b/2 ->∞, T/N=1/b ->0.
rows=[]
for b in [3,5,8,11,14,17,20]:
  T=b*b+1; N=b*T; r=2*b; s=.8
  roots=np.exp(2j*np.pi*np.arange(T)/T); w=roots[rng.permutation(T)]
  V=np.column_stack([np.ones(T),w])/np.sqrt(T)
  I=np.eye(T,dtype=complex); P=I.copy(); Bsum=np.zeros((T,T),complex); d=1-np.exp(-s/r)
  for j in range(1,T+1):
    vj=V*roots[:,None]**(-j)
    P-=d*vj@(adj(vj)@P)
    Bsum+=d*vj@adj(vj)
  expected=2*d*np.eye(T)
  equal("exact_QE_Bsum",Bsum,expected)
  rho=np.exp(-s/N); E=np.sqrt(b)*hs(P-rho**T*I)
  scaled=E*np.sqrt(N)/T
  rows.append({"b":b,"T":T,"N":N,"r":r,"T_over_r":T/r,"T_over_N":T/N,"scaled_block_error":float(scaled)})
  upper("exact_QE_weak_corridor",scaled,4*(1/np.sqrt(r)+T/N))
print(json.dumps({"checks":counts,"maxerr":maxerr,"noncommuting_T_much_larger_than_r":rows},indent=2))
