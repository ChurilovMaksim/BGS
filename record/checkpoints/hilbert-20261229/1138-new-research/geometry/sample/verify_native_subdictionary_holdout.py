#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Assertions disabled')
from collections import Counter
import itertools,json
import numpy as np
rng=np.random.default_rng(351933)
c=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    c[s]+=1
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=r.diagonal();return q*(d/abs(d))
def f(U):
    n=len(U);return np.r_[1.,np.sqrt(2*n)*U.real.ravel(),np.sqrt(2*n)*U.imag.ravel()]
records=[]
for n in (2,3,5,8,11):
    L=1+2*n*n;M=2*L;X=np.array([f(haar(n)) for i in range(M)]).T
    G=np.linalg.inv(X@X.T/M); H=X.T@G@X/M
    ck(abs(np.trace(H)-L)<1e-10 and np.max(abs(H@H-H))<1e-10,"exact_hat_projection")
    records.append((n,round(float(np.max(abs(H.diagonal()-.5))),4),round(float(np.max(abs(H-np.diag(H.diagonal())))),4)))
    candidate=np.argsort(H.diagonal())
    for k in (1,2,min(4,n)):
        for mode in range(7):
            J=(candidate[-k:] if mode==0 else candidate[:k] if mode==1 else rng.choice(M,k,replace=False))
            T=rng.choice(np.setdiff1d(range(M),J),k,replace=False); A=X[:,J]
            drop=np.delete(X,J,axis=1); oracle=np.linalg.inv(drop@drop.T/M)
            P=H[np.ix_(J,J)]; W=np.linalg.inv(np.eye(k)-P)
            formula=G+(G@A)@W@(A.T@G)/M
            ck(np.linalg.norm(formula-oracle)<5e-10 and np.min(np.linalg.eigvalsh(W))>0,"adaptive_holdout_inverse")
            T0=H[np.ix_(T,T)];T1=H[np.ix_(T,J)]
            ck(np.linalg.norm(A.T@oracle@A/M-P@W)<1e-9 and
               np.linalg.norm(X[:,T].T@oracle@A/M-T1@W)<1e-9 and
               np.linalg.norm(X[:,T].T@oracle@X[:,T]/M-T0-T1@W@T1.T)<1e-9,"three_adaptive_cost_blocks")
            if k==1:
                b=np.linalg.solve(drop@drop.T/M,A[:,0]);v=float(A[:,0]@b/L)
                ck(abs(v-H[J[0],J[0]]*M/L/(1-H[J[0],J[0]]))<1e-9,"self_target_hidden_ratio")
    if n<=5:
        for i,j in itertools.combinations(range(M),2):
            A=X[:,[i,j]]; B=A.T@np.linalg.solve((X@X.T-A@A.T)/M,A)/M
            ck(abs(H[i,j]-B[0,1]/np.linalg.det(np.eye(2)+B))<1e-8,"exact_two_row_off_diagonal")
print(json.dumps({"checks":dict(sorted(c.items())),"finite_haar_examples":[list(a) for a in records],"status":"PASS"},sort_keys=True))
