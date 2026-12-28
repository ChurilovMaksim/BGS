"""Independent finite sanity replays of the matrix order and circle bound."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np

def measure():
    rng=np.random.default_rng(20261228)
    def unit(n):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        q,r=np.linalg.qr(X)
        return q*(np.diag(r)/np.abs(np.diag(r))).conj()
    I=np.eye(2); n=9
    U=unit(n); E=unit(n)[:,:2]; B=unit(2); z=.71*np.exp(.37j)
    V=(np.eye(n)+E@(B-I)@E.conj().T)@U
    def compressed(W):
        return E.conj().T@np.linalg.solve(np.eye(n)-z*W.conj().T,E)
    G=compressed(U); GB=compressed(V); S=I-np.linalg.inv(G)
    direct=np.linalg.norm(np.linalg.inv(I-S@B.conj().T)-GB)
    reversed_error=np.linalg.norm(np.linalg.inv(I-B.conj().T@S)-GB)
    assert direct<1e-12 and reversed_error>.01
    print(f"2 noncommuting ports: correct matrix-order error {direct:.3g}, "
          f"reversed-order error {reversed_error:.3g}")
    # Deliberately nonflat weighted 3-atom measures, incl nearly atomic.
    T=2*np.pi*np.arange(32768)/32768
    points=np.array([.013,1.3,3.8]); weights=np.array([.95,.01,.04])
    bvec=np.geomspace(.01,100,47)
    for u in (.15,.65,.95,.992):
        v=(T[:,None]-points[None,:])
        denom=1+u*u-2*u*np.cos(v)
        p=((1-u*u)/denom)@weights;q=(2*u*np.sin(v)/denom)@weights
        l1=np.abs(p-1).mean()
        assert abs(p.mean()-1)<5e-11
        for b in bvec:
            assert b*(np.abs(q)>b).mean() < 8*l1+1e-10
    print("sampled (not theorem) circle weak bounds: 188 stress thresholds PASS")
if __name__=="__main__":
    measure()
