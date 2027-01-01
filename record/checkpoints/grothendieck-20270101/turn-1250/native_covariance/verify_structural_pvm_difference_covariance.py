"""Finite normalized-HS model tests, not native difference anti-concentration."""
if not __debug__: raise RuntimeError("refuse optimized mode")
import numpy as np
import json
rng=np.random.default_rng(20270101)
counts={"Q":0,"Schur":0,"pair":0,"parseval":0,"isotropic":0,"diagonal_adverse":0}
mx={}
def record(k,v):
    counts[k]+=1
    assert np.isfinite(v)
    mx[k]=max(mx.get(k,0),float(v))
for n in [3,5,7,9,13]:
    for L in [1,2,3]:
        # arbitrary ragged repeated cells
        y=rng.random((max(2,n//2),2))
        yc=y[np.arange(n)%len(y)]
        t=(yc[:,None,:]-yc[None,:,:]).reshape(n*n,2)
        A=[]
        for j in range(8):
            a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            a=a+a.conj().T
            A.append(a/np.linalg.norm(a)*np.sqrt(n))
        A=np.array(A);v=A.reshape(len(A),n*n)/np.sqrt(n)
        Q0=v.T@v.conj()/len(v);p=np.diag(Q0).real
        l=np.array([(i,j) for i in range(-L,L+1) for j in range(-L,L+1)])
        weight=np.exp(-np.sum(l*l,axis=1)/(L*L));weight/=weight.sum()
        phase=np.exp(2j*np.pi*(l@t.T))
        k=phase.T@(weight[:,None]*phase.conj())
        Q=k*Q0
        Qdirect=sum(w*((u[:,None]*Q0)*u.conj()[None,:]) for w,u in zip(weight,phase))
        er=max(np.linalg.norm(Q-Qdirect),abs(np.trace(Q)-1))
        assert er<1e-12;record("Q",er)
        bound=max(abs(k)@p)
        rr=np.linalg.eigvalsh(Q)[-1]/bound
        assert rr<=1+1e-12;record("Schur",rr)
        pure=np.linalg.norm(Q)**2
        upper=p@((abs(k)**2)@p)
        assert pure<=upper+1e-12;record("pair",pure/upper)
        # Exact G Fourier frame, operator energies, additive pair square
        M=4*L+1; jj=np.array([(i,j) for i in range(M) for j in range(M)])
        DF=np.exp(-2j*np.pi*(jj@l.T)/M)/M
        rotated=phase[:,None,:]*v[None,:,:]
        filt=np.einsum("jl,lad->jad",DF,weight[:,None,None]**.5*rotated)
        er=abs(np.linalg.norm(filt)**2-np.linalg.norm(v)**2)
        assert er<1e-10;record("parseval",er)
        v2=rotated.reshape(len(l)*len(v),n,n)*np.sqrt(n)
        ww=np.repeat(weight/len(v),len(v))
        C=sum(w*np.kron(x,x) for w,x in zip(ww,v2))
        assert abs(np.linalg.norm(C)**2-n*n*pure)<1e-10
        record("pair",abs(np.linalg.norm(C)**2-n*n*pure))
        # Isotropy error no dependence on individual op
        B=[]
        for j in range(n):
            x=np.zeros((n,n));x[j,j]=np.sqrt(n);B.append(x)
        B=np.array(B)
        def unitary():
            x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); return np.linalg.qr(x)[0]
        u,z=unitary(),unitary()
        delta=u@B@u.conj().T-z@B@z.conj().T
        ratio=np.sum(abs(delta)**2)/n**2/(4*np.linalg.norm(u-z)**2/n)
        assert ratio<=1+1e-12;record("isotropic",ratio)
        # diagonal adverse m is a unit atom at 0 despite exact isotropy
        diagQ=B.reshape(n,n*n).T@B.reshape(n,n*n)/n**2
        assert abs(np.trace(diagQ)-1)<1e-12 and np.linalg.norm(k*diagQ-diagQ)<1e-12
        record("diagonal_adverse",abs(np.linalg.norm(diagQ)**2-1/n))
print(json.dumps({"result":"PASS","counts":counts,"max_controls":mx},indent=2,sort_keys=True))
