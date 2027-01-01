"""Finite incremental probe checks for b8c631f8. Underlying exact conic proof 7db94152 tested separately."""
import hashlib,json,math
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import null_space
base=Path(__file__).resolve().parent
pins={'diffuse_flat_signed_bulk_square_root_threshold.md':'2ba840265f65dbb96ac3cc8309601e86e96200a7af6c9433874cbfc6b1ec0693','exact_native_probes_diffuse_bulk_addendum.md':'b8c631f8bf1908614263e1cb2937fb99a38f90ea42da0df3db6b34032bbe47db'}
for f,h in pins.items():
    if hashlib.sha256((base/f).read_bytes()).hexdigest()!=h:raise RuntimeError('source pin')
C=Counter();rng=np.random.default_rng(1169037)
def ck(k,t):
    if not t:raise ArithmeticError(k)
    C[k]+=1
def near(k,a,b,tol=4e-7):ck(k,float(np.max(abs(np.asarray(a)-np.asarray(b))))<=tol*(1+float(np.max(abs(b)))))
for n,d,r in ((37,2,4),(43,3,7),(53,4,9),(91,3,11)):
    z=rng.normal(size=(n,d))+1j*rng.normal(size=(n,d));Q=np.linalg.qr(z)[0]
    theta=np.sort(rng.uniform(0,2*np.pi,n));e=np.exp(1j*theta)
    xx=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r));yy=rng.normal(size=(d,r))+1j*rng.normal(size=(d,r))
    clk=[int(t) for t in rng.integers(-2*n,2*n,size=r)]
    cols=[np.abs(Q[:,i])**2 for i in range(d)]
    for i in range(d):
      for j in range(i):
        w=Q[:,i].conj()*Q[:,j];cols.extend((w.real,w.imag))
    probes=[]
    for i,h in enumerate(clk):
       w=(Q@yy[:,i]).conj()*(Q@xx[:,i])*e**h;cols.extend((w.real,w.imag));probes.append(w.sum())
    A=np.vstack(cols);v=A.sum(axis=1)
    lp=linprog(rng.normal(size=n),A_eq=A,b_eq=v,bounds=(0,None),method='highs')
    ck('exact_constraint_core_feasible_in_test',lp.success)
    active=lp.x>1e-8;s=sum(active);ck('real_support_dimension',d<=s<=d*d+2*r)
    V=np.sqrt(lp.x[active,None])*Q[active,:]
    near('core_frame_isometry',V.conj().T@V,np.eye(d))
    targ=np.r_[V,np.zeros((n-s,d),complex)]
    # Physical space rotation aligns actual prescribed Q vectors, not only an abstract number list.
    U=np.c_[Q,null_space(Q.conj().T)]@np.c_[targ,null_space(targ.conj().T)].conj().T
    near('realized_original_probe_subspace',U@targ,Q)
    for variable in (rng.uniform(0,2*np.pi,n-s),2*np.pi*(np.arange(n-s)+.13)/(n-s)):
       lam=np.r_[e[active],np.exp(1j*variable)]
       for i,h in enumerate(clk):
           vplus=np.vdot(Q@yy[:,i],U@(lam**h*(U.conj().T@(Q@xx[:,i]))))
           near('actual_complex_power_probe_preserved',vplus,probes[i]);near('bunched_complex_power_preserved',vplus*vplus,probes[i]*probes[i])
    # Explicit direct numerical Fourier mean after core moment subtraction: sign and mass do matter.
    t=np.arange(4096)*2*np.pi/4096;N=10**5;maxj=5
    cc=[np.sum(e[active]**j) for j in range(1,maxj+1)]
    dens=N*(1+.07*np.cos(t)) -1000-100-s-2*np.real(np.sum([v*np.exp(-1j*j*t) for j,v in enumerate(cc,1)],axis=0))
    ck('growing_core_positive_background',dens.min()>N/2)
    near('core_mass_budget',dens.mean(),N-1000-100-s)
    for j,w in enumerate(cc,1):near('all_core_fourier_counterterms',np.mean(dens*np.exp(1j*j*t))+w,.035*N if j==1 else 0)
# Discrete uniform origin: worst possible concentrated core exactly attains the structural s^p/N bound.
for n in (257,509,997):
   for s in (1,3,11,17):
     for width in (1,3,7):
        pts=[0]*s
        cnt=[sum(1 for x in pts if (x-i)%n<width) for i in range(n)]
        for p in (1,2,3,4):
            ck('core_moment_sharp_without_spacing',sum(v**p for v in cnt)==width*s**p)
print(json.dumps({'pinned':pins,'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'independent finite physical-coordinate coherent probe core, Fourier compensation, exact discrete count bounds; not native spectral simulation'},sort_keys=True))
