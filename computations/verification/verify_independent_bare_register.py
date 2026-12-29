#!/usr/bin/env python3
"""Independent finite falsification suite. No import of the author's code."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("refusing disabled assertions")
import json, math
import numpy as np
from scipy.optimize import brentq, minimize_scalar
rng=np.random.default_rng(4130)
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z); return q * (np.diag(r)/abs(np.diag(r))).conj()
def e(t): return np.exp(2j*np.pi*np.array(t))
def ray(l,w): return 1j*np.pi*(l+w)/(l-w)
def check():
    count=dict.fromkeys(('cauchy_gaps','bare_divisions','bare_regular_lower','adjoint_traces','block_contractions','basis_dependence','sharp_conical_sides','canceled_groups'),0)
    # No characteristic functions: compute the positive scalar boundary cdf by
    # monotonicity on each successive gap and compare with its Cauchy law.
    for n in (1,2,5,8,11,16):
        ts=np.sort((np.arange(n)+rng.uniform(.03,.93,n))/n); cs=rng.integers(1,12,n)/7
        def boundary(t): return -np.dot(cs,1/np.tan(np.pi*(t-ts)))
        for threshold in np.r_[np.linspace(-18,17,19),[-73,-.125,.001,.12,93]]:
            C=0
            for a,b in zip(ts,np.r_[ts[1:],ts[0]+1]):
                r=brentq(lambda x:boundary(x)-threshold,a+1e-10,b-1e-10,xtol=1e-14)
                C += r-a; count['cauchy_gaps']+=1
            assert abs(C-(.5+np.arctan(threshold/cs.sum())/np.pi))<5e-13
    # One physical and one adjoint bare register, including repeated poles.
    for k in (3,4,5,6):
        base=(np.arange(k)**2+2)/(3*k+1)
        for t in (base, (base[:,None]-base[None,:]).ravel()):
            lam=e(t)
            assert abs(lam.mean())<=1+1e-15
            for j in range(1,77):
                z=e((j+.316923)/83)
                b=np.mean(lam*ray(lam,z)); z0=ray(lam,z).mean()
                assert abs(b-(z*z0+1j*np.pi*(z+lam.mean())))<4e-11
                assert abs(b)+2e-12>=np.pi*(1-abs(lam.mean()))
                count['bare_divisions']+=1; count['bare_regular_lower']+=1
        for m in range(1,26):
            assert abs(e((base[:,None]-base[None,:])*m).mean()-abs(e(base*m).mean())**2)<2e-14
            count['adjoint_traces']+=1
    # Exact rational counterpart: S=I2, B=diag(1,-1), normalized sums
    # of first-mode squared diagonal entries are 1 and 0, same group mean.
    B=np.diag([1,-1]); H=np.array([[1,1],[1,-1]])
    assert np.array_equal(np.diag(H.T@B@H),[0,0])
    assert np.sum(np.diag(B)**2)==2 and np.trace(B)==0
    count['basis_dependence']+=1
    for ds in ([2,3],[1,1,2],[4,2,3],[2,2,2,2]):
        n=sum(ds); U=unitary(n)
        for k in range(1,15):
            b=(U*e(rng.random(n)*k))@U.conj().T
            grouped=np.zeros_like(b); s=0
            for block in ds: grouped[s:s+block,s:s+block]=b[s:s+block,s:s+block]; s+=block
            for j in range(7):
                rot=np.zeros_like(b); s=0
                for block in ds: rot[s:s+block,s:s+block]=unitary(block); s+=block
                o=rot.conj().T@b@rot
                assert np.sqrt(np.sum(abs(np.diag(o))**2))<=np.linalg.norm(grouped)+1e-13
                count['block_contractions']+=1
    # Independently maximize the norm over conical depth with multiple
    # vector poles, allowing both aperture endpoints and closest angle.
    ts=np.array([.032,.201,.369,.639,.911]); vs=(rng.normal(size=(5,4))+1j*rng.normal(size=(5,4)))/5
    vs[2]=0   # represents two nonzero opposite residues at this same site
    for a in (0.,.03,.12,.43,1.3,4.,9.):
        lam=e(ts)
        for i in range(len(ts)):
            for sign in (-1,1):
                d=2.5e-7; x=ts[i]+sign*d
                def score(y):
                    delta=d*y
                    t0=min(max(ts[i],x-a*delta),x+a*delta)
                    off=np.array([x-a*delta,x+a*delta,x,t0])
                    w=(1-delta)*e(off)
                    z=ray(lam[None,:],w[:,None])@vs
                    return np.max(np.linalg.norm(z,axis=1))*d
                q=minimize_scalar(lambda y:-score(y),bounds=(0,12),method='bounded',options={'xatol':3e-10})
                measured=max(score(0),-q.fun)
                expected=np.linalg.norm(vs[i])*math.hypot(1,2*np.pi*a)
                assert abs(measured-expected)<max(1e-4,9e-6*expected),(a,i,sign,measured,expected)
                count['sharp_conical_sides']+=1
                if i==2: count['canceled_groups']+=1
    return count
print(json.dumps(check(),sort_keys=True,indent=2))
