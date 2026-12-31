"""Independent finite constituents: no claim to numerically prove the asymptotic spectral comparison."""
if not __debug__: raise RuntimeError("normal verification required")
import hashlib, pathlib, numpy as np, itertools, math,json
from fractions import Fraction as F
from scipy.linalg import expm
src=pathlib.Path(__file__).parent.parent/"signed_giant62/native_true_quenched_factorial_hierarchy_and_equal_order_transfer.md"
assert hashlib.sha256(src.read_bytes()).hexdigest()=="507dd9de4ebad3535800c2d45df4b8596f6a90e4164e99284133cffd72cd403f"
rng=np.random.default_rng(692351);counts={}
def C(tag,yes):
    if not yes:raise AssertionError(tag)
    counts[tag]=counts.get(tag,0)+1
def adj(x):return x.conj().T
def basis_alt(n,k):
    basis=[]
    for I in itertools.combinations(range(n),k):
        A=np.zeros((n,)*k)
        for q in itertools.permutations(range(k)):
            sign=(-1)**sum(q[i]>q[j] for i in range(k) for j in range(i+1,k))
            A[tuple(I[i] for i in q)]=sign/np.sqrt(math.factorial(k))
        basis.append(A.ravel())
    return np.array(basis).T
for n in (3,4,5):
    idx=[np.arange(n),np.arange(n)//2]
    su=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    ga=np.exp(-np.pi*np.minimum(np.arange(n),n-np.arange(n))**2/n);ga/=np.linalg.norm(ga)
    E=np.array([np.outer(z,z.conj())/n for a,b in itertools.product(range(n),repeat=2) for z in [np.roll(ga,a)*np.exp(2j*np.pi*b*np.arange(n)/n)]])
    noise=np.einsum("a,aij->ij",rng.normal(size=n*n),E);K=expm(.07j*noise)
    for phi in idx:
        U=(su*np.exp(1j*phi))@adj(su)
        for V in (U,K@U):
            ev=np.linalg.eigvals(V)
            for k in (1,2,3):
                zz=np.exp(-np.linspace(.05,.4,k)/n+1j*np.linspace(-.9,.7,k))
                RR=[np.linalg.inv(np.eye(n)-z*V) for z in zz];T=RR[0]
                for r in RR[1:]:T=np.kron(T,r)
                alt=basis_alt(n,k); coef=np.prod(1-abs(zz)**2)
                D=math.factorial(k)*coef*np.linalg.norm(T@alt)**2
                prob=(1-abs(zz)**2)[:,None]/abs(1-zz[:,None]*ev[None,:])**2
                exact=sum(math.prod(prob[i,j] for i,j in enumerate(per)) for per in itertools.permutations(range(n),k))
                C("true_distinct_label_exterior_unequal_resolvents",abs(D-exact)<=2e-10*exact)
                if k>1:
                    C("unrestricted_trace_adverse",np.prod(prob.sum(axis=1))>exact)
                    C("not_automatically_reducing_exterior",np.linalg.norm(T@alt-alt@(adj(alt)@T@alt))>1e-4)
# Common-origin hard count exact from label-bin rectangle intersections with arbitrary seam/lifts.
for n in range(3,10):
    pts=[F((3*j*j+2*j)% (5*n),5) for j in range(n)]
    for k in (1,2,3):
        wins=[(F(-1,4)+F(i,3),F(2,3)+F(i,3)) for i in range(k)]
        breaks=sorted({F(0),F(n)}|{(x-a)%n for a,b in wins for x in pts}|{(x-b)%n for a,b in wins for x in pts})
        def ishit(x,w,u):
            a,b=w;return (x-u-a)%n<b-a
        total=F()
        for a,b in zip(breaks,breaks[1:]):
            middle=(a+b)/2
            total+=(b-a)*sum(all(ishit(pts[j],wins[i],middle) for i,j in enumerate(per)) for per in itertools.permutations(range(n),k))
        separate=F()
        for per in itertools.permutations(range(n),k):
            seg=[[(max(F(0),pts[j]-wins[i][1]+q*n),min(F(n),pts[j]-wins[i][0]+q*n)) for q in (-1,0,1)] for i,j in enumerate(per)]
            for choice in itertools.product(*seg):separate+=max(F(),min(b for a,b in choice)-max(a for a,b in choice))
        C("single_common_origin_seam_hard_labels",total==separate)
# Direct same-Gaussian Wick check by independent tensor product cubature; noncommuting Hermitian matrices.
roots,weights=np.polynomial.hermite.hermgauss(3); roots*=np.sqrt(2);weights/=np.sqrt(np.pi)
for n in (2,3,5):
    for rep in range(4):
        A=rng.normal(size=(3,n,n))+1j*rng.normal(size=(3,n,n));A=(A+A.transpose(0,2,1).conj())/2
        B=rng.normal(size=(3,n,n))+1j*rng.normal(size=(3,n,n));f=rng.normal(size=n)+1j*rng.normal(size=n)
        Cij=np.array([[A[i]@B[j]@f for j in range(3)] for i in range(3)])
        wick=np.vdot(np.trace(Cij,axis1=0,axis2=1),np.trace(Cij,axis1=0,axis2=1)).real+np.vdot(Cij,Cij).real+np.vdot(Cij,Cij.swapaxes(0,1)).real
        quad=0.
        for p in itertools.product(range(3),repeat=3):
            x=roots[list(p)];w=np.prod(weights[list(p)]);y=np.einsum("i,j,ijk->k",x,x,Cij)
            quad+=w*np.vdot(y,y).real
        C("noncommuting_same_noise_mixed_Wick",abs(wick-quad)<1e-10*(1+wick))
        C("independent_noise_would_fail",abs(quad-np.vdot(Cij,Cij).real)>1e-6)
print(json.dumps({"checks":counts,"total":sum(counts.values()),"status":"PASS","seed":692351},indent=2,sort_keys=True))
