"""Finite exact Stinespring/Schmidt/weighted-gap controls, no native rounding claim."""
if not __debug__:
    raise RuntimeError("refuse optimized mode")
import numpy as np, json
from pathlib import Path
rng=np.random.default_rng(815)
def adj(a):return a.conj().T
def tr(a):return np.trace(a)/len(a)
def hs2(a):return float(np.linalg.norm(a,'fro')**2/len(a))
def comm(a,b):return a@b-b@a
def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q
def expi(x,s):
    l,u=np.linalg.eigh(x);return (u*np.exp(1j*s*l)[None,:])@adj(u)
def random_herm(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));x=(x+adj(x))/2;x-=tr(x)*np.eye(n)
    return x/np.sqrt(hs2(x))
def gap(X,w):
    n=len(X[0]);I=np.eye(n);L=np.zeros((n*n,n*n),complex)
    for x,p in zip(X,w):
        d=np.kron(I,x)-np.kron(x.T,I)
        L+=p*adj(d)@d
    ev=np.linalg.eigvalsh(L)
    return max(0.,float(ev[1]))
def polar(x):
    l,s,r=np.linalg.svd(x);return l@r
def calc(a,b,U,X,w):
    p,q,r=np.linalg.svd(U.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b),full_matrices=False)
    s=q/np.sqrt(a*b)
    As=[p[:,i].reshape(a,a)*np.sqrt(a) for i in range(len(s))]
    Bs=[r[i].reshape(b,b)*np.sqrt(b) for i in range(len(s))]
    Ks=[si*A for si,A in zip(s,As)]
    unital=np.linalg.norm(sum(K@adj(K) for K in Ks)-np.eye(a))
    tp=np.linalg.norm(sum(adj(K)@K for K in Ks)-np.eye(a))
    stinespring_err=0.;comm_id=0.;totalL=0.;weighted_comm=0.
    for x,wi in zip(X,w):
        T=sum(K@x@adj(K) for K in Ks)
        leak=hs2(U@np.kron(x,np.eye(b))@adj(U)-np.kron(T,np.eye(b)))
        E=[K@x-T@K for K in Ks]
        es=sum(hs2(e) for e in E)
        stinespring_err=max(stinespring_err,abs(es-leak))
        totalL+=wi*leak
        weighted_comm+=wi*sum(hs2(comm(x,adj(Ki)@Kj)) for Ki in Ks for Kj in Ks)
        for i,Ki in enumerate(Ks):
            for j,Kj in enumerate(Ks):
                comm_id=max(comm_id,np.linalg.norm(comm(x,adj(Ki)@Kj)-adj(E[i])@Kj+adj(Ki)@E[j]))
    left=sum(hs2(adj(Ki)@Kj-tr(adj(Ki)@Kj)*np.eye(a)) for Ki in Ks for Kj in Ks)
    purity=float(1-np.sum(s**4));kap=gap(X,w)
    product=np.kron(polar(As[0]),polar(Bs[0]))
    dist=np.sqrt(hs2(U-product))
    assert max(unital,tp,stinespring_err,comm_id,abs(left-purity))<1e-10
    assert weighted_comm<=4*totalL+1e-11
    if kap>1e-10:
        assert purity<=4*totalL/kap+1e-11
        assert dist<=4*np.sqrt(totalL/kap)+1e-11
    return dict(a=a,b=b,kappa=kap,leakage=totalL,schmidt_impurity=purity,polar_distance=dist,
      Stinespring_error=stinespring_err,commutator_identity_error=comm_id,unital_error=unital,tp_error=tp)
cases=[]
for a,b in [(2,3),(3,2),(4,5)]:
    X=[random_herm(a) for i in range(3*a)]
    w=rng.random(len(X));w/=sum(w)
    P=np.kron(unitary(a),unitary(b));H=random_herm(a*b)
    for t in (0.001,.05,.6):
        cases.append(calc(a,b,expi(H,t)@P,X,w))
sx=np.array([[0,1],[1,0]],complex);sz=np.diag([1.,-1.]);w=[.5,.5]
# Deficient covariance rank 2 in su(2), positive commutator gap.
U=np.diag([1.,1.,1.,-1.]);rank_deficient=calc(2,2,U,[sx,sz],w)
assert rank_deficient['kappa']>1e-10
# Adverse: diagonal covariance commutes with controlled entangling unitary, gap zero.
adverse=calc(2,2,U,[sz],[1.])
assert adverse['kappa']<1e-10 and adverse['leakage']<1e-12 and adverse['schmidt_impurity']>.49
out={'scope':'Finite algebra and adverse controls only','cases':cases,'rank_deficient_positive_gap':rank_deficient,'adverse_zero_gap':adverse,'status':'PASS'}
Path(__file__).with_name('weighted_matrix_factor_normalizer_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','cases':len(cases),'rank_deficient':rank_deficient,'adverse':adverse},indent=2))
