"""Finite two-arm contraction test. Synthetic matrices, not native. No pytest dependency."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np, json
from itertools import product
rng=np.random.default_rng(128413)
def g(n):
    z=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    return z/np.linalg.svd(z,compute_uv=False)[0]
def pT(a,n,d):
    return sum(a[i*d:(i+1)*d,i*d:(i+1)*d] for i in range(n))/n
def tr(a): return np.trace(a)/len(a)
def go():
    checks=comp=0;worst=0.
    for n,d in product([2,3,5],[1,2,4]):
        nd=n*d; ee=np.eye(d); u=g(n)[:,0];u/=np.linalg.norm(u)
        w=[np.roll(np.diag(np.exp(2j*np.pi*np.arange(n)*b/n)),a,axis=0) for a,b in product(range(n),repeat=2)]
        e=[np.kron(np.outer(q@u,(q@u).conj())/n,ee) for q in w]
        assert np.allclose(sum(e),np.eye(nd))
        l,r,l2,r2=[g(nd) for _ in range(4)]
        sy=[pT(l.conj().T@x@l,n,d) for x in e]
        tw=[pT(r@x@r.conj().T,n,d) for x in e]
        m=np.array([[tr(s@t).real for t in tw] for s in sy]);assert m.min()>=-1e-14 and m.max()<=d/n**4+1e-14
        prod=np.zeros_like(m)
        for k,yy in enumerate(w):
            U=l@np.kron(yy,ee)@r
            V=l2@np.kron(w[(k*2+1)%len(w)],ee)@r2
            x1=np.array([[tr(x@U@y@U.conj().T).real for y in e] for x in e])
            x2=np.array([[tr(x@V.conj().T@y@V).real for y in e] for x in e])
            sig=np.array([[tr(x@U@y@V) for y in e] for x in e])
            assert np.max(abs(sig)**2-x1*x2)<1e-13
            assert np.sum(abs(sig))<=1+1e-13
            for z in [x1,x2]:
                assert max(z.sum(axis=0).max(),z.sum(axis=1).max())<=n**(-2)+1e-13
            prod+=x1/len(w);checks+=n**4
        worst=max(worst,np.max(abs(prod-m)));assert np.allclose(prod,m)
        info=np.sum(m*np.log(m*n**4))-m.sum()+1
        assert info<=np.log(d)+1+1e-13
        for a in [.1,1,3]:
            B=m>m.mean()
            assert a*m[B].sum()<=info+np.expm1(a)*B.mean()+1e-13
        comp+=1
    print(json.dumps({"cells_checked":checks,"twirled_memory_configurations":comp,"worst_twirled_error":float(worst)}))
if __name__=="__main__":go()
