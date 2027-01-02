"""Independent finite checks for filtered Dyson/global circular design, IEEE-64."""

import itertools
import json
import math
import numpy as np

rng=np.random.default_rng(202701024)
twirled=signedcounts=entropy=rank=0
worst=0.
for n in range(2,8):
    for k in range(1,6):
        theta=rng.uniform(-np.pi,np.pi,n)
        if k%2==0: theta[0]=theta[-1]
        lam=np.exp(1j*theta)
        u=np.diag(lam); powers=[np.diag(lam**l) for l in range(k+1)]
        hs=[]
        for i in range(n):
            a=np.zeros((n,n),complex); a[i,i]=1.; hs.append(a)
            for j in range(i):
                a=np.zeros((n,n),complex); a[i,j]=a[j,i]=1/math.sqrt(2); hs.append(a)
                a=np.zeros((n,n),complex); a[i,j]=1j/math.sqrt(2); a[j,i]=a[i,j].conjugate(); hs.append(a)
        drift=0*u
        for g in hs:
            f=sum(x@g@x.conj().T for x in powers[:-1]); b=u@f@u.conj().T
            drift-=(f@b-b@f)/(2*n)
        dif=theta[:,None]-theta[None,:]
        want=1j*np.diag(sum((1 if l==k else 2)*np.sin(l*dif).mean(axis=1) for l in range(1,k+1)))
        e=float(abs(drift-want).max()); worst=max(worst,e); assert e<1e-12
        twirled+=1
# Root sign count at every multiplicity pattern of circular trig polynomials with
# even total order 2k. Up to multiplicative constant, all listed root orders
# are realized by products of sin((theta-t_j)/2)^a_j.
for order in range(2,15,2):
    for ncut in range(2**(order-1)):
        roots=[]; a=1
        for i in range(order-1):
            if (ncut>>i)&1: roots.append(a); a=1
            else: a+=1
        roots.append(a)
        for start in [-1,1]:
            current=start; pos=minus=multiple=0
            for m in roots:
                if m%2: current=-current
                if m==1: pos+=current>0; minus+=current<0
                else: multiple+=1
            assert current==start and 2*pos<=order and 2*(minus+multiple)<=order
            signedcounts+=1
for n in range(2,32):
 for k in range(1,8):
    th=np.sort(rng.uniform(0,2*np.pi,n)); v=rng.exponential(size=n); v/=v.sum()
    gaps=np.diff(np.r_[th,th[0]+2*np.pi]); w=rng.uniform(.05,3.,k)
    ll=np.arange(1,k+1); mm=np.exp(1j*ll[:,None]*th)@v
    f=lambda x: ((w*np.conj(mm))[:,None]*np.exp(1j*ll[:,None]*x)).imag.sum(axis=0)
    fp=lambda x: ((w*ll*np.conj(mm))[:,None]*np.exp(1j*ll[:,None]*x)).real.sum(axis=0)
    A=float(np.sum(w*ll*abs(mm)**2)); C3=float(np.sum(w*ll**3)); p=float(v.max())
    assert abs(float(v@fp(th))-A)<1e-12
    raw=-float(v@((np.roll(f(th),-1)-f(th))/gaps))
    assert raw<-.5*A+.5*np.pi**2*p*p*C3+1e-11
    entropy+=1
    V=np.exp(1j*np.arange(k+1)[:,None]*th)
    T=(V*v)@V.conj().T
    op=float(np.linalg.norm(T-np.eye(k+1),2))
    H=float(np.sum(1/(w*ll)))
    assert op<=2*math.sqrt(A*H)+1e-11
    rank+=1
print(json.dumps(dict(gue_exact_covariance_drifts=twirled,worst_drift_error=worst,
    all_root_multiplicity_and_both_sign_counts=signedcounts,entropy_and_derivative=entropy,
    independent_toeplitz_lower_bounds=rank),indent=2))
