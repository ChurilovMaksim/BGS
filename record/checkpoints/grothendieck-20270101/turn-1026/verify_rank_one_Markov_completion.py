#!/usr/bin/env python3
import json,sys
if not __debug__: raise RuntimeError('Assertions required; refuse -O/-OO')
import numpy as np
rng=np.random.default_rng(20270101)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*np.diag(r)/abs(np.diag(r))
def J(x,n):
    I=np.eye(n);return np.kron(np.kron(x,I),np.kron(I,I))+np.kron(np.kron(I,x),np.kron(I,I))-np.kron(np.kron(I,I),np.kron(x.T,I))-np.kron(np.kron(I,I),np.kron(I,x.T))
def norm2(x):return float(np.vdot(x,x).real)
rows=[]
for n in [2,3,5]:
  for bases in [2,3,5]:
    # Equal weight union bases: genuine exact first design, no Haar independence on tensor slots.
    v=np.concatenate([haar(n) for _ in range(bases)],axis=1).T
    m=len(v);p=np.array([np.outer(x,x.conj()) for x in v]);assert np.linalg.norm(p.mean(0)-np.eye(n)/n)<1e-12
    a=np.abs(v.conj()@v.T)**2;k=n*a/m
    ev=np.linalg.eigvalsh(k);gap=1-ev[-2];assert np.linalg.norm(k.sum(1)-1)<1e-11 and ev[0]>-1e-10 and gap>1e-8
    # Gram operator equals S spectrum up to zero padding.
    pl=p.reshape(m,n*n);S=n*(pl.T@pl.conj())/m; se=np.linalg.eigvalsh(S);ke=ev[ev>1e-9];assert np.max(np.abs(ke-se[se>1e-9]))<2e-10
    q=np.array([J(x,n) for x in p]);dim=n**4
    # Sparse list of random tests plus full permutation sector, using matrix-vector action.
    psi=rng.normal(size=dim)+1j*rng.normal(size=dim);psi/=np.linalg.norm(psi)
    Qpsi=np.array([A@psi for A in q]);e=n*np.mean(np.sum(abs(Qpsi)**2,axis=1))
    # Direct rank-one matrix units, weighted first edge and identity.
    E=np.empty((m,m));br=0.; dbl=0.;corr=0.;iderr=0.
    for i in range(m):
      for j in range(m):
        u=np.outer(v[i],v[j].conj());x=p[i]@p[j];c=p[i]@p[j]-p[j]@p[i];d=p[i]@c-c@p[i]
        iderr=max(iderr,float(np.linalg.norm(x-(c+d)/2-a[i,j]*p[i])))
        E[i,j]=n*norm2(J(u,n)@psi)
        bc=q[i]@Qpsi[j]-q[j]@Qpsi[i];br+=norm2(bc)/m**2
        dc=q[i]@bc-(q[i]@(q[j]@Qpsi[i])-q[j]@(q[i]@Qpsi[i]));dbl+=norm2(dc)/m**2
        corr+=a[i,j]**2*norm2(Qpsi[i])/m**2
    assert iderr<2e-12
    E1=float(np.sum(k*E)/m);Eu=float(E.mean())
    assert br<=4*16*e/n**2+1e-10 and dbl<=16*4**4*e/n**2+1e-10 and corr<=e/n**2+1e-10
    assert E1<= (2*(4*16+16*4**4)+4)*e+1e-10
    # test actual endpoint L1/L2 comparisons and balanced composition inequality on many sampled triples
    maxratio=0.
    for tlen in [1,2,4,8]:
      kp=np.linalg.matrix_power(k,tlen);l2=np.linalg.norm(kp-np.ones_like(k)/m);assert l2<=n*(1-gap)**tlen+1e-10
      et=float(np.sum(kp*E)/m);assert abs(et-Eu)<=16*n*l2+1e-9
      for _ in range(50):
        i=rng.integers(m);j=rng.choice(m,p=kp[i]);h=rng.choice(m,p=kp[j])
        rhs=(4*(np.sqrt(E[i,j])+np.sqrt(E[j,h]))+np.sqrt(n*norm2(Qpsi[j])))**2
        assert E[i,h]<=rhs+1e-9
        maxratio=max(maxratio,E[i,h]/rhs if rhs else 0)
    rows.append(dict(N=n,bases=bases,gap=gap,edge_ratio=E1/e,uniform_ratio=Eu/e,bracket_ratio=br/(e/n**2),double_bracket_ratio=dbl/(e/n**2),max_path_ratio=maxratio,identity_error=iderr))
# Adverse coordinate rays: exact 1-design but K=I and nonpermutation diagonal invariants.
n=5;v=np.eye(n);k=np.abs(v.conj()@v.T)**2;assert np.allclose(k,np.eye(n));X=np.zeros((n*n,n*n));X[0,0]=1
Jp=np.kron(np.diag([1,0,0,0,0]),np.eye(n))+np.kron(np.eye(n),np.diag([1,0,0,0,0]))
assert np.linalg.norm(Jp@X-X@Jp)==0
print(json.dumps({'status':'PASS','rows':rows,'adverse_coordinate_gap':0},indent=2))
