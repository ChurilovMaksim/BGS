"""Finite conditional expectation and coboundary tests; no native asymptotic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError('assertions required')
import json
import numpy as np
from scipy.linalg import block_diag,expm,logm
rng=np.random.default_rng(41309)
out={'relative_cyclic_matrix_effects':0,'arbitrary_ambient_noncyclic_adverse':0,
     'actual_argument_first_order_both_slots':0,'relative_first_order_coboundary':0,
     'integer_charge_multiplicity':0,'conditional_positive_cauchy':0}
def adj(a):return a.conj().T
def op(a):return np.linalg.norm(a,2)
def herm(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (z+adj(z))/2
def unit(n,eps=.03):
    h=herm(n);return expm(1j*eps*h/op(h))
def cmt(a,b):return a@b@adj(a)@adj(b)
def E(x,ds,ts):
    y=np.zeros_like(x);i=0
    for d,t in zip(ds,ts):
        k=d*t;h=x[i:i+k,i:i+k].reshape(d,t,d,t)
        y[i:i+k,i:i+k]=np.kron(np.eye(d),np.einsum('ijik->jk',h)/d);i+=k
    return y
for ds,ts in [([2,3],[2,1]),([3,5],[1,2]),([2,4,3],[2,1,1]),([4,3],[1,3])]:
    n=sum(d*t for d,t in zip(ds,ts))
    for j in range(15):
        A=block_diag(*[np.kron(unit(d,.5),np.eye(t)) for d,t in zip(ds,ts)])
        B=block_diag(*[np.kron(unit(d,.02),np.eye(t)) for d,t in zip(ds,ts)])
        F=block_diag(*[np.kron(unit(d,.2),np.eye(t)) for d,t in zip(ds,ts)])
        X=herm(n);Y=herm(n)
        assert np.allclose(E(A@X,ds,ts),E(X@A,ds,ts))
        out['relative_cyclic_matrix_effects']+=1
        assert op(E(X@Y-Y@X,ds,ts))>1e-5
        out['arbitrary_ambient_noncyclic_adverse']+=1
        # Independently actual arguments not required to lie in the algebra.
        P=unit(n,1e-4);L=P-np.eye(n);C=cmt(A,B);old=logm(C)
        for side in [0,1]:
            if side==0:
                new=logm(cmt(P@A,B));linear=L-B@L@adj(B);G=B
            else:
                new=logm(cmt(A,P@B));linear=A@L@adj(A)-L;G=A
            # Remainder O(||L||² + ||C-I|| ||L|| + ||C-I||²).
            assert op(new-old-linear)<20*(op(L)**2+op(C-np.eye(n))*op(L))
            out['actual_argument_first_order_both_slots']+=1
            lhs=op(E(linear@F,ds,ts));bound=op(L)*op(F@G-G@F)
            assert lhs<=bound+1e-12
            out['relative_first_order_coboundary']+=1
        rho=E(herm(n)@herm(n),ds,ts) # replace by genuine positive density
        z=herm(n);rho=E(z@adj(z),ds,ts);rho/=np.trace(rho)
        P=herm(n);P=P@adj(P);P/=op(P)
        assert abs(np.trace(rho@E(X@P,ds,ts)))**2<=np.trace(rho@E(X@X,ds,ts)).real*np.trace(rho@E(P,ds,ts)).real+1e-10
        out['conditional_positive_cauchy']+=1
for d in range(5,25):
    ds=[d,d+1,2];ks=[1,-1,0];ts=[2,1,3]
    n=sum(r*s for r,s in zip(ds,ts))
    A=[];B=[]
    for r,s,k in zip(ds,ts,ks):
        a=np.roll(np.eye(r),1,axis=0);b=np.diag(np.exp(-2j*np.pi*k*np.arange(r)/r))
        A.append(np.kron(a,np.eye(s)));B.append(np.kron(b,np.eye(s)))
    Z=n/(2j*np.pi)*logm(cmt(block_diag(*A),block_diag(*B)))
    Ez=E(Z,ds,ts)
    expected=block_diag(*[np.eye(r*s)*n*k/r for r,s,k in zip(ds,ts,ks)])
    assert np.allclose(Ez,expected,atol=2e-10)
    assert abs(np.trace(Ez)/n-sum(s*k for s,k in zip(ts,ks)))<1e-10
    assert abs(sum(np.linalg.svd(Ez,compute_uv=False))/n-sum(s*abs(k) for s,k in zip(ts,ks)))<1e-10
    out['integer_charge_multiplicity']+=1
print(json.dumps({'scope':'finite generic block algebra identities and adverse noncyclic control','status':'PASS',**out},indent=2))
