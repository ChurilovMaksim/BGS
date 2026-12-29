"""Finite controls of actual weight's angular-strain kernels, not a BGS proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import math,cmath,json
import numpy as np
from scipy.integrate import quad
from collections import Counter
c=Counter()
def w(t): return 16*max(0,1-4*abs(t-1.5))**2
def W(r):
    if abs(r)<.1:
        return complex(quad(lambda t:w(t)*math.cos(r*t),1.25,1.75,points=[1.5],epsabs=1e-13)[0],
                       quad(lambda t:w(t)*math.sin(r*t),1.25,1.75,points=[1.5],epsabs=1e-13)[0])
    return cmath.exp(1.5j*r)*(256/r**2-1024*math.sin(r/4)/r**3)
for r in [-100,-17,-2,-.2,0,.02,.3,1,2.1,13,71,1000]:
    v=complex(quad(lambda t:w(t)*math.cos(r*t),1.25,1.75,points=[1.5],limit=1000,epsabs=1e-12)[0],
              quad(lambda t:w(t)*math.sin(r*t),1.25,1.75,points=[1.5],limit=1000,epsabs=1e-12)[0])
    assert abs(W(r)-v)<2e-10
    c["transform"]+=1
for N in (41,101,401,1681):
    m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
    weights=16*np.maximum(0,1-4*np.abs(m/N-1.5))**2
    for x in np.linspace(-math.pi,math.pi,25):
        direct=np.sum(weights*np.exp(1j*m*x))
        alias=N*sum(W(N*x+2*math.pi*N*h) for h in range(-400,401))
        # absolutely summable omitted tails bounded by constant/(N*400).
        assert abs(direct-alias)<1.0/N
        c["finite_alias"]+=1
    for x in (0,1/N,3/N,.03,.1,1.,math.pi-1e-6):
        d=abs(x)
        for eps in (.001,.02,.1,.49):
            for h in (-eps*d,eps*d):
                direct=np.sum(weights*(np.exp(1j*m*(x+h))-np.exp(1j*m*x)))
                bound=5000*N*min(1,eps*N*d)/(1+N*d)**2
                assert abs(direct)<=bound+1e-10;c["deterministic_bound"]+=1
            cen=np.sum(weights*np.exp(1j*m*x)*(np.cos(m*eps*d)-1))
            bound=20000*N*min(1,(eps*N*d)**2)/(1+N*d)**2
            assert abs(cen)<=bound+1e-10;c["centered_bound"]+=1
# Sharpness asymptotics in the continuous alias model: choose fixed q=41
# multiple tower divisor for large N near the boundary then increase q with N.
# Use direct high-precision differences to screen cancellation errors.
import mpmath as mp
mp.mp.dps=180
def mw(r):return mp.e**(1.5j*r)*(mp.mpf(256)/r**2-1024*mp.sin(r/4)/r**3)
r0=mp.mpf('1.1'); target=r0/2*mp.re(mp.diff(mw,r0))
prev=mp.inf
for n in (10,15,20,30,40):
    N=mp.mpf(41)**n
    q=mp.mpf(41)**int(mp.floor(mp.log(mp.log(N),41)))
    a=q; delta=a/q*mp.sin(q*r0/N)
    got=N/(2*q)*mp.re(mw(r0+delta)-mw(r0))
    err=abs(got-target);assert err<mp.mpf("1e-10");prev=err;c["deterministic_sharpness"]+=1
    a=mp.sqrt(N*q);rr=4*mp.pi/3*mp.nint((N/a)/(4*mp.pi/3))
    dr=a/q*mp.sin(q*rr/N)
    got=N/(2*q)*mp.re((mw(rr+dr)+mw(rr-dr))/2-mw(rr))
    target2=128*(mp.cos(mp.mpf(3)/2)-1)
    assert abs(got-target2)<mp.mpf('0.01');c["centered_sharpness"]+=1
print(json.dumps({"checks":dict(c),"scope":"finite kernels and asymptotic comparison expressions, not U_N statistics"},sort_keys=True))
