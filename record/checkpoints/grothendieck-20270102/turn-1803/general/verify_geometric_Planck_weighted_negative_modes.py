#!/usr/bin/env python3
"""Finite affine Koopman compression/orbit class controls and synthetic C1 mean rates."""
import json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def upper(k,x,y,tol=1.e-9):
    counts[k]=counts.get(k,0)+1;maxerr[k]=max(maxerr.get(k,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol):raise RuntimeError((k,x,y))
def equal(k,x,y,tol=1.e-8):
    counts[k]=counts.get(k,0)+1; err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),err)
    if not np.allclose(x,y,atol=tol,rtol=tol):raise RuntimeError((k,err))
S=((3,2),(4,3)); lam=3+2*np.sqrt(2)
def mv(A,k): return (A[0][0]*k[0]+A[0][1]*k[1],A[1][0]*k[0]+A[1][1]*k[1])
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
Sinv=((3,-2),(-4,3))
# exact affine Koopman HS count and infinite geometric orbit class block weights.
rows=[]
for R in [8,16,32,64,96]:
  K=[(i,j) for i in range(-R,R+1) for j in range(-R,R+1)]
  A=((1,0),(0,1)); sumHS=0.
  for d in range(1,23):
    A=mm(S,A)
    count=sum(1 for k in K if max(map(abs,mv(A,k)))<=R)
    upper("affine_two_ended",count,32*(R+R*R*lam**(-d)))
    sumHS+=np.sqrt(count)
  # w supported on annulus (0.25,0.9), smooth finite-polynomial test profile.
  def w(k):
    z=(k[0]**2+k[1]**2)/R**2
    u=(z-.25**2)/(.9**2-.25**2)
    return (16*u*u*(1-u)*(1-u))**4 if 0<u<1 else 0.
  weights={k:w(k) for k in K if w(k)>0}
  remaining=set(weights); eig=[]
  while remaining:
    k=remaining.pop(); orbit=[k]
    for T in (S,Sinv):
      z=k
      # lattice integer norm grows exponentially in one direction; >4R after
      # an exit in the expanding cone cannot return; 32 steps suffices finite R.
      for j in range(32):
        z=mv(T,z)
        if z in remaining:
          orbit.append(z);remaining.remove(z)
    eig.append(sum(weights[z] for z in orbit))
  trace=sum(eig); hs2=sum(x*x for x in eig); npos=sum(x>0.15 for x in eig)
  equal("geometric_trace",trace,sum(weights.values()))
  upper("geometric_HS",hs2,50*R*R)
  upper("geometric_many_modes",.002*R*R,npos)
  # explicit rank-one negative mode interlacing in a small class matrix
  if R<=16:
    e=np.array(eig); vec=rng.normal(size=len(e))+1j*rng.normal(size=len(e))
    mat=np.outer(vec,vec.conj())-np.diag(e)
    ev=np.linalg.eigvalsh(mat)
    upper("rank_one_negative_count",sum(e>=.15)-1,sum(ev<=-.15+1.e-9))
    upper("negative_mass",trace-max(e),sum(np.maximum(-ev,0.)))
  rows.append({"R":R,"trace":float(trace),"HS2":float(hs2),"n_positive_geometric":len(eig),"n_geometric_above_point15":npos,"affine_sum_HS_22":float(sumHS)})
# Physical area means of a synthetic C1 chirp (one active torus direction).
grid=np.arange(4096)/4096
n=np.arange(1,257)
Q=np.cos(2*np.pi*grid[:,None]*n[None,:])@(n**(-2.2))
b=np.sin(2*np.pi*grid[:,None]*n[None,:])@(n**(-1.3))
means=[]
for R in [8,16,32,64,128]:
  ks=np.arange(-R,R+1); ks=ks[(abs(ks)>=R*.25)&(abs(ks)<=R*.9)]
  xi=ks/R
  Phi=np.exp(2j*np.pi*grid[:,None]*ks[None,:]-1j*np.pi*Q[:,None]*(xi[None,:]**2))
  mu=Phi.mean(axis=0); corr=(Phi*b[:,None]).mean(axis=0)*xi
  means.append({"R":R,"R_times_leading_mu_norm":float(R*np.linalg.norm(mu)),"first_correction_scaled_mean_norm":float(np.linalg.norm(corr))})
if means[-1]['R_times_leading_mu_norm']>=means[0]['R_times_leading_mu_norm'] or means[-1]['first_correction_scaled_mean_norm']>=means[0]['first_correction_scaled_mean_norm']: raise RuntimeError(means)
print(json.dumps({"checks":counts,"maxerr":maxerr,"affine_geometric":rows,"synthetic_C1_means":means},indent=2))
