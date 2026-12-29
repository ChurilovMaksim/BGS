"""Finite sparse-label surgery determinant and arbitrary-time norm checks only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import math,cmath,json
from collections import Counter
import numpy as np
rng=np.random.default_rng(31236);counts=Counter()
for N in (41,101,401):
    for R in (4,7,11,15):
        if R>=N:continue
        for kind in (0,1,2):
            if kind==0: angles=np.sort(rng.uniform(0,2*np.pi,N))
            elif kind==1:angles=np.sort(np.mod(np.arange(N)*.001,2*np.pi))
            else:angles=np.sort(np.concatenate([np.zeros(N//3),rng.uniform(0,2*np.pi,N-N//3)]))
            ext=np.r_[angles,angles+2*np.pi]
            lens=ext[R-1:R-1+N]-ext[:N]
            i=int(lens.argmin());idx=(np.arange(i,i+R)%N);lifts=ext[i:i+R]
            assert min(lens)<=2*np.pi*(R-1)/N+1e-12
            theta=lifts.mean();s=int(np.ceil(np.sqrt(R)));r=R-s
            m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
            w=16*np.maximum(0,1-4*np.abs(m/N-1.5))**2
            mask=np.ones(N,dtype=bool);mask[idx]=False
            b=np.exp(1j*m[:,None]*angles[mask]).sum(axis=1)
            phi=np.linspace(-s/N,s/N,2001);q=r*np.exp(1j*m[:,None]*(theta+phi[None,:]))
            a=s*np.exp(1j*m[:,None]*(theta-r*phi[None,:]/s))
            mean_energy=np.mean(np.sum(w[:,None]*np.abs(b[:,None]+q+a)**2,axis=0))
            cmax=np.max(np.abs(np.sinc(m*s/(np.pi*N))))
            lower=(max(0,r*np.sqrt(1-cmax**2)-s))**2*np.sum(w)
            assert mean_energy>=lower-1e-8
            counts["adversarial_untouched_signal_mean"]+=1
            j=int(np.argmax(np.sum(w[:,None]*np.abs(b[:,None]+q+a)**2,axis=0)))
            moved=angles.copy();moved[idx[:r]]=theta+phi[j];moved[idx[r:]]=theta-r*phi[j]/s
            assert abs(np.exp(1j*angles.sum())-np.exp(1j*moved.sum()))<1e-10
            V0=np.sum(w*np.abs(np.exp(1j*m[:,None]*angles).sum(axis=1)/N)**2)
            V1=np.max(np.sum(w[:,None]*np.abs((b[:,None]+q+a)/N)**2,axis=0))
            assert abs(np.sqrt(V1)-np.sqrt(V0))<=2*R/N*np.sqrt(w.sum())+1e-10
            counts["determinant_and_energy_triangle"]+=1
            for h in (1,2,7,61,1000,100000):
                z=np.exp(1j*h*moved)-np.exp(1j*h*angles)
                assert np.count_nonzero(np.abs(z)>1e-8)<=R
                assert np.linalg.norm(z)/np.sqrt(N)<=2*np.sqrt(R/N)+1e-10
                assert abs(z.sum()/N)<=2*R/N+1e-10
                if h<=7:assert np.linalg.norm(z)**2/N<= (6*np.pi)**2*h*h*(R/N)**3+1e-10
                counts["uniform_moved_line_bounds"]+=1
# Exact interval observation union probability bound: even with repeated angles.
for N in (41,401):
    for R in (3,7):
        a=rng.uniform(0,N,R);b=rng.uniform(0,N,R)
        origins=N*np.arange(32768)/32768
        for A in (.25,1.,2.,3.):
            event=np.any(np.mod(a[:,None]-origins[None,:],N)<A,axis=0)|np.any(np.mod(b[:,None]-origins[None,:],N)<A,axis=0)
            assert event.mean()<=2*A*R/N+2*R/32768
            counts["common_origin_window_union"]+=1
print(json.dumps({"checks":dict(counts),"scope":"finite controls only"},sort_keys=True))
