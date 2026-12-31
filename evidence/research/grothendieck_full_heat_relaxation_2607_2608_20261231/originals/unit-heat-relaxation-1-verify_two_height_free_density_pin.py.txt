"""Finite two-height root / transport / scaling controls; not the asymptotic theorem."""
import json, math
import numpy as np
from scipy.optimize import brentq
if not __debug__: raise RuntimeError("scientific assertions required")
rng=np.random.default_rng(20261231)
counts=dict(root=0,monotone=0,threshold=0,derivative=0,scale=0,adverse_low_only=0,adverse_high_only=0)
worst=dict()
def ck(key,x,tol=2e-8):
    counts[key]+=1; worst[key]=max(worst.get(key,0),float(x))
    assert x<=tol,(key,x)
def H(angles,s,b):
    # Stable Poisson and conjugate-Poisson denominator.
    dx=(s-angles+np.pi)%(2*np.pi)-np.pi
    den=2*np.sinh(b/2)**2+2*np.sin(dx/2)**2
    return np.mean(np.sinh(b)/den),np.mean(np.sin(dx)/den)
def root(angles,s,t):
    dx=(s-angles+np.pi)%(2*np.pi)-np.pi
    with np.errstate(divide="ignore"): zero=np.mean(1/(2*np.sin(dx/2)**2))
    if zero<=2/t:return 0.
    return brentq(lambda b:H(angles,s,b)[0]/b-2/t,1e-10,3.,xtol=1e-13)
for n in [7,21,41,81]:
    for case in range(5):
        if case==0: angles=np.arange(n)*2*np.pi/n
        elif case==1: angles=np.zeros(n)
        elif case==2: angles=np.concatenate((np.zeros(n//2),rng.uniform(0,2*np.pi,n-n//2)))
        else: angles=rng.uniform(0,2*np.pi,n)
        for t in [.015,.075,.22,.85]:
            for s in np.linspace(.001,2*np.pi-.001,35):
                b=root(angles,s,t)
                if b>0: ck("root",abs(b-t*H(angles,s,b)[0]/2),2e-10)
                vals=[H(angles,s,x)[0]/x for x in [.01,.03,.1,.3,1.]]
                assert all(x>y for x,y in zip(vals,vals[1:]))
                counts["monotone"]+=1
                for delta in [.1,.25,.5]:
                    lo=(1-delta)*t/2; hi=(1+delta)*t/2
                    rlo=H(angles,s,lo)[0]; rhi=H(angles,s,hi)[0]
                    if abs(rlo-1)<delta/2 and abs(rhi-1)<delta/2:
                        assert lo<b<hi
                        counts["threshold"]+=1
                    # Adverse: discard either height and the desired bracket can fail.
                    if rlo>1-delta and b>hi: counts["adverse_low_only"]+=1
                    if rhi<1+delta and b<lo: counts["adverse_high_only"]+=1
                if b>1e-4:
                    ds=(H(angles,s+1e-6,b)[0]-H(angles,s-1e-6,b)[0])/(2e-6)
                    db=(H(angles,s,b+1e-6)[0]-H(angles,s,b-1e-6)[0])/(2e-6)
                    D=1-t*db/2; B=t*ds/2
                    assert D>0
                    theta_deriv=D+B*B/D
                    assert 0<theta_deriv<=2+1e-5
                    counts["derivative"]+=1
                # Mapping for fixed microscopic s and N: unfolded Cauchy height H=N b.
                HH=n*t/2
                predicted=n*H(angles,s,HH/n)[0]/n
                xx=(s-angles)*n/(2*np.pi)
                # Fourier exact periodized form is H/N, summable finite approximation.
                arg=2*np.pi*xx/n
                denom=2*np.sinh(HH/(2*n))**2+2*np.sin(arg/2)**2
                calc=np.sum(np.sinh(HH/n)/denom)/n
                ck("scale",abs(predicted-calc),1e-9)
assert counts["threshold"]>100 and counts["adverse_low_only"]>100 and counts["adverse_high_only"]>100
print(json.dumps(dict(counts=counts,worst=worst),indent=2,sort_keys=True))
