import json,numpy as np
rng=np.random.default_rng(42)
def check(b):
    if not b: raise RuntimeError('failed')
maxv=0.; cases=0; maxcut=0.;
for n in (5,13,39,65):
    # Partition into shells, including unequal low and high ranks.
    edges=np.unique(np.clip(np.array([0,1,3,7,15,31,n]),0,n)); blocks=[np.arange(a,b) for a,b in zip(edges[:-1],edges[1:])]
    for _ in range(10):
        X=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(2*np.sqrt(n)); A=X.conj().T@X
        scale=rng.uniform(0,1,size=n); D=A*scale[None,:]*scale[:,None]
        for p in (1,2,3,5,8):
            v=max(0,np.linalg.eigvalsh(D).min()); eig=np.maximum(np.linalg.eigvalsh(D),0)
            lhs=np.sum(eig**p)**(1/(2*p));rhs=0.
            for I in blocks:
                sub=np.maximum(np.linalg.eigvalsh(D[np.ix_(I,I)]),0)
                rhs+=np.sum(sub**p)**(1/(2*p))
            maxv=max(maxv,lhs-rhs);check(lhs<=rhs+1e-10)
            # Rank-one positive update cannot increase any negative magnitude.
            l=rng.normal(size=n)+1j*rng.normal(size=n); R=np.outer(l,l.conj())-D; neg=np.maximum(-np.linalg.eigvalsh(R),0)
            diff=np.sum(neg**p)-np.sum(eig**p);maxcut=max(maxcut,diff);check(diff<=1e-8)
            cases+=1
print(json.dumps(dict(cases=cases,max_shell_violation=maxv,max_negative_moment_violation=maxcut),sort_keys=True,indent=2))
