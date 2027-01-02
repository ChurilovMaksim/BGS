#!/usr/bin/env python3
"""Finite algebra tests and exact relative-QE noncommuting blocks."""
import json
import numpy as np
from scipy.linalg import schur
from scipy.optimize import linear_sum_assignment
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def adj(x): return x.conj().T
def hs2(x): return np.trace(adj(x)@x).real
def close(label,a,b,atol=2e-9,rtol=2e-8):
    a,b=np.asarray(a),np.asarray(b)
    err=float(np.max(np.abs(a-b))) if a.size else 0
    maxerr[label]=max(maxerr.get(label,0),err); counts[label]=counts.get(label,0)+1
    if not np.allclose(a,b,rtol=rtol,atol=atol): raise RuntimeError((label,err))
def upper(label,a,b,tol=2e-9):
    counts[label]=counts.get(label,0)+1
    if a>b+tol*max(1.,abs(b)): raise RuntimeError((label,a,b))
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def make(U,C,s,linear):
    c,V=np.linalg.eigh(C); r=c.sum()
    vals=1-(1-np.exp(-s/r))*c if linear else np.exp(-s*c/r)
    D=(V*vals)@adj(V); K=D@U; gamma=-np.log(vals).sum(); rho=np.exp(-gamma/len(U))
    B=(V*np.sqrt(np.maximum(0,1-vals*vals)))@adj(V)
    return D,B,K,rho
def short(a,b): return np.abs(np.angle(np.exp(1j*(a-b))))
for n in range(2,13):
  U=haar(n); I=np.eye(n); C0=haar(n)
  for linear in [False,True]:
    C=(C0*rng.uniform(.05,1,size=n))@adj(C0)
    D,B,K,rho=make(U,C,.8,linear)
    S,Q=schur(K,output='complex')
    lam=np.diag(S); V=Q@np.diag(lam/np.abs(lam))@adj(Q)
    close("positive_det_gamma",np.linalg.det(D),rho**n)
    for k in [1,2,3,n]:
      Ko=np.linalg.matrix_power(K,k); Uo=np.linalg.matrix_power(U,k); Vo=np.linalg.matrix_power(V,k)
      Ki=np.linalg.matrix_power(np.linalg.inv(K),k); Ui=adj(Uo)
      A=Q@np.diag(lam**k)@adj(Q)
      close("Schur_exact_offdiag",hs2(Ko-A),hs2(Ko)-np.sum(np.abs(lam)**(2*k)))
      upper("determinant_AMGM",n*rho**(2*k),np.sum(np.abs(lam)**(2*k)))
      X=adj(Q)@(rho**k*Uo)@Q-np.diag(lam**k)
      Ef=hs2(Ko-rho**k*Uo); Ei=hs2(Ki-rho**(-k)*Ui)
      upper("forward_lower_diag",hs2(np.tril(X)),Ef)
      upper("inverse_upper",hs2(np.triu(X,1)),rho**(4*k)*Ei)
      upper("phase_rounding",rho**(2*k)*hs2(Uo-Vo),4*hs2(X))
    for j in range(3):
      z=.75*np.exp(2j*np.pi*rng.random())
      W=D-z*B@U@np.linalg.inv(I-z*K)@B
      close("det_blashcke",np.linalg.det(W),np.linalg.det(D)*np.linalg.det(I-z*np.linalg.inv(D)@U)/np.linalg.det(I-z*K))
    Vu=np.linalg.eig(U)
    th=np.angle(Vu[0]); ph=np.angle(lam)
    P=np.abs(adj(Vu[1])@Q)**2
    close("bistochastic_rows",P.sum(axis=1),np.ones(n))
    close("bistochastic_cols",P.sum(axis=0),np.ones(n))
    dist=short(th[:,None],ph[None,:]); cost=(P*dist).sum()
    ii,jj=linear_sum_assignment(dist)
    upper("matched_cost",dist[ii,jj].sum(),cost)
    exact=np.sum(P*(np.pi*dist-.5*dist**2)); accum=0.
    for m in range(1,151): accum+=hs2(np.linalg.matrix_power(U,m)-np.linalg.matrix_power(V,m))/m**2
    upper("fourier_cost_lower",accum,exact)
    upper("fourier_cost_tail",exact,accum+4*n/150)
# Noncommuting exact relative-QE blocks, rank p=2 of b=5, constant diagonal.
b=5; p=2
roots=np.exp(2j*np.pi*np.arange(b)/b); U=np.diag(roots)
vecs=np.column_stack([np.ones(b), roots[[0,2,4,1,3]]])/np.sqrt(b)
# Choose non-affine permutation to avoid pure shift symmetry.
vecs=np.column_stack([np.ones(b), roots[[0,2,1,4,3]]])/np.sqrt(b)
P=vecs@adj(vecs); close("hard_projection",P@P,P)
A=sum(np.linalg.matrix_power(U,-j)@P@np.linalg.matrix_power(U,j) for j in range(1,b+1))/b
close("exact_QE",A,p/b*np.eye(b))
rows=[]
for d in [2,4,8,16,32,64,128,256,512,1024]:
  n=b*d;r=p*d;s=.8; Ufull=U
  D=np.eye(b)-(1-np.exp(-s/r))*P; K=D@Ufull
  S,Q=schur(K,output='complex'); lam=np.diag(S)
  depth=-n*np.log(np.abs(lam))
  dist=short(np.angle(roots)[:,None],np.angle(lam)[None,:])
  Pover=np.abs(Q)**2
  i,j=linear_sum_assignment(dist)
  angle_sum=d*dist[i,j].sum()
  fourier_sum=d*np.sum(Pover*(np.pi*dist-.5*dist**2))
  radial_mean=np.mean(np.abs(depth-s))
  rows.append({"N":n,"total_angle_match":float(angle_sum),"weighted_schur_sum":float(fourier_sum),"radial_mean_error":float(radial_mean)})
  upper("exact_QE_matching",angle_sum,2*fourier_sum/np.pi)
if rows[-1]["weighted_schur_sum"]>.05 or rows[-1]["radial_mean_error"]>.05 or rows[-1]["total_angle_match"]>.05: raise RuntimeError(rows)
print(json.dumps({"checks":counts,"maxerr":maxerr,"noncommuting_exact_QE":rows},indent=2))
