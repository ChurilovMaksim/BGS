#!/usr/bin/env python3
import json,sys
if not __debug__: raise RuntimeError('Assertions required')
import numpy as np
rng=np.random.default_rng(20270101)
def haar(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*np.diag(r)/abs(np.diag(r))
def P(v):return np.outer(v,v.conj())
def E(u,v):return np.outer(u,v.conj())
def R(u,v):return E(u,v)-np.vdot(v,u)*P(u)
def bracket(x,y):return x@y-y@x
def row(u,A):return P(u)@A@(np.eye(len(u))-P(u))
def norm2(x):return float(np.vdot(x,x).real)
def Jpsi(B,psi):
 # balanced four-leg action without allocating N^4-by-N^4 matrices
 val=np.zeros_like(psi,dtype=complex);n=psi.shape[0]
 for axis,mat in enumerate((B,B,-B.T,-B.T)):
  x=np.moveaxis(psi,axis,0).reshape(n,-1);y=(mat@x).reshape(psi.shape);val+=np.moveaxis(y,0,axis)
 return val
weights=sorted(set(x-y for x in (8,-1,-7,0) for y in (8,-1,-7,0)))
assert set((8,9,15))=={8-0,8-(-1),8-(-7)} and all((x!=8 and x-y in (8,9,15)) is False for x in (8,-1,-7,0) for y in (8,-1,-7,0))
out=[]
for n in (3,5,7):
 for nb in (2,4):
  stars=np.array([np.stack([Q[:,(i+j)%n] for j in range(3)]) for Q in (haar(n) for _ in range(nb)) for i in range(n)]);m=len(stars)
  ps=np.array([[P(x) for x in s] for s in stars]);P3=ps.sum(1);marg=np.mean(ps,axis=0);assert np.linalg.norm(marg-np.eye(n)[None]/n)<1e-12
  K=n/9*np.real(np.einsum('iab,jba->ij',P3,P3))/m;assert np.max(abs(K.sum(0)-1))<2e-12 and np.linalg.norm(K-K.T)<1e-12
  gap=1-np.linalg.eigvalsh(K)[-2];assert gap>1e-8
  psi=rng.normal(size=(n,)*4)+1j*rng.normal(size=(n,)*4);psi/=np.linalg.norm(psi)
  zeta=np.array([n*sum(norm2(Jpsi(E(stars[g,i],stars[g,j]),psi))+norm2(Jpsi(ps[g,i]-ps[g,j],psi)) for i in range(3) for j in range(3) if i!=j) for g in range(m)])
  A=np.zeros((m,m));initial=0.;ids=0.;polyerr=0.
  for g in range(m):
   for h in range(m):
    for i,u in enumerate(stars[g]):
     for j,a in enumerate(stars[h]):
      A[g,h]+=n*norm2(Jpsi(R(u,a),psi))
      for l,b in enumerate(stars[h]):
       if l==j:continue
       # eq 3 weighted energy and eq 5 identity
       initial+=norm2(Jpsi(row(u,np.sqrt(n)*E(a,b)),psi))/(m*m*9*2)
       ids=max(ids,float(np.linalg.norm(row(u,bracket(R(u,b),E(b,a)))-(1-abs(np.vdot(u,b))**2)*R(u,a)+np.vdot(a,u)*np.vdot(u,b)*R(u,b))))
       vv=stars[g,(i+1)%3]
       ids=max(ids,float(np.linalg.norm(row(vv,bracket(E(vv,u),R(u,a)))-R(vv,a)+np.vdot(a,u)*E(vv,u))))
    if g==h:
     u,v,w=stars[g];D=8*P(u)-P(v)-7*P(w);Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Y=np.zeros_like(Z)
     # Lagrange projectors on separated integer differences, apply recursively
     for target in (8,9,15):
      z=Z.copy()
      for x in weights:
       if x!=target:z=(bracket(D,z)-x*z)/(target-x)
      Y+=z
     polyerr=max(polyerr,float(np.linalg.norm(Y-row(u,Z))))
  assert polyerr<2e-7 and ids<1e-12
  for _ in range(500):
   g,h,k=rng.integers(m,size=3)
   u=stars[g,rng.integers(3)];v=stars[h,rng.integers(3)];w=stars[k,rng.integers(3)];c=np.vdot(v,u);d=np.vdot(w,v);r=np.vdot(w,u);a=abs(c)**2
   rhs=(1-a)*R(u,w)-((1-a)*d+(r-d*c)*np.vdot(u,v))*R(u,v)
   ids=max(ids,float(np.linalg.norm(row(u,bracket(R(u,v),R(v,w)))-rhs)))
   assert A[g,k] <= 1e5*(A[g,h]+A[h,k]+zeta[g])+1e-10
  assert ids<1e-12
  edge=float(np.sum(K*A)/m);uniform=float(np.mean(A));em=float(np.mean(zeta));assert initial<=1e5*em/n+1e-10 and edge<=1e5*em+1e-10
  # Check inaccessible diagonal correction is ≤s^2/N
  corr=np.mean([n*abs(np.vdot(w,u))**2*norm2(Jpsi(P(u),psi)) for u in stars[:,0] for w in stars[:,0]]);assert corr<=16/n+1e-10
  for step in (1,2,4,8):
   kp=np.linalg.matrix_power(K,step);l2=np.linalg.norm(kp-np.ones_like(K)/m);assert l2<=n*(1-gap)**step+1e-10
   ee=float(np.sum(kp*A)/m);assert abs(ee-uniform)<=9*16*n*l2+1e-8
  out.append(dict(N=n,bases=nb,gap=gap,max_identity_error=ids,row_polynomial_error=polyerr,initial_scaled_ratio=initial*n/em,edge_ratio=edge/em,correction=corr))
print(json.dumps({'status':'PASS','rows':out},indent=2))
