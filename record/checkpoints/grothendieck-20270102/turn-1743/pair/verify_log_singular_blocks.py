import json, math
import numpy as np
from scipy.linalg import schur
rng=np.random.default_rng(20270102)
def check(b):
    if not b: raise RuntimeError('failed')
def unitary(n):
    q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q
def logs(A):
    return np.log(np.linalg.svd(A,compute_uv=False))
def cent(l): return l-l.mean()
maxtri=0.; maxenergy=0.; maxpow=0.; maxrad=0.; cases=0
for n in (3,7,15,28):
    for _ in range(10):
        U=unitary(n); W=unitary(n); c=rng.uniform(0.,1.,size=n); s=rng.uniform(.3,2.); r=sum(c)
        d=np.exp(-s*c/r) if _%2==0 else 1-(1-np.exp(-s/r))*c
        A=(W*d)@W.conj().T@U; rho=np.exp(np.log(d).mean()); T=int(rng.integers(1,6)); AT=np.linalg.matrix_power(A,T)
        R,V=schur(A,output='complex'); lam=np.diag(R); Z=np.diag(lam/np.abs(lam)); block=np.linalg.norm(cent(logs(AT))); one=np.linalg.norm(cent(logs(A)))
        for m in (1,T,2*T+1,31,67):
            k,q=divmod(m,T); Am=np.linalg.matrix_power(A,m); x=logs(Am); y=m*np.log(np.abs(lam)); z=m*np.log(rho)
            if np.min(np.exp(x))<1e-8: continue
            variance=sum((x-z)**2); energy=np.linalg.norm(np.linalg.matrix_power(R,m)-np.diag(lam**m),'fro')**2
            err=np.linalg.norm(cent(x))-(k*block+q*one); maxtri=max(maxtri,err); check(err<1e-8)
            e=energy-2*variance; maxenergy=max(maxenergy,e); check(e<1e-8)
            powerr=np.linalg.norm(Am-rho**m*np.linalg.matrix_power(U,m),'fro'); rhs=2*(powerr+math.sqrt(2)*np.linalg.norm(cent(x)))
            lhs=rho**m*np.linalg.norm(np.linalg.matrix_power(U,m)-V@np.linalg.matrix_power(Z,m)@V.conj().T,'fro'); maxpow=max(maxpow,lhs-rhs); check(lhs<=rhs+1e-8)
            maxrad=max(maxrad,np.linalg.norm(cent(y))-np.linalg.norm(cent(x))); check(np.linalg.norm(cent(y))<=np.linalg.norm(cent(x))+1e-8)
            cases+=1
# General majorization on independently oriented invertible matrices as well.
major=0
for n in (3,6,12):
    for _ in range(25):
        A=unitary(n)@np.diag(np.exp(rng.uniform(-2,2,n)))@unitary(n)
        B=unitary(n)@np.diag(np.exp(rng.uniform(-2,2,n)))@unitary(n)
        diff=np.cumsum(logs(A@B))-np.cumsum(logs(A)+logs(B)); check(np.max(diff)<1e-9); check(abs(diff[-1])<1e-9); major+=1
print(json.dumps(dict(contraction_power_cases=cases,majorization_cases=major,max_block_violation=maxtri,max_energy_violation=maxenergy,max_phase_triangle_violation=maxpow,max_radial_majorization_violation=maxrad),sort_keys=True,indent=2))
