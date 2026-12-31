import numpy as np
rng=np.random.default_rng(20261231)
def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q
def hs(a):return np.linalg.norm(a,'fro')**2/a.shape[0]
ct=0
for n in [3,5,7,9,15]:
    Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    S=np.roll(np.eye(n,dtype=complex),1,axis=0)
    W=[np.linalg.matrix_power(S,a)@np.linalg.matrix_power(Z,b) for a in range(n) for b in range(n)]
    for rank in [1,n//2,n-1]:
        for _ in range(4):
            q=unitary(n)
            P=q[:,:rank]@q[:,:rank].conj().T
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            x=np.array([np.trace(w.conj().T@X)/n for w in W])
            m=np.array([np.trace(P@w@P@w.conj().T).real/n for w in W])
            lhs=np.mean([hs((w@P@w.conj().T)@X-X@(w@P@w.conj().T)) for w in W])
            rhs=2*np.dot(rank/n-m,abs(x)**2)
            assert abs(lhs-rhs)<1e-10*max(1,lhs), (n,rank,lhs,rhs)
            ct+=1
print("Weyl orbit identity cases",ct)
ct=0
for d in [3,8,13,25,40]:
    for r in range(1,d):
        V=unitary(d)
        R=unitary(d)
        V=R.conj().T@V@R
        q=V[r:,r:]
        u,s,v=np.linalg.svd(q,full_matrices=True)
        edit=np.zeros_like(V);edit[:r,:r]=np.eye(r);edit[r:,r:]=u@v
        T=np.zeros_like(V);T[:r,:r]=np.diag(np.arange(1,r+1))
        assert np.linalg.norm(edit.conj().T@edit-np.eye(d))<1e-10
        assert np.linalg.norm(T@edit-edit@T)<1e-10
        assert hs(edit-V)<=7*r/d+1e-12
        ct+=1
print("rank edit cases",ct)
