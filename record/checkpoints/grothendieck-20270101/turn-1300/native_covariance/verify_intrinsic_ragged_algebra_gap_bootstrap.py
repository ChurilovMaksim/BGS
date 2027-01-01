"""Finite dimension-free ragged energy, core and routing identities; not native extraction."""
if not __debug__: raise RuntimeError("refuse optimized mode")
import numpy as np
import json
rng=np.random.default_rng(20270101)
stats={"casimir":0,"cut":0,"offdiag":0,"missing":0,"layercake":0,"routing":0,"bad_rank":0,"modulus":0,"adverse":0}
mx={}
def record(k,v):
    assert np.isfinite(v)
    stats[k]+=1;mx[k]=max(mx.get(k,0),float(v))
def norm(x): return np.linalg.norm(x)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def herm(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return x+x.conj().T
def block_basis(ranks, centers=True):
    N=sum(ranks);out=[];P=[];k=0
    for r in ranks:
        z=np.zeros((N,N));z[k:k+r,k:k+r]=np.eye(r);P.append(z)
        if centers: out.append(z*np.sqrt(N/r))
        for i in range(k,k+r):
            for j in range(k,i):
                z=np.zeros((N,N),complex);z[i,j]=z[j,i]=np.sqrt(N/2);out.append(z)
                z=np.zeros((N,N),complex);z[i,j]=1j*np.sqrt(N/2);z[j,i]=-1j*np.sqrt(N/2);out.append(z)
        for t in range(1,r):
            z=np.zeros((N,N));z[k:k+t,k:k+t]=np.eye(t)*np.sqrt(N/(t*(t+1)));z[k+t,k+t]=-t*np.sqrt(N/(t*(t+1)));out.append(z)
        k+=r
    return np.array(out),P

for ranks in [[1,1,3],[2,4],[1,2,4],[3,3,5],[2,5,7],[1,1,1,1]]:
    N=sum(ranks)
    full,P=block_basis(ranks,True)
    sl,_=block_basis(ranks,False)
    F=full.reshape(len(full),N*N)
    er=norm(F@F.conj().T/N-np.eye(len(F)))
    assert er<1e-12;record("casimir",er)
    er=norm(np.sum(full@full,axis=0)-N*sum(r*p for r,p in zip(ranks,P)))
    assert er<1e-11;record("casimir",er)
    for i,ri in enumerate(ranks):
        for j,rj in enumerate(ranks):
            if j<i: continue
            if i==j:
                ind=np.flatnonzero(np.diag(P[i]))
                q=unitary(ri)
                s=max(1,ri//2)
                R=np.zeros((N,N),complex);R[np.ix_(ind,ind)]=q[:,:s]@q[:,:s].conj().T
            else:
                ii=np.flatnonzero(np.diag(P[i]));jj=np.flatnonzero(np.diag(P[j]))
                u,v=unitary(ri),unitary(rj);s=min(ri,rj)
                W=np.zeros((N,s),complex);W[ii,:]=u[:,:s]/np.sqrt(2);W[jj,:]=v[:,:s]/np.sqrt(2)
                R=W@W.conj().T
                aa,bb=np.trace(P[i]@R).real,np.trace(P[j]@R).real
                assert abs(aa-s/2)+abs(bb-s/2)<1e-12
            a=np.array([np.trace(p@R).real for p in P])
            exact=2*np.sum(np.array(ranks)*a-a*a)
            empirical=norm((full@R-R@full).ravel())**2/N
            assert abs(empirical-exact)<1e-10;record("cut",abs(empirical-exact))
            if i!=j and len(sl):
                emp=norm((sl@R-R@sl).ravel())**2/N
                expected=exact-s/(2*ri)-s/(2*rj)
                assert abs(emp-expected)<1e-10;record("offdiag",abs(emp-expected))
                if ri+rj>2: assert emp>=.1*(ri+rj)*s
                else: assert emp<1e-12;record("adverse",emp)
            if len(full)>1:
                D=len(full)
                v=rng.normal(size=(D,D));o=np.linalg.qr(v)[0]
                G=np.einsum("ab,bij->aij",o[:max(1,D//3)],full)
                m=sum(norm((p@G@p).ravel())**2/N for p in [P[i],P[j]] if True) if i!=j else norm((P[i]@G@P[i]).ravel())**2/N
                aerr=norm((G@R-R@G).ravel())**2/N
                assert aerr<=4*m+1e-12; record("missing",aerr/max(4*m,1e-30))
    # Layer-cake spectral energy with arbitrary symmetric positive weights, actual cut conductance
    for rep in range(5):
        d=N;w=rng.random((d,d));w=(w+w.T)/2
        z=rng.normal(size=d);med=np.median(z);f=np.maximum(z-med,0)
        order=np.argsort(f)[::-1];h=1e9
        for s in range(1,np.count_nonzero(f)+1):
            h=min(h,w[np.ix_(order[:s],order[s:])].sum()/s)
        rs=max(w.sum(axis=1))
        if np.any(f):
            lhs=np.sum(w*abs(f[:,None]**2-f[None,:]**2))/2
            assert lhs>=h*np.sum(f*f)-1e-12
            en=np.sum(w*(f[:,None]-f[None,:])**2)/2
            lb=h*h/(2*rs)*sum(f*f)
            assert en>=lb-1e-12;record("layercake",lb/en)
    # exact bad rank cost and Gini projection on arbitrary router
    U=unitary(N);R=np.array([U@p@U.conj().T for p in P]);b=np.array([[np.trace(p@r).real for p in P] for r in R])
    g1=1-(b*b/np.array(ranks)[None,:]).sum()/N
    E=sum((b[:,j,None,None]/ranks[j])*P[j][None,:,:] for j in range(len(P)))
    er=abs(norm((R-E).ravel())**2/N-g1)
    assert er<1e-12;record("routing",er)
    Pg=sum(P[1:]);bad=1-np.trace(Pg).real/N
    lost=norm((R-Pg@R@Pg).ravel())**2/N
    assert lost<=2*bad+1e-12;record("bad_rank",lost/(2*bad))
    # rectangular square-root modulus
    X=rng.normal(size=(N,N+3))+1j*rng.normal(size=(N,N+3));Y=X+.2*(rng.normal(size=X.shape)+1j*rng.normal(size=X.shape))
    def sq(S):
        s,v=np.linalg.eigh(S);return (v*np.sqrt(np.maximum(s,0)))@v.conj().T
    ratio=norm(sq(X@X.conj().T)-sq(Y@Y.conj().T))**2/(2*norm(X-Y)**2)
    assert ratio<=1+1e-12;record("modulus",ratio)
print(json.dumps({"result":"PASS","counts":stats,"max_controls":mx},indent=2,sort_keys=True))
