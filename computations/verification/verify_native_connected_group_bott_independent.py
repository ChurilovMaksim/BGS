"""Independent exact center arithmetic and finite compact normalizer tests for 12cf/1261."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math
import numpy as np
rng=np.random.default_rng(413245)

def expH(H,t):
    z,U=np.linalg.eigh(H);return (U*np.exp(1j*t*z))@U.conj().T

def su2gen(n):
    j=(n-1)/2;m=np.arange(n)-j;P=np.zeros((n,n),complex)
    for k in range(n-1):P[k+1,k]=math.sqrt((j-m[k])*(j+m[k]+1))
    return [(P+P.conj().T)/2,(P-P.conj().T)/(2j),np.diag(m)]

def logtiny(X):
    # Use normal-unitary spectral projectors via its Hermitian imaginary part on short arc.
    val,Q=np.linalg.eigh((X-X.conj().T)/(2j));return (Q*(1j*np.arcsin(val)))@Q.conj().T

# Actual integer spin irreducible SU(2) dimension 41, with center acting trivially.
spin=0
for n in [3,5,7,9,41]:
    J=su2gen(n);Q=np.stack([Z.reshape(-1) for Z in J],axis=1);I=np.eye(n)
    assert np.linalg.norm(expH(J[2],2*np.pi)-I)<1e-10
    for _ in range(25):
        x,y=rng.normal(size=(2,3));H=sum(a*b for a,b in zip(x,J))/n;K=sum(a*b for a,b in zip(y,J))/n
        U=expH(H,.13)*np.exp(1j*rng.uniform(-np.pi,np.pi));V=expH(K,.13)*np.exp(1j*rng.uniform(-np.pi,np.pi));C=U@V@U.conj().T@V.conj().T
        assert np.linalg.norm(C-I,2)<.5
        L=logtiny(C);coef=np.linalg.lstsq(Q,L.reshape(-1),rcond=None)[0];assert np.linalg.norm(Q@coef-L.reshape(-1))<2e-10
        assert abs(np.trace(L))<1e-10
        spin+=1

# Explicit pinning of the nontrivial outer automorphism on SU(3) adjoint representation.
# Orthonormal complex traceless basis, root matrices E12,E23,E13 included directly.
basis=[]
for j in range(3):
    for k in range(3):
        if j!=k:
            E=np.zeros((3,3),complex);E[j,k]=1;basis.append(E)
basis.append(np.diag([1,-1,0])/math.sqrt(2));basis.append(np.diag([1,1,-2])/math.sqrt(6));
B=np.stack([A.reshape(-1) for A in basis],axis=1).astype(complex);I=np.eye(8)
rep=lambda f: B.conj().T@np.stack([f(A).reshape(-1) for A in basis],axis=1)
E12=np.zeros((3,3),complex);E12[0,1]=1;E23=np.zeros((3,3),complex);E23[1,2]=1;E13=E12@E23
J=np.eye(3)[::-1];D=np.diag([1,-1,1]);R=D@J
# negative Lie automorphism corrected by scalar -1 to fix the highest-weight vector.
P=rep(lambda X:R@X.T@R.conj().T)
assert np.linalg.norm(P@P-I)<1e-14
assert np.linalg.norm(P@(B.conj().T@E13.reshape(-1))-(B.conj().T@E13.reshape(-1)))<1e-14
ad12=rep(lambda X:E12@X-X@E12);ad23=rep(lambda X:E23@X-X@E23)
assert np.linalg.norm(P@ad12@P.conj().T-ad23)<1e-14
assert np.linalg.norm(P@ad23@P.conj().T-ad12)<1e-14
outer=0
for p in [0,1]:
    for q in [0,1]:
        for _ in range(20):
            X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));Y=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));X=(X+X.conj().T)/2;Y=(Y+Y.conj().T)/2;X-=np.trace(X)/3*np.eye(3);Y-=np.trace(Y)/3*np.eye(3)
            u=expH(X,.001);v=expH(Y,.001)
            Ad=lambda g:rep(lambda X:g@X@g.conj().T)
            U=Ad(u)@(P if p else I);V=Ad(v)@(P if q else I);
            C=U@V@U.conj().T@V.conj().T
            # Compact outer automorphism acts on SU(3) by complex conjugate in this pinned chart.
            act=lambda g,s:R@g.conj()@R.conj().T if s else g
            def prod(x,y):
                g,p=x;h,q=y;return (g@act(h,p),p^q)
            def inv(x):
                g,p=x;return (act(g.conj().T,p),p)
            g,r=prod(prod(prod((u,p),(v,q)),inv((u,p))),inv((v,q)))
            assert not r and np.linalg.norm(C-Ad(g))<1e-12
            assert abs(np.trace(logtiny(C)))<1e-10
            outer+=1

# Exact 41-adic scalar-order arithmetic; lcm not product, and coprime negative control.
orders=0
for n in range(2,70):
    N=41**n
    for k in range(1,n):
        ds=[41**k,41**(n-k)];d=math.lcm(*ds);assert N%d==0 and N//d%41==0;orders+=1
    for center in [1,2,3,4]:assert math.gcd(N,center)==1;orders+=1
assert math.lcm(3,5)==15 # countercontrol for general dimensions
print('PASS independent irreducible spin-log/central checks',spin,'pinned disconnected SU(3) adjoint outer commutators',outer,'exact prime-power center order controls',orders)
print('Finite subgroup and arithmetic identities, not a proof of compact Lie classification or full balanced gap.')
