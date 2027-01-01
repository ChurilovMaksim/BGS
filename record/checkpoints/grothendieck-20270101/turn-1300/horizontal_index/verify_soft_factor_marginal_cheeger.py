#!/usr/bin/env python3
"""Finite Choi-root, covariance entry cap, weighted-cut Cheeger controls."""
import itertools,json,numpy as np
rng=np.random.default_rng(20270101); C={}; R={}
def ck(k,x,r=0.):C[k]=C.get(k,0)+1;R[k]=max(R.get(k,0.),float(r));
# explicit errors independent of optimization
def check(k,x,r=0.):
    ck(k,x,r)
    if not x:raise ArithmeticError(f'{k}: {r}')
def close(k,x,y,tol=1e-10):
    e=np.linalg.norm(x-y);check(k,e<=tol*(1+np.linalg.norm(x)+np.linalg.norm(y)),e)
def basis(n):
    H=[]
    for i in range(n):
        for j in range(i+1,n):
            X=np.zeros((n,n),complex);X[i,j]=X[j,i]=np.sqrt(n/2);H.append(X)
            X=np.zeros((n,n),complex);X[i,j]=1j*np.sqrt(n/2);X[j,i]=-1j*np.sqrt(n/2);H.append(X)
    for k in range(1,n):H.append(np.diag([1]*k+[-k]+[0]*(n-k-1))*np.sqrt(n/(k*(k+1))))
    return np.array(H)
def root(X):l,V=np.linalg.eigh((X+X.conj().T)/2);return (V*np.sqrt(np.maximum(l,0)))@V.conj().T
def qr(n):z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(z)[0]
for a in [2,3,4,5,7]:
  H=basis(a);d=len(H)
  for trial in range(8):
    # Eigenbasis and soft weights.
    O=np.linalg.qr(rng.normal(size=(d,d)))[0];F=np.einsum('ij,ikl->jkl',O,H)
    l=rng.random(d)+.5;l/=sum(l);Q=(O*l)@O.T
    S1=np.einsum('j,jik,jkl->il',l,F,F);check('S1_trace',abs(np.trace(S1).real/a-1)<1e-11)
    U=qr(a);UF=U@F@U.conj().T; u=np.einsum('iuv,jvu->ij',H,U@H@U.conj().T).real/a
    RQ=u@Q@u.T;S2=U@S1@U.conj().T
    check('marginal_root',np.linalg.norm(root(S2/a)-root(S1/a))**2<=2*np.linalg.norm(root(RQ)-root(Q))**2+1e-10)
    # Rotate arbitrary eigenbasis for test Z.
    W=qr(a);A=W.conj().T@F@W; w=np.einsum('j,jik->ik',l,np.abs(A)**2); Srot=W.conj().T@S1@W
    close('row_sum',w.sum(axis=1),np.diag(Srot).real)
    check('entry_cap',w.max()<=a*max(l)+1e-10)
    close('symmetry',w,w.T)
    h=np.inf; rowmax=w.sum(axis=1).max()
    for s in range(1,a//2+1):
      for inds in itertools.combinations(range(a),s):
        mask=np.zeros(a,bool);mask[list(inds)]=True; b=w[np.ix_(mask,~mask)].sum();h=min(h,b/s)
        # Cross-cut covariance projection via actual normalized coefficient count
        Hcross=[]
        for i in np.flatnonzero(mask):
          for j in np.flatnonzero(~mask):
            E=np.zeros((a,a),complex);E[i,j]=E[j,i]=np.sqrt(a/2);Hcross.append(E)
            E=np.zeros((a,a),complex);E[i,j]=1j*np.sqrt(a/2);E[j,i]=-1j*np.sqrt(a/2);Hcross.append(E)
        X=np.array(Hcross); overlaps=np.einsum('iuv,jvu->ij',X,A).real/a
        close('cross_covariance_trace',b,a/2*np.sum(overlaps**2*l[None,:]))
        # small cut row-minus-entry lower
        pred=w.sum(axis=1).min()*s-(a*max(l))*s*s
        check('small_cut_lower',b>=pred-1e-10)
    L=np.diag(w.sum(axis=1))-w; gap=np.linalg.eigvalsh(L)[1]
    # sum w_ij differences² =2 f^T L f
    check('Cheeger_gap',2*gap>=h*h/rowmax-1e-10)
    z=rng.normal(size=a);z-=z.mean(); Y=W@np.diag(z)@W.conj().T
    e=np.einsum('j,j->',l,np.linalg.norm(F@Y-Y@F,axis=(1,2))**2)/a
    close('commutator_graph_energy',e,np.sum(w*(z[:,None]-z[None,:])**2)/a)
    check('all_Z_gap',e>=h*h/rowmax*np.mean(z*z)-1e-10)
print(json.dumps({'total':sum(C.values()),'checks':C,'max_residual':R},indent=2,sort_keys=True))
