import json,numpy as np
rng=np.random.default_rng(20270102)
counts={};errors={}
def chk(k,e,tol=1e-10):
    counts[k]=counts.get(k,0)+1;errors[k]=max(errors.get(k,0),float(e));assert e<=tol,(k,e)
for n in [7,13,31]:
    for q in range(12):
        G=rng.normal(size=(n,n//2))+1j*rng.normal(size=(n,n//2));S=G@G.conj().T;S/=np.trace(S).real
        parts=np.array_split(rng.permutation(n),4);vals=rng.normal(size=n)
        norms=[np.linalg.norm(S[np.ix_(p,p)],'fro') for p in parts]
        for i,p in enumerate(parts):
            for j,r in enumerate(parts):
                chk('PSD_block',max(0,np.linalg.norm(S[np.ix_(p,r)],'fro')**2-norms[i]*norms[j]))
        A=np.diag(vals);var=np.trace(S@A@S@A).real
        bound=sum(np.max(abs(vals[p]))*norm for p,norm in zip(parts,norms))**2
        chk('centered_variance_bound',max(0,var-bound))
        # Exact commuting trace time-average (no long-time approximation)
        ang=rng.uniform(-np.pi,np.pi,n);U=np.diag(np.exp(1j*ang));F=np.diag(rng.normal(size=n))
        A0=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));d=q-6
        Up=np.linalg.matrix_power(U,d)
        Av=sum(np.linalg.matrix_power(U,k)@A0@np.linalg.matrix_power(U,-k) for k in range(8))/8
        chk('commuting_trace',abs(np.trace(F@Up@(A0-Av))))
        # Verify exact angular support count for Fubini with irrational origin by direct circle grid.
        t=rng.uniform(-np.pi,np.pi,n);theta=2*np.pi*np.arange(2048)/2048
        J=q%n;scale=.08;large=.4
        dist=lambda x: np.abs((x+np.pi)%(2*np.pi)-np.pi)
        mask=dist(t-t[J]+np.pi)<large
        for i in np.flatnonzero(mask):
            micro=dist(theta-t[i])<scale
            event=dist(t[J]-theta-np.pi)<large+scale+1e-5
            chk('enlarged_root_event',int(np.any(micro&~event)),0)
print(json.dumps({'counts':counts,'max_error':errors},sort_keys=True))
