if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, random
import numpy as np
base=Path(__file__).resolve().parents[2]
proofs={
'root_bott/native_complete_affine_intensity_rigidity_all_tower.md':'aaa56c0512e9bf8692a8a3a9122ad07aa6029cb372fb7aacac83e909842fa32c',
'stationarity/native_endogenous_gaussian_hamiltonian_polynomial_depth_tangent_diffusion.md':'6f2e45f73231a2f4eebdba8ac2a0998829e0267b2e1c41fe321a2d6ca2d23293'}
for src,sha in proofs.items():assert hashlib.sha256((base/src).read_bytes()).hexdigest()==sha
R=random.Random(652133);rng=np.random.default_rng(81531)
# Independent DS orbit classification: P=(I+J/n)/2 gives full hyperplane span.
# Directly evaluate the full orbit of column assignments instead of using author contrast formulas.
CA=orbits=0
for n in (2,3,4,5,6):
    P=[[F(i==j,2)+F(1,2*n) for j in range(n)] for i in range(n)]
    for i in range(72):
        u=[R.randrange(-2,3) for _ in range(n)];v=[R.randrange(-2,3) for _ in range(n)]
        C=[[u[x]+v[j] for j in range(n)] for x in range(n)] if i%2 else [[R.randrange(-2,3) for j in range(n)] for x in range(n)]
        contrast=all(C[x][j]-C[x][0]-C[0][j]+C[0][0]==0 for x,j in product(range(n),repeat=2))
        vals={sum(F(C[x][j])*P[x][s[j]] for x,j in product(range(n),repeat=2)) for s in permutations(range(n))}
        assert (len(vals)==1)==contrast
        CA+=1
        orbits+=int(np.math.factorial(n)) if hasattr(np,'math') else __import__('math').factorial(n)

# Direct finite spectral layer-cake with arbitrary degenerate density; compare exact
# Frobenius formula and actual intervals, then Hellinger bound and rank-weighted integration.
coarea=0;worst=0.
for n in (2,3,5,8,13,20):
    for _ in range(30):
        vals=rng.integers(0,8,size=n).astype(float);vals[0]+=1;vals/=sum(vals)
        X=np.diag(vals);sq=np.diag(np.sqrt(vals))
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        points=np.unique(np.r_[0,vals]);z=0.;mass=0.;ward=0.;T=rng.normal(size=(n,n));T=T.T@T
        for a,b in zip(points[:-1],points[1:]):
            P=np.diag((vals>(a+b)/2).astype(float));width=b-a
            z+=width*np.linalg.norm(U@P@U.conj().T-P,'fro')**2
            mass+=width*np.trace(P);ward+=width*np.trace(T@P)
        exact=np.sum(np.abs(vals[:,None]-vals[None,:])*abs(U)**2)
        assert abs(z-exact)<1e-10 and abs(mass-1)<1e-10 and abs(ward-np.trace(T@X))<1e-9
        hell=np.linalg.norm(U@sq@U.conj().T-sq,'fro');assert z<=2*hell+1e-10
        worst=max(worst,abs(z-exact));coarea+=1

# Lazy symmetric representation walk: full direct enumeration up to 5 letters.
walk=0;maxwalk=0.
for n in (2,3,4):
    for _ in range(10):
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        letters=[np.eye(n),U,U.conj().T,V,V.conj().T];prob=[.5,.125,.125,.125,.125]
        M=sum(p*A for p,A in zip(prob,letters));psi=rng.normal(size=n)+1j*rng.normal(size=n);psi/=np.linalg.norm(psi)
        assert np.min(np.linalg.eigvalsh(M))>-1e-12
        e=2*np.real(np.vdot(psi,(np.eye(n)-M)@psi))
        for depth in (1,2,4):
            z=0.
            for inds in product(range(5),repeat=depth):
                W=np.eye(n);p=1.
                for i in inds:W=W@letters[i];p*=prob[i]
                z+=p*np.linalg.norm((W.conj().T-np.eye(n))@psi)**2
            predicted=2*np.real(np.vdot(psi,(np.eye(n)-np.linalg.matrix_power(M,depth))@psi))
            assert abs(z-predicted)<1e-10 and z<=depth*e+1e-10
            maxwalk=max(maxwalk,abs(z-predicted));walk+=1

# Infinitesimal de-aliasing in genuine adjoint matrix space: H=B⊗I−I⊗B^T.
# Dense random projector plus exact spectral representation in eigenbasis of diagonal B.
comm=alias=0;maxcomm=0.
for n in (2,3,4,6):
    for _ in range(40):
        lam=rng.uniform(-.25,.25,size=n);mu=(lam[:,None]-lam[None,:]).ravel();H=np.diag(mu)
        Fm=np.linalg.qr(rng.normal(size=(n*n,n*n))+1j*rng.normal(size=(n*n,n*n)))[0]
        d=int(rng.integers(1,n*n));P=Fm[:,:d]@Fm[:,:d].conj().T
        for a in (.1,.3,1.):
            U=np.diag(np.exp(1j*a*mu));deriv=np.linalg.norm(H@P-P@H,'fro')**2
            move=np.linalg.norm(U@P@U.conj().T-P,'fro')**2
            e1=np.sum((mu[:,None]-mu[None,:])**2*abs(P)**2);e2=np.sum(abs(np.exp(1j*a*(mu[:,None]-mu[None,:]))-1)**2*abs(P)**2)
            assert abs(deriv-e1)<1e-10 and abs(move-e2)<1e-10 and move>=.9*a*a*deriv-1e-10
            assert abs(deriv-2*np.linalg.norm((np.eye(n*n)-P)@H@P,'fro')**2)<1e-10
            maxcomm=max(maxcomm,abs(move-e2),abs(deriv-e1));comm+=1
# Without the tail truncation, finite rotations can alias a genuinely nonzero derivative.
for a in (.01,.1,1.):
    H=np.diag([0,2*np.pi/a]);P=np.full((2,2),.5);U=np.diag(np.exp(1j*a*np.diag(H)))
    assert np.linalg.norm(U@P@U.conj().T-P)<1e-12 and np.linalg.norm(H@P-P@H)>1
    alias+=1
out=dict(proofs=proofs,affine_cases=CA,affine_full_orbit_evaluations=orbits,coarea_controls=coarea,coarea_max_error=worst,lazy_walk_controls=walk,lazy_walk_max_error=maxwalk,infinitesimal_controls=comm,infinitesimal_max_error=maxcomm,alias_adverse=alias,scope='independent finite controls; actual source Ward/monodromy assumptions and analytic asymptotic proof separate')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
