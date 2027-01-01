"""Finite internal-factor normalization, cut and disparate cross bounds (not native rounding)."""
if not __debug__: raise RuntimeError("refuse optimized mode")
import numpy as np
import json
rng=np.random.default_rng(20270101)
stats={"basis":0,"cut":0,"offdiag":0,"missing":0,"multiplicity_split":0,"disparate":0,"dominant_scalar":0}
mx={}
def record(k,v):
    assert np.isfinite(v)
    stats[k]+=1;mx[k]=max(mx.get(k,0),float(v))
def norm(x): return np.linalg.norm(x)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def herm(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return x+x.conj().T
def ON(a):
    F=[np.eye(a)/np.sqrt(a)]
    for i in range(a):
        for j in range(i):
            z=np.zeros((a,a),complex);z[i,j]=z[j,i]=1/np.sqrt(2);F.append(z)
            z=np.zeros((a,a),complex);z[i,j]=1j/np.sqrt(2);z[j,i]=-1j/np.sqrt(2);F.append(z)
    for k in range(1,a):
        z=np.zeros((a,a));z[:k,:k]=np.eye(k)/np.sqrt(k*(k+1));z[k,k]=-k/np.sqrt(k*(k+1));F.append(z)
    return np.array(F)
for dims in [[(1,3),(3,2)],[(2,4),(5,1)],[(3,2),(4,3),(2,2)],[(1,1),(1,4)],[(2,2),(2,5),(5,3)]]:
    N=sum(a*b for a,b in dims);A=sum(a for a,b in dims)
    F=[];offsets=np.cumsum([0]+[a for a,b in dims]);phys=[]
    for i,(a,b) in enumerate(dims):
        for x in ON(a):
            f=np.zeros((A,A),complex);f[offsets[i]:offsets[i+1],offsets[i]:offsets[i+1]]=np.sqrt(N/b)*x;F.append(f)
            g=np.zeros((N,N),complex);off=sum(c*d for c,d in dims[:i]);g[off:off+a*b,off:off+a*b]=np.sqrt(N/b)*np.kron(x,np.eye(b));phys.append(g)
    F=np.array(F);phys=np.array(phys);D=len(F)
    q=phys.reshape(D,N*N)
    er=norm(q@q.conj().T/N-np.eye(D))
    assert er<1e-12;record("basis",er)
    for i,(a_i,b_i) in enumerate(dims):
        for j,(a_j,b_j) in enumerate(dims):
            if j<i: continue
            P=np.zeros((A,A),complex)
            inds_i=np.arange(offsets[i],offsets[i+1]);inds_j=np.arange(offsets[j],offsets[j+1])
            if i==j:
                s=max(1,a_i//2);W=np.zeros((A,s),complex);W[inds_i,:]=unitary(a_i)[:,:s]
            else:
                s=min(a_i,a_j);W=np.zeros((A,s),complex)
                W[inds_i,:]=unitary(a_i)[:,:s]/np.sqrt(2);W[inds_j,:]=unitary(a_j)[:,:s]/np.sqrt(2)
            P=W@W.conj().T
            t=[np.trace(P[offsets[k]:offsets[k+1],offsets[k]:offsets[k+1]]).real for k in range(len(dims))]
            expected=2*sum((a*r-r*r)/b for (a,b),r in zip(dims,t))
            value=norm((F@P-P@F).ravel())**2/N
            assert abs(value-expected)<1e-10;record("cut",abs(value-expected))
            center_idx=np.cumsum([0]+[a*a for a,b in dims[:-1]])
            if i!=j:
                val=norm((np.delete(F,center_idx,axis=0)@P-P@np.delete(F,center_idx,axis=0)).ravel())**2/N
                er=abs(val-(expected-s/(2*a_i*b_i)-s/(2*a_j*b_j)))
                assert er<1e-10;record("offdiag",er)
            o=np.linalg.qr(rng.normal(size=(D,D)))[0][:max(1,D//3)]
            G=np.einsum("ab,bij->aij",o,F)
            loss=norm((G@P-P@G).ravel())**2/N
            upper=0
            for k in set([i,j]):
                # m_k = b_k/N internal Frobenius sum
                upper+=4*norm(G[:,offsets[k]:offsets[k+1],offsets[k]:offsets[k+1]].ravel())**2/N
            assert loss<=upper+1e-12;record("missing",loss/max(upper,1e-30))
            C_i=herm(a_i);C_j=herm(a_j);X=rng.normal(size=(a_i*b_i,a_j*b_j))+1j*rng.normal(size=(a_i*b_i,a_j*b_j))
            direct=norm(np.kron(C_i,np.eye(b_i))@X-X@np.kron(C_j,np.eye(b_j)))**2
            tiles=X.reshape(a_i,b_i,a_j,b_j)
            separate=sum(norm(C_i@tiles[:,u,:,v]-tiles[:,u,:,v]@C_j)**2 for u in range(b_i) for v in range(b_j))
            er=abs(direct-separate)/max(direct,1)
            assert er<1e-12;record("multiplicity_split",er)
for a,b in [(1,13),(2,19),(3,31),(7,79)]:
    # independent random Hermitian normalized rows, controlled sample mean
    A=np.array([herm(a)/(2*np.sqrt(a)) for _ in range(50)])
    B=np.array([herm(b)/(2*np.sqrt(b)) for _ in range(50)])
    sigma=1+rng.random(a)
    X=np.zeros((a,b),complex);X[:,:a]=np.diag(sigma)
    sa=np.mean(A@A,axis=0);sb=np.mean(B@B,axis=0)
    row=max(np.linalg.eigvalsh(sa));entry=np.max(np.mean(abs(B)**2,axis=0))
    bound=np.sqrt(row*entry*a)*sum(sigma*sigma)
    cross=np.mean([np.trace(X.conj().T@x@X@y) for x,y in zip(A,B)])
    assert abs(cross)<=bound+1e-12;record("disparate",abs(cross)/bound)
for p in [.76,.83,.94]:
    c=np.sqrt((1-p)/p);c2=-p*c/(1-p)
    assert abs(p*c+(1-p)*c2)<1e-12 and abs(p*c*c+(1-p)*c2*c2-1)<1e-12
    record("dominant_scalar",abs(c*c-(1-p)/p))
print(json.dumps({"result":"PASS","counts":stats,"max_controls":mx},indent=2,sort_keys=True))
