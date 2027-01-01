import numpy as np
import math,itertools,json
rng=np.random.default_rng(20270101)
out=[]
for n in [3,5,7]:
    n2=n*n
    # Orthogonal projection in two-copy matrix Hilbert space, indices (i,k;j,l).
    # Dephasing leaves pair diagonals; common shift orbits labeled by i+j.
    P=np.zeros((n2,n2))
    for i,j in itertools.product(range(n),repeat=2):
        for s in range(n): P[((i+s)%n)*n+(j-s)%n,i*n+j]=1/n
    S=np.zeros_like(P)
    for i,j in itertools.product(range(n),repeat=2): S[j*n+i,i*n+j]=1
    assert np.linalg.norm(P@P-P)<1e-12
    assert np.linalg.norm(P-P.T)<1e-12
    assert np.linalg.norm(S@P-P)<1e-12
    assert round(np.trace(P))==n
    z=np.ones(n2)/n
    P0=P-np.outer(z,z)
    assert abs(np.trace(S@P0)-(n-1))<1e-12
    for _ in range(12):
        x=rng.normal(size=n2)+1j*rng.normal(size=n2); x/=np.linalg.norm(x)
        y=rng.normal(size=n2)+1j*rng.normal(size=n2); y/=np.linalg.norm(y)
        q=float(np.abs(y)**2@P@np.abs(x)**2)
        assert q<=1/n+1e-13
        d=int(rng.integers(1,n))
        J=np.linalg.qr(rng.normal(size=(n2,d))+1j*rng.normal(size=(n2,d)))[0]
        K=np.linalg.qr(rng.normal(size=(n2,d))+1j*rng.normal(size=(n2,d)))[0]
        f=float((np.sum(abs(K)**2,axis=1)@P@np.sum(abs(J)**2,axis=1))/d)
        assert f<=d/n+1e-13
    A=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    Cs=[sum(abs(A[i,(i+s)%n])**2 for i in range(n)) for s in range(n)]
    assert abs(sum(Cs)-n)<1e-12
    # exact phase fourth moment from expansion
    E4=np.mean([2*c*c-sum(abs(A[i,(i+s)%n])**4 for i in range(n)) for s,c in enumerate(Cs)])
    assert E4<=2*n+1e-12
    # finite genuine gate list Frobenius floor by direct traces; arbitrary unrelated unitary marks
    L=13
    U=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for _ in range(L)]
    V=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for _ in range(L)]
    gu=np.array([[abs(np.trace(u.conj().T@v))**2 for v in U] for u in U]); gv=np.array([[abs(np.trace(u.conj().T@v))**2 for v in V] for u in V]); hs=np.mean((gu-1)*(gv-1)); floor=(n*n-1)**2/L-gu.mean()-gv.mean()
    assert hs>=floor-1e-12
    out.append(dict(N=n,signed_rank=int(round(np.trace(S@P0))),projective_gap_bound=1/math.sqrt(n),sample_4th=E4,finite_HS_squared=hs,floor=floor))
print(json.dumps(dict(status='PASS',cases=out),sort_keys=True,indent=2))
