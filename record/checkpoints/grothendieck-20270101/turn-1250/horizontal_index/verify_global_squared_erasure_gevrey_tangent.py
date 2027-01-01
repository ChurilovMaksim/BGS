#!/usr/bin/env python3
"""Finite PSD, clipping, base-compression and covariance-good-space controls."""
import json,numpy as np
rng=np.random.default_rng(20270101); counts={}; residual={}
def ck(k,test,err=0.):
    counts[k]=counts.get(k,0)+1;residual[k]=max(residual.get(k,0.),float(err))
    if not test:raise ArithmeticError(f'{k}: {err}')
def herm(X):return (X+X.conj().T)/2
def pos(X):return np.linalg.eigvalsh(herm(X))[0]>=-2e-10
def root(X):a,V=np.linalg.eigh(herm(X));return (V*np.sqrt(np.maximum(a,0)))@V.conj().T
def fn(X):return np.linalg.norm(X,'fro')
def trace(X):return np.trace(X).real
def rand(d,m):return rng.normal(size=(d,m))+1j*rng.normal(size=(d,m))
def partial(A,d1,d2,trfirst=False):
    z=A.reshape(d1,d2,d1,d2)
    return np.einsum('ikil->kl',z) if trfirst else np.einsum('ikjk->ij',z)
for d in [3,5,8,12]:
  for _ in range(20):
    U=rand(d,d); A=U@U.conj().T; A/=trace(A)
    cap=float(np.linalg.eigvalsh(A)[-1]); B=root(A)
    E=herm(rand(d,d))*.02
    R=B+E; rho=R@R
    ck('PSD_square_order',pos(2*B@B+2*E@E-rho))
    excess=float(np.maximum(np.linalg.eigvalsh(rho)-2*cap,0).sum())
    ck('twice_cap_squared_excess',excess<=2*fn(E)**2+1e-10)
    # rectangle modulus of two purified states including arbitrary ancillary dimension
    X,Y=rand(d,2*d),rand(d,2*d)
    X/=fn(X);Y/=fn(Y)
    ck('rectangular_root',fn(root(X@X.conj().T)-root(Y@Y.conj().T))**2<=2*fn(X-Y)**2+1e-10)
for N in [3,4,6]:
 for _ in range(12):
    # Finite base Fourier rank K with global cap c; local diagonal cap Kc.
    D=N*N; K=3; d=K*D; Z=rand(d,5); S=Z@Z.conj().T;S/=trace(S);c=np.linalg.eigvalsh(S)[-1]
    for x in rng.random(8):
      evalm=np.kron(np.exp(2j*np.pi*np.arange(K)*x).reshape(1,-1), np.eye(D)); X=evalm@S@evalm.conj().T
      ck('base_eval_cap',pos(K*c*np.eye(D)-X))
    # Positive local density upper after arbitrary pure-vector decomposition.
    A,B=rand(D,2),rand(D,2); alpha=(A+B)@(A+B).conj().T
    ck('local_PSD_upper',pos(2*A@A.conj().T+2*B@B.conj().T-alpha))
    acap=np.linalg.eigvalsh(2*A@A.conj().T)[-1]; resid=2*trace(B@B.conj().T)
    ex=float(np.maximum(np.linalg.eigvalsh(alpha)-acap,0).sum());ck('local_clip_residual', ex<=resid+1e-10)
    # actual covariance good-space estimates with full second moment.
    Xs=np.array([herm(rand(N,N)) for k in range(5)]); Xs/=np.sqrt(np.mean([trace(X@X)/N for X in Xs]))
    Pv=np.eye(N);P=Pv[:,:1]@Pv[:,:1].conj().T;R=np.eye(N)-P
    S1=np.mean(Xs@Xs,axis=0); C=np.linalg.norm(S1,2)
    comp=np.array([R@X@R for X in Xs]); Diff=Xs-comp
    D2=np.mean(Diff@Diff,axis=0); PAP=np.mean([R@X@P@X@R for X in Xs],axis=0)
    ck('good_coordinate_order',pos(2*PAP+2*C*P-D2))
    ck('good_coordinate_norm_loss',trace(D2)/N<=4*C*trace(P)/N+1e-10)
    # Mixed trace moment and op bound of APA.
    ck('mixed_APA_op',pos(C*np.eye(N)-PAP));ck('mixed_APA_trace',trace(PAP)<=C*trace(P)+1e-10)
    rho=np.eye(N)/N; rho[0,0]*=.1;rho/=trace(rho)
    s=fn(root(rho)-np.eye(N)/np.sqrt(N))**2
    ck('linear_marginal_trace',trace(rho@D2)<=4*C*(trace(P)/N+2*np.sqrt(s))+1e-10)
print(json.dumps({'total':sum(counts.values()),'checks':counts,'max_residual':residual},indent=2,sort_keys=True))
