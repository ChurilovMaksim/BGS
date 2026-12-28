"""Independent numeric adversarial block-Krylov recovery check (not an asymptotic proof)."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import numpy as np
from scipy.optimize import linear_sum_assignment


def op(X):
    return np.linalg.norm(X,2)


def solve(G,N,r,d):
    get=lambda t:G[t] if t>=0 else G[-t].conj().T
    A=(N/r)*np.block([[get(t-s) for s in range(d+1)] for t in range(d+1)])
    E=(N/r)*np.block([[get(t+1-s) for s in range(d+1)] for t in range(d+1)])
    vals,X=np.linalg.eigh((A+A.conj().T)/2)
    assert vals[-N]>0
    Y=X[:,-N:]*vals[-N:]**(-.5)
    K=Y.conj().T@E@Y
    u,_,v=np.linalg.svd(K)
    return u@v,Y,A,E


def trial(N,r,d,seed):
    rng=np.random.default_rng(seed)
    q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
    th=2*np.pi*np.arange(N)/N
    th[:3]=0; th[-1]=1e-12; th[7:10]=th[7]
    lam=np.exp(1j*th)
    U=(q*lam)@q.conj().T
    V=(1j**rng.integers(0,4,(N,r)))/np.sqrt(N)
    W=np.sqrt(N/r)*V
    S=np.hstack([np.linalg.matrix_power(U.conj().T,t)@W for t in range(d+1)])
    G=[V.conj().T@np.linalg.matrix_power(U,t)@V for t in range(d+2)]
    U0,Y,A,E=solve(G,N,r,d)
    assert op(A-S.conj().T@S)<1e-10
    assert op(E-S.conj().T@U@S)<1e-10
    Q=S@Y
    assert op(Q.conj().T@Q-np.eye(N))<1e-11
    assert op(U0-Q.conj().T@U@Q)<1e-11
    low=np.linalg.eigvalsh(S@S.conj().T)[0]
    assert low>.01
    ratios=[]
    for eps in (1e-9,1e-6):
        Gno=[]
        for t,block in enumerate(G):
            Z=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))
            if t==0:
                Z=(Z+Z.conj().T)/2
            Gno.append(block+eps*Z/op(Z))
        Uhat,Y,_,_=solve(Gno,N,r,d)
        v,_,vh=np.linalg.svd(S@Y); P=v@vh
        delta=N/r*eps
        assert op(Uhat-P.conj().T@U@P)<50*delta
        dist=abs(np.linalg.eigvals(Uhat)[:,None]-lam)
        rows,cols=linear_sum_assignment(dist**2)
        err=max(dist[rows,cols]); ratios.append(err/delta)
        assert err<50*np.sqrt(N)*delta
    # The repeated triples force a rank defect with copied inputs for ANY time length.
    W1=np.repeat(W[:,:1],r,axis=1)
    Sbad=np.hstack([np.linalg.matrix_power(U.conj().T,t)@W1 for t in range(N)])
    assert np.linalg.matrix_rank(Sbad,tol=1e-9)<N
    print(f"PASS N={N}, r={r}, clocks={d+1}, full nonorthogonal signed Gram, repeats/seam, "
          f"smin²={low:.3f}, two matched error/delta ratios={ratios[0]:.3g},{ratios[1]:.3g}.")


if __name__=="__main__":
    for case in ((21,9,5,832),(27,11,6,218),(33,12,8,993)):
        trial(*case)
