import json,numpy as np
rng=np.random.default_rng(20270102)
counts={};errors={}
def chk(k,e,tol=1e-10):
    counts[k]=counts.get(k,0)+1;errors[k]=max(errors.get(k,0),float(e))
    assert e<=tol,(k,e,tol)
for n in [5,11,17,29]:
    r=n//2
    t=rng.uniform(-np.pi,np.pi,n)
    U={j:np.diag(np.exp(1j*j*t)) for j in range(-9,10)}
    G=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
    Q,_=np.linalg.qr(G);P=Q@Q.conj().T
    ds=np.arange(-3,4)
    coeff=(4-abs(ds))/16
    def E(th):return sum(c*np.exp(-1j*d*th)*U[d] for c,d in zip(coeff,ds))
    for om in [0,.5,np.pi]:
        H,Hupper=0.,0.
        for th in np.arange(64)*2*np.pi/64:
            M=E(th);S=M+.1*np.eye(n);B=E(th+om)-coeff[3]*np.eye(n);D=P@B@P
            H+=np.trace(M@D@M@D)/64;Hupper+=np.trace(M@D@S@D)/64
        chk('positive_majorant',max(0,(H-Hupper).real))
        hh=0j
        for d in ds:
            for e in ds:
                if d*e==0:continue
                for j in ds:
                    q=-d-e-j
                    if abs(q)>3:continue
                    gam=coeff[j+3]+(.1 if j==0 else 0)
                    hh+=coeff[q+3]*coeff[d+3]*coeff[e+3]*gam*np.exp(-1j*om*(d+e))*np.trace(U[q]@P@U[d]@P@U[j]@P@U[e]@P)
        chk('four_net',abs(Hupper-hh))
    for j in range(n):
        B=P@E(t[j])@P
        v=P[:,j];Qj=np.outer(v,v.conj())/np.vdot(v,v).real
        Pi=P-Qj
        mask=np.zeros(n);mask[(j+1)%n]=1;mask[(j+2)%n]=1
        M=np.diag(mask)
        error=np.linalg.norm(M@(Pi@B@Pi-B)@M,ord='nuc')
        bound=2*np.linalg.norm(M@v)/np.linalg.norm(v)*np.linalg.norm(B@v)/np.linalg.norm(v)+np.linalg.norm(B,2)*np.linalg.norm(M@v)**2/np.linalg.norm(v)**2
        chk('rank_one_removal',max(0,error-bound))
        chk('orthogonal',np.linalg.norm(Pi[:,j]))
        K=Pi@B@Pi
        chk('cov_trace',max(0,np.trace(B).real-np.trace(K).real-np.linalg.norm(B,2)))
print(json.dumps({'counts':counts,'max_error':errors},sort_keys=True))
