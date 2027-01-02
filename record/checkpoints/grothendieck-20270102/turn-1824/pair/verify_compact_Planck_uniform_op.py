import json, numpy as np
rng=np.random.default_rng(42)
def check(b):
    if not b: raise RuntimeError('failed')
maxrow=0.;maxtaper=0.;cases=0
for n in (3,7,13,21):
    for _ in range(10):
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        B=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(2*np.sqrt(n))
        powers=[np.linalg.matrix_power(U,j) for j in range(21)]
        for t in (0,1,3,7,13):
            S=sum(powers[:t+1]);J=S.conj().T@S/(t+1)
            row=sum(P@B@B.conj().T@P.conj().T for P in powers[:t+1])
            lhs=np.linalg.norm(B.conj().T@J@B,2);rhs=np.linalg.norm(row,2)
            maxrow=max(maxrow,lhs-rhs);check(lhs<=rhs+1e-10);cases+=1
        for D in (1,3,5,10):
            def J(t):
                S=sum(powers[:t+1]);return S.conj().T@S/(t+1)
            direct=np.eye(n,dtype=complex)
            for d in range(1,2*D):
                weight=1 if d<=D else 2-d/D;direct+=weight*(powers[d]+powers[d].conj().T)
            e=np.linalg.norm(2*J(2*D-1)-J(D-1)-direct);maxtaper=max(maxtaper,e);check(e<1e-10)
print(json.dumps(dict(row_cases=cases,taper_cases=160,max_row_violation=maxrow,max_taper_error=maxtaper),sort_keys=True,indent=2))
