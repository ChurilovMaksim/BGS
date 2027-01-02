#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, numpy as np
from itertools import combinations
from fractions import Fraction as F
rng=np.random.default_rng(4137)
def native(N):
    p=np.arange(N);x=p/N;h=pow(2,-1,N);ang=(-3-4j)/5
    rr=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
    d=np.cos(14*np.pi*x)+rr(x)*(.1+.01*np.sin(2*np.pi*x))-.1
    A=np.diag(d.astype(complex));a=rr(((p+h)%N)/N)*ang/200
    for k in range(N):A[k,(k+1)%N]+=a[k];A[(k+1)%N,k]+=a[k].conjugate()
    u=p[:,None];v=p[None,:];M=np.exp(-2j*np.pi*((3*u*u-2*u*v+3*v*v)*pow(8,-1,N)%N)/N)/np.sqrt(N)
    assert np.linalg.norm(M.conj().T@M-np.eye(N))<1e-10
    return A,M

def orthonormal_eig(U):
    # all chosen test times have numerically separated eigenphases
    z,V=np.linalg.eig(U);V/=np.linalg.norm(V,axis=0);assert np.linalg.norm(V.conj().T@V-np.eye(len(z)))<1e-7
    return z,V

checks=flags=clocks=subset=0;worst=0.0;minrank=1.;flag_min=1.;bad=0
for N in (3,5,9,11,15,17,25,31,41):
    A,M=native(N);a,R=np.linalg.eigh(A);a=a[::-1];R=R[:,::-1];E=np.zeros((N,N),complex);vs=[]
    for j in range(1,N+1):
        Q=R[:,:j];B=Q.conj().T@M@Q
        P=Q@np.linalg.solve(B,Q.conj().T@M)
        assert np.linalg.norm(P@P-P)<1e-6 # oblique projector, not orthogonal
        vs.append(np.diag(P-E));E=P;flags+=1
    Vflag=np.stack(vs,axis=1);assert np.linalg.norm(Vflag.sum(axis=1)-1)<1e-7
    s=np.linalg.svd(Vflag,compute_uv=False);flag_min=min(flag_min,float(s[-1])); assert s[-1]>1e-10
    # moderate, nonzero algebraic test times (no representation as actual literal tau).
    for t in (.7,1.3,3.2):
        U=(R*np.exp(1j*t*a))@R.conj().T@M
        z,Q=orthonormal_eig(U);P=np.abs(Q)**2
        assert np.max(abs(P.sum(axis=0)-1))<1e-7 and np.max(abs(P.sum(axis=1)-1))<1e-7
        sv=np.linalg.svd(P,compute_uv=False);minrank=min(minrank,float(sv[-1]));assert sv[-1]>1e-9
        for mlist in (list(range(N)),list(range(-N//2,-N//2+N)),sorted(rng.choice(np.arange(-2*N,2*N),size=N,replace=False).tolist())):
            D=np.stack([np.diag(np.linalg.matrix_power(U,m)) for m in mlist],axis=1)
            X=P@(z[:,None]**np.array(mlist)[None,:]);err=float(np.max(abs(D-X)));worst=max(worst,err);assert err<1e-7
            clocks+=1
        for b in (1,max(1,N//2),N):
            I=sorted(rng.choice(N,size=b,replace=False));B=P[I,:];assert np.linalg.matrix_rank(B,tol=1e-10)==b
            subset+=1
        checks+=1
# Flat Fourier intensity is a proper adverse control: rank one, all N labels
# visible at each site individually, but stationary dark N−1 if no full rank.
for N in (3,7,9,41):
 P=np.ones((N,N))/N;assert np.linalg.matrix_rank(P,tol=1e-10)==1;bad+=1
# Exact unique rearrangement witnesses for distinct signed clocks.
for N in range(2,7):
 for _ in range(15):
    a=sorted(rng.choice(np.arange(-20,21),size=N,replace=False).tolist());m=sorted(rng.choice(np.arange(-20,21),size=N,replace=False).tolist())
    from itertools import permutations
    sums=[sum(x*y for x,y in zip(a,p)) for p in permutations(m)];assert sums[0]==max(sums) and sums.count(max(sums))==1
    clocks+=1
print(json.dumps(dict(moderate_algebraic_times=checks,oblique_flags=flags,clock_controls=clocks,subset_ranks=subset,max_power_identity_error=worst,min_float_intensity_singular=minrank,min_float_flag_singular=flag_min,flat_intensity_adverse=bad,scope='finite numerical geometry at moderate t, exact rearrangement; NOT literal 10^-80 numerical proof or uniform conditioning'),sort_keys=True))
