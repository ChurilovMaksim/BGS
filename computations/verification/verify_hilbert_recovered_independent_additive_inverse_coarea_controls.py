#!/usr/bin/env python3
"""Independent finite tests for TRACE2670: exact normalized Hermitian basis,
pair coefficient Parseval, real tangent minmax and spectral coarea.
Not a proof of native Ward input, asymptotic rank or BGS.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, sys
import numpy as np
rng=np.random.default_rng(20270101)
def matrix_basis(n):
    v=[]
    for i in range(n):
        a=np.zeros((n,n),complex);a[i,i]=np.sqrt(n);v.append(a)
    for i in range(n):
        for j in range(i+1,n):
            a=np.zeros((n,n),complex);a[i,j]=a[j,i]=np.sqrt(n/2);v.append(a)
            a=np.zeros((n,n),complex);a[i,j]=-1j*np.sqrt(n/2);a[j,i]=1j*np.sqrt(n/2);v.append(a)
    return np.array(v)
def kron_slot(a,k,n):
    t=np.ones((1,1),complex)
    for j in range(4):t=np.kron(t,a if j==k else np.eye(n))
    return t
def marg(rho,keep,n):
    perm=keep+[i for i in range(4) if i not in keep]
    rr=rho.reshape((n,)*8).transpose(perm+[i+4 for i in perm])
    a=n**len(keep);b=n**(4-len(keep));return np.trace(rr.reshape(a,b,a,b),axis1=1,axis2=3)
def fro(u):return np.linalg.norm(u)
max_parseval=max_cov=max_coarea=max_entropy=0.0; tangent=coarea=0
for n in (2,3,4):
  b=matrix_basis(n);d=n*n;dim=n**4
  basis_gram=np.einsum('aij,bji->ab',b,b).real/n
  assert np.max(np.abs(basis_gram-np.eye(d)))<1e-12
  for test in range(8):
    r=min(dim,max(1,n+test))
    z=rng.normal(size=(dim,r))+1j*rng.normal(size=(dim,r))
    v=np.linalg.qr(z)[0];rho=v@v.conj().T/r
    ori=(-1,1,-1,1);cols=(1,0,1,0)
    A=np.array([[kron_slot(a.conj() if cols[i] else a,i,n) for a in b] for i in range(4)])
    pair_coeff=[]
    for i in range(4):
      for j in range(i+1,4):
        rr=marg(rho,[i,j],n)
        c=np.array([[np.trace(rr@np.kron(a.conj() if cols[i] else a,g.conj() if cols[j] else g)).real for g in b]for a in b])
        er=abs(fro(c)-n*fro(rr));max_parseval=max(er,max_parseval)
        assert er<2e-11
        pair_coeff.append(c)
    J=np.einsum('i,iajk->ajk',ori,A);T=(np.einsum('aij,bji->ab',(J@v@v.conj().T/r),J)).real
    diag=sum(np.einsum('aij,bji->ab',(A[i]@v@v.conj().T/r),A[i]).real for i in range(4))
    x=T-diag
    # T assembled from real signed cross bilinear forms plus diagonal.
    X=np.zeros_like(T); t=0
    for i in range(4):
      for j in range(i+1,4):
        X+=ori[i]*ori[j]*(pair_coeff[t]+pair_coeff[t].T);t+=1
    er=fro(X-x);max_cov=max(er,max_cov);assert er<1e-10
    assert np.min(np.linalg.eigvalsh((T+T.T)/2))>-1e-9
    # Exact same subspace exclusion argument, with observed bad ranks.
    rr=[marg(rho,[i],n) for i in range(4)]
    B=[np.linalg.eigh(q) for q in rr]
    bad=[Q[:,W<1/(2*n)] for W,Q in B]
    bd=sum(x.shape[1] for x in bad)
    bound=2*n*bd+np.count_nonzero(np.abs(np.linalg.eigvalsh((x+x.T)/2))>=.499999999)
    actual=np.count_nonzero(np.linalg.eigvalsh((T+T.T)/2)<=1.000000001)
    assert actual<=bound
    tangent+=1
for d in (3,7,16,30):
 for j in range(30):
    x=rng.random(d)**(1+j/8);x/=x.sum()
    U=np.linalg.qr(rng.normal(size=(d,d)))[0]
    gaps=np.abs(x[:,None]-x[None,:]);Z=U*U
    lhs=np.sum(gaps*Z)
    # Step coarea independent explicit integral over sorted distinct endpoints.
    pts=np.r_[0,np.unique(x)]
    ray=0.;mass=0.;leak=0.
    k=d//2;K=np.diag([1]*k+[0]*(d-k))
    for a,b in zip(pts[:-1],pts[1:]):
      P=np.diag((x>(a+b)/2).astype(float))
      ray+=(b-a)*fro(U@P@U.T-P)**2
      mass+=(b-a)*np.trace(P)
      leak+=(b-a)*np.trace((np.eye(d)-K)@P)
    sq=np.diag(np.sqrt(x));rhs=2*fro(U@sq@U.T-sq)
    max_coarea=max(max_coarea,abs(lhs-ray))
    assert abs(lhs-ray)<1e-12 and lhs<=rhs+1e-12 and abs(mass-1)<1e-12 and abs(leak-x[k:].sum())<1e-12
    X=np.diag(x);Xg=U@X@U.T;Y=(X+Xg)/2
    wy,Q=np.linalg.eigh(Y);logY=Q@np.diag(np.log(wy))@Q.T
    S=lambda ev:-np.sum(ev*np.log(ev))
    gain=S(wy)-S(x)
    rootY=Q@np.diag(np.sqrt(wy))@Q.T
    h=(fro(sq-rootY)**2+fro(U@sq@U.T-rootY)**2)/2
    max_entropy=max(max_entropy,h-gain)
    assert h<=gain+1e-12
    coarea+=1
print(json.dumps(dict(status='PASS',scope='finite independent normalized tangent, signed pair Parseval, rank minmax, coarea and entropy',tangent_cases=tangent,coarea_entropy_cases=coarea,max_pair_parseval_residual=max_parseval,max_cross_assembly_residual=max_cov,max_coarea_residual=max_coarea,max_entropy_violation=max_entropy,nonclaims='no native or asymptotic closure'),sort_keys=True,indent=2))
