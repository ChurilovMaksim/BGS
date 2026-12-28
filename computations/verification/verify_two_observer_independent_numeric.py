#!/usr/bin/env python3
"""Independent numerical raw-midpoint sanity check; not the density proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np


def verify(n,k,b):
    h=n//k; i2=pow(2,-1,n); i8=pow(8,-1,n)
    x=np.arange(n)
    def T(a,d):
        u=np.zeros((n,n),complex)
        u[x,(x+a)%n]=np.exp(2j*np.pi*((d*(x+i2*a))%n)/n)
        return u
    M=np.exp(-2j*np.pi*((i8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%n)/n)/np.sqrt(n)
    I=np.eye(n)
    # Construct raw polynomial by convolution (not the transformed formula).
    r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25}
    H0=(T(0,7)+T(0,-7))/2-.1*I
    for d,c in r.items():
        H0+=c*(.1*T(0,d)+.01*(T(0,d+1)-T(0,d-1))/(2j)+.005*((-.6-.8j)*T(1,d)+(-.6+.8j)*T(-1,d)))
    assert np.linalg.norm(H0-H0.conj().T)<1e-10
    P=M@T(0,b);D=T(0,h);B=P.conj().T@D@P;H=P.conj().T@H0@P
    def ad(U,F): return U@F@U.conj().T
    z=np.trace(D@B@D.conj().T@B.conj().T)/n
    assert abs(abs(z)-1)<1e-10
    J=ad(D,ad(B,H)-H)-(ad(B,H)-H)
    vals,vecs=np.linalg.eigh(H); s=1e-5
    Es=(vecs*np.exp(-1j*s*vals))@vecs.conj().T@B@(vecs*np.exp(1j*s*vals))@vecs.conj().T
    C=D@Es@D.conj().T@Es.conj().T
    err=np.linalg.norm((C/z-I)/(1j*s)-J)/max(np.linalg.norm(J),1e-20)
    assert err<2e-3,(n,k,b,err)
    # Project onto the four specified Weyl labels directly by trace moments.
    for a,d in [(1,0),(1,1),(-1,0),(-1,-1)]:
        u,v=3*a-4*d,-2*a+3*d
        W=T(u,v); c=np.trace(W.conj().T@J)/n
        assert abs(c)>1e-8,(n,k,b,a,d,c)
        # Every other nonzero Weyl coefficient in the same character fibre is absent.
        for aa in [-1,0,1]:
            for dd in range(-9,10):
                if (aa,dd)==(a,d) or (aa-a)%k or (dd-d)%k: continue
                if abs(dd-d)>=n and aa==a: continue
                V=T(3*aa-4*dd,-2*aa+3*dd)
                assert abs(np.trace(V.conj().T@J)/n)<1e-9,(n,k,b,aa,dd)
    print(n,k,b,'relative commutator-jet error',f'{err:.3g}')

if __name__=='__main__':
    for n,k,b in [(11,11,0),(33,11,1),(41,41,3),(121,11,7)]: verify(n,k,b)
    print('independent numerical raw Weyl check PASS (finite cases only)')
