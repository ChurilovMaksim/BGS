#!/usr/bin/env python3
"""Rectangular affine Koopman and Gaussian orbit-block second-moment cutoff controls."""
import json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def equal(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),err)
    if not np.allclose(x,y,atol=tol,rtol=tol):raise RuntimeError((k,err))
def upper(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;maxerr[k]=max(maxerr.get(k,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol):raise RuntimeError((k,x,y))
S=((3,2),(4,3)); Si=((3,-2),(-4,3)); lam=3+2*np.sqrt(2)
def mv(A,k):return (A[0][0]*k[0]+A[0][1]*k[1],A[1][0]*k[0]+A[1][1]*k[1])
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for R1,R2 in [(4,8),(8,4),(8,8),(8,32),(32,8),(16,48),(48,16),(32,64),(64,32),(64,64)]:
  K=[(i,j) for i in range(-R2,R2+1) for j in range(-R2,R2+1)]
  A=((1,0),(0,1))
  for d in range(1,21):
    A=mm(S,A)
    num=sum(1 for k in K if max(map(abs,mv(A,k)))<=R1)
    upper("rectangular_affine_Koopman",num,40*(min(R1,R2)+R1*R2*lam**(-d)))
bare=.5+2*sum(1/math.sqrt(4+4.5*math.sinh(d*math.log(lam))**2) for d in range(1,100))
rows=[]
for R in [8,16,24,32,48]:
  bound=math.ceil(3*R)
  w={(i,j):math.exp(-math.pi*(i*i+j*j)/R**2) for i in range(-bound,bound+1) for j in range(-bound,bound+1) if i or j}
  rem=set(w); blocks=[]
  while rem:
    k=rem.pop(); group=[k]
    for A in [S,Si]:
      z=k
      for _ in range(32):
        z=mv(A,z)
        if z in rem:rem.remove(z);group.append(z)
    blocks.append(group)
  fullsq=sum(sum(w[k] for k in g)**2 for g in blocks)/R**2
  row={'R':R,'full_centered_second_normalized':fullsq,'bare_p2_limit':bare,'cutoff':[]}
  for delta,L0 in [(.5,1.3),(.25,1.7),(.1,2.0),(.05,2.5)]:
    cut=0.; dif=0.
    for group in blocks:
      vals=np.array([w[k] for k in group]); mask=np.array([delta*R<=math.hypot(*k)<=L0*R for k in group],float)
      total=vals.sum(); kept=(vals*mask).sum()
      cut+=kept**2; dif+=total**2-kept**2
      if len(group)<=8 and rng.random()<.002:
        v=np.sqrt(vals); u=v*mask
        equal("cutoff_rankone_HS_identity",np.linalg.norm(np.outer(v,v)-np.outer(u,u),'fro')**2,total**2-kept**2)
    row["cutoff"].append({'delta':delta,'L0':L0,'cut_second':cut/R**2,'normalized_HS_error':math.sqrt(max(dif,0))/R})
    upper("positive_HS_cutoff",cut/R**2,fullsq)
  rows.append(row)
if abs(rows[-1]['full_centered_second_normalized']-bare)>.005:raise RuntimeError(rows)
# finite ordered spectral interlacing square-negative bound
for n in range(2,18):
  for j in range(10):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); D=X@X.conj().T
    l=(rng.normal(size=n)+1j*rng.normal(size=n))*rng.uniform(.1,10)
    Rmat=np.outer(l,l.conj())-D; x=np.linalg.eigvalsh(D); y=np.maximum(0,-np.linalg.eigvalsh(Rmat))
    diff=np.sum(x*x)-np.sum(y*y)
    upper("negative_square_interlace_lower",0.,diff)
    upper("negative_square_interlace_upper",diff,x[-1]**2)
print(json.dumps({"checks":counts,"maxerr":maxerr,"affine_full_Gaussian":rows},indent=2))
