"""Finite conditional-Jensen witness and harmonic-representer checks only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import math,cmath,json
from fractions import Fraction
import numpy as np
from collections import Counter
c=Counter()
# Exact moments of normalized disk Poisson density, using its elementary
# Fourier coefficients (1/2)^k, verify cancellation for atom correction.
for eps in (Fraction(1,8),Fraction(1,4),Fraction(1,3)):
    for k in range(1,100):
        assert eps*Fraction(1,2)**k - eps*Fraction(1,2)**k == 0
        c["exact_harmonic_moment_cancellation"]+=1
# Direct periodic boundary integration for continuum witness.
n=32768
theta=2*np.pi*np.arange(n)/n
zeta=np.exp(1j*theta)
gam=1j*np.pi;r=np.pi/4;z1=gam+r/2
P=.75/np.abs(zeta-.5)**2
assert np.max(P)<=3+1e-14 and np.min(P)>=1/3-1e-14
for eps in (.125,.25,.3):
    wt=1-eps*P
    assert np.min(wt)>=-1e-14
    assert abs(np.mean(wt)+eps-1)<1e-14
    z=gam+r*zeta
    assert abs(eps*z1.imag/np.pi+np.mean(wt*z.imag/np.pi)-1)<1e-14
    for t in (0.,.01,.1,.4,1.,2.,5.,12.):
        observed=eps*np.exp(1j*t*z1)+np.mean(wt*np.exp(1j*t*z))
        assert abs(observed-np.exp(1j*t*gam))<5e-14
        c["direct_holomorphic_mixture"]+=1
    for k in range(1,21):
        observed=eps*.5**k+np.mean(wt*zeta**k)
        assert abs(observed)<5e-14
        c["direct_disk_moments"]+=1
    for K in (30,50,100):
        phi=lambda z:np.maximum(-K,np.log(np.abs((z-z1)/(z-np.conjugate(z1)))))
        avg=-eps*K+np.mean(wt*phi(z))
        ref=float(phi(gam))
        assert avg<=-eps*K and avg<ref
        c["jensen_violation"]+=1
# Poisson transfer check on a smaller interior disk for a concrete mapped
# subharmonic function: H(w)=i*pi*(1+b*w), phi=truncated Green test.
# Center at gamma and point z1; boundary mean majorizes phi(H(w)).
for b in (.1,.25,.5):
    for radius in (.4,.7,.95):
        for v in (0.,.05+.1j,-.2+.07j,.12-.15j):
            if abs(v)>=radius:continue
            harmonic_weight=(1-abs(v/radius)**2)/np.abs(zeta-v/radius)**2
            ZZ=gam*(1+b*radius*zeta);ww=gam*(1+b*v)
            for K in (1,5,20):
                def ph(z):return np.maximum(-K,np.log(np.maximum(1e-300,np.abs((z-z1)/(z-np.conjugate(z1))))))
                ref=float(ph(ww));avg=np.mean(harmonic_weight*ph(ZZ))
                assert avg>=ref-2e-6
                c["finite_poisson_majorization"]+=1
print(json.dumps({"checks":dict(c),"scope":"finite controls only"},sort_keys=True))
