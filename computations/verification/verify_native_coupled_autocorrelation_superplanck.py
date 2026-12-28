"""Finite constituent checks for TRACE-2061, not a proof of native asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product, permutations
from math import floor, pi, factorial
import numpy as np

def main():
    rng = np.random.default_rng(20261228)

    def haar(n):
        z = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
        q, r = np.linalg.qr(z)
        return q @ np.diag(np.diag(r)/np.abs(np.diag(r))).conj()

    def tensor(factors):
        result = np.ones((1,1), dtype=complex)
        for f in factors:
            result = np.kron(result, f)
        return result

    def basis(n,r):
        indices = list(product(range(n),repeat=2*r))
        selected = np.array([i for i,j in enumerate(indices) if (sum(j[:r])-sum(j[r:])) % n ==0])
        vectors = []
        for perm in permutations(range(r)):
            v = np.array([int(all(j[r+k] == j[perm[k]] for k in range(r))) for j in indices],dtype=complex)
            vectors.append(v[selected])
        p, _ = np.linalg.qr(np.array(vectors).T)
        return p, selected

    mixed_checks = 0
    max_linear = max_scaled_drift = 0.0
    for n,r in [(3,1),(3,2),(4,1),(4,2)]: # even N tests finite algebra only
        U = haar(n)
        H = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        H = H+H.conj().T
        H -= np.trace(H)/n*np.eye(n)
        H /= np.linalg.norm(H,2)
        vals, vecs = np.linalg.eigh(H)
        P, sel = basis(n,r)
        d = factorial(r)
        Q = np.eye(len(sel))-P@P.conj().T
        U0 = tensor([U]*r+[U.conj()]*r)[np.ix_(sel,sel)]
        assert len(sel) == n**(2*r-1)
        assert np.linalg.norm(U0@P-P) < 1e-12
        assert np.linalg.norm(P.conj().T@U0-P.conj().T) < 1e-12
        theta = np.linalg.norm(Q@U0@Q,2)
        assert theta < 1-1e-7, (n,r,theta)
        rho = (1+theta)/2
        s = (1-theta)/4
        # Finite Weyl twirl of traceless Hermitian H.
        Z = np.diag(np.exp(2j*pi*np.arange(n)/n))
        X = np.roll(np.eye(n),1,axis=0)
        twirl = sum(np.linalg.matrix_power(X,a) @ np.linalg.matrix_power(Z,b) @ H @ np.linalg.matrix_power(Z,b).conj().T @ np.linalg.matrix_power(X,a).conj().T for a,b in product(range(n),repeat=2))/n**2
        assert np.linalg.norm(twirl)<1e-13
        for mask in product((False,True),repeat=2*r):
            L = np.zeros((n**(2*r),n**(2*r)),dtype=complex)
            for k,changed in enumerate(mask):
                if changed:
                    fs=[np.eye(n)]*(2*r)
                    fs[k]=H if k<r else -H.conj()
                    L+=tensor(fs)
            PLP=P.conj().T@L[np.ix_(sel,sel)]@P
            max_linear=max(max_linear,np.linalg.norm(PLP,2))
            assert np.linalg.norm(PLP,2) < 1e-12
            for eps in (min(1e-3,s/(10*r)), min(1e-4,s/(100*r))):
                V=U@(vecs @ np.diag(np.exp(1j*eps*vals)) @ vecs.conj().T)
                fs=[(V if changed else U) if k<r else (V if changed else U).conj() for k,changed in enumerate(mask)]
                B=tensor(fs)[np.ix_(sel,sel)]
                drift=np.linalg.norm(P.conj().T@B@P-np.eye(d),2)
                assert drift <= (2*r*eps)**2/2 + 1e-12
                # Eigenvalues of a possibly highly nonnormal compressed transfer.
                ev=np.linalg.eigvals(B)
                near=ev[np.abs(ev-1)<s]
                far=ev[np.abs(ev-1)>=s]
                assert len(near)==d
                assert np.all(np.abs(far)<rho)
                eigdrift=np.max(np.abs(near-1))
                Cnorm=np.linalg.norm(Q@B@Q,2)
                schur=drift+np.linalg.norm(P.conj().T@B@Q,2)*np.linalg.norm(Q@B@P,2)/(1-s-Cnorm)
                assert eigdrift <= schur+1e-12
                max_scaled_drift=max(max_scaled_drift,eigdrift/eps**2)
                for m in (1,7,23):
                    assert abs(np.trace(np.linalg.matrix_power(B,m))-d) <= d*m*schur+len(far)*rho**m+1e-9
                mixed_checks+=1

    # Full actual array identities at small dimensions, with common marks,
    # including generic complex phases (not independent marginal experiments).
    parseval_checks=0
    for n,m in [(3,2),(3,3),(3,4),(4,2)]:
        U=haar(n)
        V=U@np.diag(np.exp(1j*.01*np.linspace(-1,1,n)))
        calendars=list(product(range(n),repeat=m))
        def amplitudes(B):
            return np.array([np.prod([B[g[j],g[(j+1)%m]] for j in range(m)]) for g in calendars])
        def marks(B):
            vals=[]
            for a in calendars:
                y=np.eye(n,dtype=complex)
                for t in a:
                    y=y@np.diag(np.exp(2j*pi*t*np.arange(n)/n))@B
                vals.append(np.trace(y))
            return np.array(vals)
        f,g=amplitudes(U),amplitudes(V)
        S,T=marks(U),marks(V)
        def autocorr(h):
            h=h.reshape((n,)*m)
            return np.array([np.sum(h*np.roll(h,tuple(-v for v in d),axis=tuple(range(m))).conj()) for d in calendars])
        C,D=autocorr(f),autocorr(g)
        assert abs(np.sum(np.abs(f-g)**2)-np.mean(np.abs(S-T)**2))<1e-12
        assert abs(np.sum(np.abs(C-D)**2)-np.mean((np.abs(S)**2-np.abs(T)**2)**2))<1e-12
        for slots in [(U,U.conj()),(U,V.conj()),(U,U,V.conj(),V.conj()),(U,V,U.conj(),V.conj())]:
            r=len(slots)//2
            _,sel=basis(n,r)
            K=tensor(slots)[np.ix_(sel,sel)]
            # identity (7), with the explicit common mark enumeration
            mon=np.ones(len(calendars),dtype=complex)
            for k,slot in enumerate(slots):
                if k<r: mon*=S if np.array_equal(slot,U) else T
                else: mon*=(S if np.array_equal(slot,U.conj()) else T).conj()
            assert abs(np.trace(np.linalg.matrix_power(K,m))-np.mean(mon))<1e-10
            parseval_checks+=1

    # Exact expectation under all independent neighbor choices, including
    # already-on-grid cases and adversarial nearly coincident phase tuples.
    rounding_checks=0
    for n,T in [(3,7),(4,11),(5,13),(6,17)]:
        for theta in [rng.uniform(0,2*pi,n),np.zeros(n),np.full(n,.00001),2*pi*np.arange(n)/T]:
            h=2*pi/T
            frac=theta/h-np.floor(theta/h)
            left=-h*frac;right=h*(1-frac)
            for m in range(1,8):
                expectation=0.0;mean=0j;delta_sum_sq=0.0
                for bits in product((0,1),repeat=n):
                    chosen=np.array(bits,dtype=bool)
                    prob=np.prod(np.where(chosen,frac,1-frac))
                    delta=np.where(chosen,right,left)
                    x=np.sum(np.exp(1j*m*theta)*(np.exp(1j*m*delta)-1))
                    mean+=prob*x
                    expectation+=prob*abs(x)**2
                    delta_sum_sq+=prob*np.sum(delta)**2
                var=expectation-abs(mean)**2
                assert abs(mean) <= n*m**2*h**2/2+1e-11
                assert var <= n*m**2*h**2+1e-11
                assert delta_sum_sq<=n*h**2+1e-11
                rounding_checks+=1

    # Canonical lower bound survives exact common rephase and tiny generic
    # individual offsets, for severely clustered as well as diffuse test angles.
    canonical_checks=0
    for n in [81,243,729,2187,6561]:
        T=floor(n**.75)
        for angles in [np.zeros(n),rng.uniform(0,2*pi,n),2*pi*np.arange(n)/n]:
            h=2*pi/T
            u=angles/h;frac=u-np.floor(u)
            rounded=h*(np.floor(u)+(rng.random(n)<frac))
            eta=rng.uniform(-n**-3,n**-3,n)
            centered=rounded+eta-np.mean(rounded+eta-angles)
            assert abs(np.sum(centered-angles)) <= 1e-9
            clocks=[m for m in range((11*n+7)//8,(13*n)//8+1) if m%T==0]
            if not clocks: continue
            total=0.0
            for m in clocks:
                x=np.sum(np.exp(1j*m*centered))
                w=16*max(0,1-4*abs(m/n-1.5))**2
                assert w>=4-1e-12
                assert abs(x)>=n*(1-m*n**-3)-1e-6
                total+=w*abs(x/n)**2
            assert total>=4*len(clocks)*(1-2/n**2)**2-1e-6
            canonical_checks+=1

    print(f'PASS mixed compression/eigenvalue controls={mixed_checks}, max first order={max_linear:.3g}, max scaled eigen drift={max_scaled_drift:.4g}')
    print(f'PASS complete shared-mark trace/Parseval controls={parseval_checks}; exhaustive independent rounding expectation controls={rounding_checks}; canonical recurrence controls={canonical_checks}')

if __name__ == "__main__":
    main()
