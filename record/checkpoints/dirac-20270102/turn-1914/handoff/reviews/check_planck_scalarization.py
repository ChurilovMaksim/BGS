"""Finite algebra/norm checks only; no quantum asymptotic evidence claimed."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
rng=np.random.default_rng(20270102)
counts=[0,0,0]
def rand(n):
    return rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
for n in (3,5,8,11):
 for rep in range(13):
    unit=np.linalg.qr(rand(n))[0]; ev=np.exp(1j*rng.uniform(-np.pi,np.pi,n))
    # No assumed phase separation. Gram bound uses actual first K-1 correlations.
    g=rng.normal(size=n)+1j*rng.normal(size=n); g/=np.linalg.norm(g); h=unit[:,0]
    for k in (2,4,8):
     for t in (0,-21,73):
      X=g[:,None]*ev[:,None]**np.arange(t,t+k)
      bound=1+2*sum(abs(np.vdot(g,g*ev**r)) for r in range(1,k))
      assert np.vdot(h,X@X.conj().T@h).real<=bound+1e-10
      assert np.linalg.eigvalsh(X.conj().T@X)[-1]<=bound+1e-10
      counts[0]+=2
    b=rand(n); M=b@b.conj().T; lam,V=np.linalg.eigh(M); S=(V*np.sqrt(lam))@V.conj().T
    H=(unit*rng.uniform(-1,1,n))@unit.conj().T
    B=S@H@S; assert np.linalg.norm(B@h)**2 <= lam[-1]*np.vdot(h,M@h).real+1e-8; counts[1]+=1
    for m in (-13,17,31):
     q=np.mean(ev**m); idv=np.eye(n)/np.sqrt(n); U=(unit*(ev**m))@unit.conj().T/np.sqrt(n)
     for x,y in [(h,g),(g,h),(g,g)]:
      ov=lambda T: np.vdot(x,T@y)
      assert abs(ov(U-q*idv))**2<=2*abs(ov(U))**2+2*abs(q)**2*abs(ov(idv))**2+1e-12;counts[2]+=1
print({'gram_and_bessel':counts[0],'signed_loewner':counts[1],'centered_density':counts[2]})
