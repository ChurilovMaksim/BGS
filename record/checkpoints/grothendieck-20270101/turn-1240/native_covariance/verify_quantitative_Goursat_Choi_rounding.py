"""Finite exact-structure controls for quantitative Goursat/Choi rounding (not a native gap test)."""
if not __debug__:
    raise RuntimeError("refuse optimized mode")
import numpy as np
import json
rng=np.random.default_rng(20270101)
stats={"basis":0,"tensor":0,"dilation":0,"choi":0,"polar":0,"outer_adverse":0,"pr":0}
mx={}

def record(kind, value):
    assert np.isfinite(value)
    stats[kind]+=1
    mx[kind]=max(mx.get(kind, 0),float(value))

def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    p=np.diag(r); return q*(p/abs(p))

def ON(n):
    z=[np.eye(n)]
    for i in range(n):
        for j in range(i):
            x=np.zeros((n,n),complex); x[i,j]=x[j,i]=np.sqrt(n/2)
            z.append(x)
            x=np.zeros((n,n),complex); x[i,j]=1j*np.sqrt(n/2); x[j,i]=-1j*np.sqrt(n/2)
            z.append(x)
    for k in range(1,n):
        x=np.zeros((n,n),complex)
        x[:k,:k]=np.eye(k)*np.sqrt(n/(k*(k+1)))
        x[k,k]=-k*np.sqrt(n/(k*(k+1)))
        z.append(x)
    return np.array(z)

def fnorm(x):
    return np.linalg.norm(x.ravel())

for n in [3,4,5,7,9]:
    N=n*n;d=N-1
    F=ON(n)
    flat=F.reshape(N,N)
    err=fnorm(flat@flat.conj().T/n-np.eye(N))
    assert err<1e-12;record("basis",err)
    prod=np.einsum("aij,bjk->abik",F,F,optimize=True)
    coef=np.einsum("abij,cij->abc",prod,F.conj(),optimize=True)/n
    bracket=(1j*(coef-coef.transpose(1,0,2)))[1:,1:,1:].real
    jordan=(coef+coef.transpose(1,0,2))[1:,1:,1:].real
    for X,target in [(bracket,2*N*d),(jordan,2*d*(N-4))]:
        er=abs(fnorm(X)**2-target)/target
        assert er<1e-12; record("tensor",er)
        Y=X/fnorm(X)
        for k in range(3):
            Z=np.moveaxis(Y,k,0).reshape(d,-1)
            er=fnorm(Z@Z.T-np.eye(d)/d)
            assert er<1e-12;record("tensor",er)
    # transpose adverse: bracket sign negative, Jordan unchanged
    trans=(np.einsum("aij,bij->ab",F[1:].transpose(0,2,1),F[1:].conj())/n).real
    bt=np.einsum("ia,jb,kc,abc->ijk",trans,trans,trans,bracket,optimize=True)
    st=np.einsum("ia,jb,kc,abc->ijk",trans,trans,trans,jordan,optimize=True)
    assert fnorm(bt+bracket)<1e-11 and fnorm(st-jordan)<1e-11
    record("outer_adverse",fnorm(bt-bracket)/fnorm(bracket))
    for k in range(4):
        T=rng.normal(size=(d,d))/np.sqrt(d)
        # add singular spikes that must be clipped; independent left/right
        T[:,0]*=10
        a=np.linalg.qr(rng.normal(size=(d,d)))[0]
        b=np.linalg.qr(rng.normal(size=(d,d)))[0]
        T1=a@T@b.T + .01*rng.normal(size=(d,d))
        def clip(R):
            u,s,v=np.linalg.svd(R,full_matrices=False)
            return (u*np.minimum(s,2))@v
        clipped=fnorm(clip(T1)-a@clip(T)@b.T)
        unclip=fnorm(T1-a@T@b.T)
        assert clipped<=unclip+1e-10
        record("dilation",clipped/unclip)
    # map L=conjugation by W composed with real h-rotation; near and far controls.
    for seed,theta in enumerate([0,.001,.02,.1,.25,.5,1.2]):
        W=unitary(n)
        WF=np.einsum("ij,ajk,kl->ail",W,F,W.conj().T,optimize=True)
        Q=np.eye(N); inds=rng.choice(np.arange(1,N),size=2,replace=False)
        Q[np.ix_(inds,inds)]=[[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]]
        G=np.einsum("ab,bij->aij",Q,WF)
        expected=np.einsum("abc,cij->abij",coef,G,optimize=True)
        actual=np.einsum("aij,bjk->abik",G,G,optimize=True)
        Dm=fnorm(expected-actual)**2/n**5
        # Choi blocks C_(ij)=L(E_ij)/n
        Lunits=np.einsum("aij,akl->ijkl",F.conj(),G,optimize=True)/n
        C=Lunits.transpose(0,2,1,3).reshape(N,N)/n
        er=max(abs(np.trace(C)-1),abs(fnorm(C)**2-1),fnorm(C-C.conj().T))
        assert er<1e-12; record("choi",er)
        idem=fnorm(C@C-C)**2
        assert idem<=Dm+1e-13
        record("choi",idem/max(Dm,1e-30))
        if Dm<1/64:
            lam,vec=np.linalg.eigh(C)
            v=vec[:,-1]; V=v.reshape(n,n).T*np.sqrt(n)
            rank1=fnorm(C-v[:,None]@v.conj()[None,:])**2
            assert rank1<=8*Dm+1e-13
            u,s,w=np.linalg.svd(V); polar=u@w
            rounded=np.einsum("ij,ajk,kl->ail",polar,F,polar.conj().T,optimize=True)
            out=fnorm(rounded-G)**2/n**3
            assert out<=32*Dm+1e-13
            record("polar",out/max(Dm,1e-30))
        # projective H/S normalized adjoint formula
        U,Z=unitary(n),unitary(n)
        AU=np.einsum("aij,bij->ab",F[1:].conj(),np.einsum("ij,bjk,kl->bil",U,F[1:],U.conj().T))/n
        AZ=np.einsum("aij,bij->ab",F[1:].conj(),np.einsum("ij,bjk,kl->bil",Z,F[1:],Z.conj().T))/n
        er=abs(fnorm(AU-AZ)**2/d - 2*N/d*(1-abs(np.trace(U.conj().T@Z)/n)**2))
        assert er<1e-12; record("pr",er)
print(json.dumps({"result":"PASS","counts":stats,"max_controls":mx},indent=2,sort_keys=True))
