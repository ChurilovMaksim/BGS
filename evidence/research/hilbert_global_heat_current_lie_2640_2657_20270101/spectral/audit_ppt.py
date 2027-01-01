"""Independent seed, pure and mixed negative / positive transpose controls."""
if not __debug__:
    raise RuntimeError('Assertions required; reject -O and -OO')
import json
from collections import Counter
import numpy as np
rng=np.random.default_rng(746593)
c=Counter()
def rnd(m,n):
    return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def state(n,k):
    a=rnd(n,k); a=a@a.conj().T
    return a/a.trace().real
def ham(n):
    u=np.linalg.qr(rnd(n,n))[0]
    return (u*rng.uniform(size=n))@u.conj().T
def proj(n):
    u=np.linalg.qr(rnd(n,n))[0][:,:rng.integers(1,n)]
    return u@u.conj().T
def pt(a,n,b):
    return a.reshape(n,b,n,b).transpose(0,3,2,1).reshape(n*b,n*b)
def tr(a,b):
    return np.trace(a@b).real
def diff(a,b): return np.abs(np.linalg.eigvalsh(a-b)).sum()
def app(p,e): return np.kron(p,np.eye(len(e))-e)+np.kron(np.eye(len(p))-p,e)
for n in (2,3,4,5):
 for b in (2,3,4):
  for i in range(24):
    s=state(n*b,1+i%(n*b)); p,q=proj(n),proj(n); e,f=ham(b),ham(b)
    t=pt(s,n,b); nu=np.maximum(0,-np.linalg.eigvalsh(t)).sum(); K=p@q-q@p; J=e@f-f@e
    z2=tr(s,np.kron(K.conj().T@K,np.eye(b))); errors=tr(s,app(p,e)+app(q,f))
    # Test the adjointed anti-Hermitian sign flip with non-Hermitian T.
    T=rnd(n,n); jp=e.T@f.T-f.T@e.T
    assert np.allclose(jp,-J.T,atol=2e-13)
    A=np.kron(T@K,np.eye(b)); lhs=np.trace(t@(A+np.kron(T,jp))); rhs=np.trace(s@(A-np.kron(T,J)))
    assert abs(lhs-rhs)<2e-12; c['transpose_sign_tests']+=1
    theta=sum(np.kron(state(n,1+i%n),state(b,1+i%b)) for j in range(3))/3
    assert np.linalg.eigvalsh(pt(theta,n,b)).min()>-1e-12
    assert z2<=8*errors+20*diff(s,theta)+1e-12
    assert z2<=24*(errors+nu)+1e-12; c['mixed_PPT_distance_and_negativity']+=1
    if n==b:
        psi=np.eye(n).ravel()/np.sqrt(n); mb=np.outer(psi,psi)
        z2=tr(mb,np.kron(K.conj().T@K,np.eye(b))); ep=tr(mb,app(p,p.T)+app(q,q.T))
        assert abs(ep)<1e-11 and z2>1e-12
        assert np.isclose(np.maximum(0,-np.linalg.eigvalsh(pt(mb,n,b))).sum(),(n-1)/2)
        c['perfect_NPT_memories']+=1
print(json.dumps(dict(sorted(c.items())),sort_keys=True))
