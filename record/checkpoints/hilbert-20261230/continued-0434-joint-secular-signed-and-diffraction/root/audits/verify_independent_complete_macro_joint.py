"""Finite macro analytic-carrier and exact pullback/field scaling controls."""
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import math,cmath,json
from collections import Counter
import numpy as np
from scipy.optimize import brentq
from fractions import Fraction
c=Counter()
Q=32768
a=np.arange(Q)/Q;w=np.exp(2j*np.pi*a)
# f corresponds to macro H0, and a smooth 2-disc allocation. Fourier support
# of f times the weights has finite degree 2; positive carrier K>2+j.
for b in (.1,.4,.8):
    H0=1j*np.pi*(1+b*w);f=H0.imag/np.pi
    for v in (.2,.6):
        w1=(1+v*w.real)/2;w2=1-w1
        for K in (11,23,43):
            disc1=1j*np.pi*(1+.2*w**K+.1*w**(2*K))
            disc2=1j*np.pi*(1-.5*w**K)
            Z=H0+f*(w1*(disc1-1j*np.pi)+w2*(disc2-1j*np.pi))
            g=Z.imag/np.pi
            assert np.min(g)>0 and abs(np.mean(g)-1)<1e-14
            Zh=np.fft.fft(Z)/Q;fh=np.fft.fft(f)/Q;gh=np.fft.fft(g)/Q
            assert np.max(np.abs(Zh[Q//2:]))<1e-12
            assert np.max(np.abs(fh[:5]-gh[:5]))<1e-12
            for k in (0,1,2,3,4):
                assert abs(fh[k]-gh[k])<1e-12;c["preserved_low_density_modes"]+=1
            c["holomorphic_positive_carrier"]+=1
# Exact scalar Herglotz dilation on a symmetric finite list, unlike invoking
# continuity of vague point measures at vanishing intensity.
from mpmath import mp
mp.dps=75
for scale in (Fraction(1,1000),Fraction(1,17),Fraction(2,1),Fraction(13,1)):
    r=mp.mpf(scale.numerator)/scale.denominator
    for l in (1,3,11):
        xs=[mp.mpf(k)+mp.mpf('0.37') for k in range(-l,l+1)]
        for z in (mp.mpc('.2','.4'),mp.mpc('-.9','1.2'),mp.mpc('1.1','2.3')):
            lhs=sum(1/(x/r-z) for x in xs)
            rhs=r*sum(1/(x-r*z) for x in xs)
            assert abs(lhs-rhs)<mp.mpf('1e-68');c["exact_field_dilation"]+=1
# A positive smooth macroscopic density, direct quantile inverse and local
# coordinate Taylor error. Include seams and large derivatives near min g.
for b in (.2,.7,.95):
    G=lambda x:x+b*math.sin(2*math.pi*x)/(2*math.pi)
    g=lambda x:1+b*math.cos(2*math.pi*x)
    for N in (101,401,1601):
        for aa in np.linspace(-.04,1.04,31):
            bb=G(aa)
            for x in (-2.,-.3,0.,.8,2.):
                q=brentq(lambda t:G(t)-bb-x/N,aa-2,aa+2,xtol=2e-14)
                err=abs(N*(q-aa)-x/g(aa))
                bound=np.pi*b*x*x/(N*(1-b)**3)
                assert err<=bound+1e-8;c["local_quantile_pullback"]+=1
# For normalized unit lattice, r*G(rz) tends to zero if its shift avoids 0.
for u in (.1,.25,.49,.79):
    for eps in (1e-1,1e-2,1e-3):
        for z in (.1+.2j,1.1+.4j,.4+4j):
            F=np.pi*eps/np.tan(np.pi*(u-eps*z))
            if eps<.02:assert abs(F)<50*eps
            c["zero_intensity_gap_continuity"]+=1
print(json.dumps({"checks":dict(c),"scope":"finite controls only"},sort_keys=True))
