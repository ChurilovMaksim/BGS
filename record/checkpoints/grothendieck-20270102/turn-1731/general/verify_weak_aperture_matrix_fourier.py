#!/usr/bin/env python3
"""Independent finite identities and explicit QE cyclic controls. No assert."""
import json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}
maxerr={}
def check(label,a,b,atol=1.e-9,rtol=1.e-8):
    a,b=np.asarray(a),np.asarray(b)
    err=float(np.max(np.abs(a-b))) if a.size else 0.
    maxerr[label]=max(maxerr.get(label,0),err)
    counts[label]=counts.get(label,0)+1
    if not np.allclose(a,b,atol=atol,rtol=rtol): raise RuntimeError((label,err))
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))
def adj(x): return x.conj().T
def hs2(x): return np.trace(adj(x)@x).real
def data(U,C,s,soft=True):
    n=len(U); I=np.eye(n); c,V=np.linalg.eigh(C); r=c.sum()
    dv=np.exp(-s*c/r) if soft else 1-(1-np.exp(-s/r))*c
    D=(V*dv)@adj(V); B=(V*np.sqrt(np.maximum(0,1-dv*dv)))@adj(V)
    return D,B,D@U
def point(U,D,B,K,z):
    I=np.eye(len(U)); q=abs(z)**2; G=np.linalg.inv(I-z*K)
    W=D-z*B@U@G@B; E=I-adj(W)@W
    H=(1-q)*G@(I-K@adj(K))@adj(G)
    check("defect",E,(1-q)*B@adj(G)@G@B)
    check("physical_gram",H,(1-q)*G@B@B@adj(G))
    check("gram_spectrum",np.linalg.eigvalsh(E),np.linalg.eigvalsh(H))
    check("resolvent_identity",H,(1-q)/q*(G+adj(G)-I-(1-q)*G@adj(G)))
    check("determinant",abs(np.linalg.det(W))**2,np.linalg.det(I-H))
    if min(np.linalg.eigvalsh(E)) < -1e-8 or max(np.linalg.eigvalsh(H))>1+1e-8: raise RuntimeError("Schur violation")
    return E,H,W
for n in range(2,12):
  U=haar(n); I=np.eye(n); V=haar(n)
  for soft in [True,False]:
    C=(V*rng.uniform(.01,1,size=n))@adj(V)
    s=rng.uniform(.2,2); D,B,K=data(U,C,s,soft)
    UU=np.block([[K,B],[-B@U,D]])
    check("colligation",UU@adj(UU),np.eye(2*n))
    for j in range(5):
      z=rng.uniform(.1,.98)*np.exp(2j*np.pi*rng.random())
      point(U,D,B,K,z)
    q=.73; X=I.copy(); finite_loss=0.; series=0.
    for m in range(300):
      Y=X@K
      check("loss_telescope",hs2(X@B),hs2(X)-hs2(Y))
      finite_loss+=q**m*hs2(X@B)
      if m>0: series+=q**(m-1)*hs2(X)
      X=Y
    check("summed_loss",finite_loss,n-(1-q)*series)
  P=I[:,:n//2]@I[:n//2,:]; Q=I-P
  for s,t in [(0.8,1.3),(.2,2.1),(1.2,1.2)]:
    Ds,Bs,Ks=data(U,P,s); Dt,Bt,Kt=data(U,P,t)
    us=np.exp(-s/np.trace(P)); ut=np.exp(-t/np.trace(P)); c=1-us*ut
    A=(1-us*us)*(1-ut*ut)/c**2
    xs=[]; ys=[]; Xs=I.copy(); Xt=I.copy(); q=.82
    z=.85*np.exp(1j*.7)
    E,H,W=point(U,Ds,Bs,Ks,z)
    V=z*P@U@np.linalg.inv(I-z*Q@U)@P
    check("hard_mobius",P@W@P,(us*P-V)@np.linalg.inv(I-us*V))
    for m in range(201):
      xs.append(np.trace(Xs@adj(Xt)))
      Ws=-(1-us*us)*P@U@Xs@P; Wt=-(1-ut*ut)*P@U@Xt@P
      ys.append(np.trace(Ws@adj(Wt)))
      Xs=Xs@Ks; Xt=Xt@Kt
    xs=np.array(xs); ys=np.array(ys)
    check("mixed_second_difference",ys[:199],A*(xs[:199]-2*xs[1:200]+xs[2:201]))
    k=np.arange(1,200)
    check("mixed_laplace",np.sum(q**k*ys[:199]),A*(q*n-xs[1]+(q-2+1/q)*np.sum(q**k*xs[1:200])))
# Explicit diagonal-in-physical-space weighted cyclic shifts: exact QE, and
# exact radial survival can be evaluated without long matrix products.
rows=[]
for n in [30,60,120,240,480,960,1920,3840]:
  b=3; p=1; marks=np.tile([1.,0.,0.],n//b)
  s=1.2;t=.8;d=.9; r=marks.sum(); us=np.exp(-s/r);ut=np.exp(-t/r)
  Ds=1-(1-us)*marks; Dt=1-(1-ut)*marks
  cross=Ds*Dt; q=np.exp(-d/n)
  L=n; product=np.ones(n); vals=[float(n)]
  for m in range(1,b+1):
    product*=np.roll(cross,-m); vals.append(float(product.sum()))
  # X_{m+b}=e^{-(s+t)*b/n} X_m, exact periodic QE.
  cyc=math.exp(-(s+t)*b/n)
  S=sum(q**m*vals[m] for m in range(1,b+1))/(1-q**b*cyc)
  c=1-us*ut; A=(1-us*us)*(1-ut*ut)/c**2
  mixed=A*(q*n-vals[1]+(q-2+1/q)*S)
  check("cyclic_exact_X1",vals[1],n-c*r)
  check("cyclic_exact_Xb",vals[b],n*cyc)
  # diagonal s=t
  cross=Ds**2; product=np.ones(n); vals2=[float(n)]
  for m in range(1,b+1):
    product*=np.roll(cross,-m); vals2.append(float(product.sum()))
  S2=sum(q**(m-1)*vals2[m] for m in range(1,b+1))/(1-q**b*math.exp(-2*s*b/n))
  defect=(1-q)*(n-(1-q)*S2)
  rows.append({"N":n,"mixed":mixed,"mixed_limit":4*s*t/(d+s+t),"mean_defect":defect,"defect_limit":2*s*d/(2*s+d)})
if abs(rows[-1]['mixed']-rows[-1]['mixed_limit'])>.005 or abs(rows[-1]['mean_defect']-rows[-1]['defect_limit'])>.005: raise RuntimeError(rows)
print(json.dumps({"checks":counts,"maxerr":maxerr,"explicit_exact_QE":rows},indent=2))
