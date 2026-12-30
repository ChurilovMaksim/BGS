"""Finite controls only: cotangent folding, holomorphic Fourier coefficients,
quantile Taylor geometry, and the explicit nonergodic mixture. Not a BGS test."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import cmath
import math
import json
import numpy as np
from scipy.optimize import brentq
from scipy.special import factorial
from fractions import Fraction

counts = {}
def tick(key):
    counts[key] = counts.get(key, 0) + 1

# Test actual complex cotangent folding away from poles.
for k in range(1, 21):
    for q in (.071, .217, .493, .836):
        for a in (.013+.016j, .37+.11j, .921+.23j):
            lhs = sum(1/cmath.tan(math.pi*((j+q)/k-a)) for j in range(k))
            rhs = k/cmath.tan(math.pi*(q-k*a))
            assert abs(lhs-rhs) < 1e-10*max(1,abs(rhs))
            tick("complex_cotangent_folds")

# For g=1+b cos(2pi a), H=i*pi*(1+b*w). For t>=0
# the Taylor coefficients of exp(itH) are exp(-pi*t)*(-pi*t*b)^k/k!.
# Test Fourier integrals at interior radii and at the smooth boundary.
n = 4096
w = np.exp(2j*np.pi*np.arange(n)/n)
for b in (.1,.4,.8):
    for t in (0., .1, .7, 1.5, 3.):
        for r in (.19,.6,.98,1.):
            bh = np.exp(-np.pi*t*(1+b*r*w))
            for k in range(-4, 9):
                observed = np.mean(bh*w**(-k))
                expect = 0 if k < 0 else math.exp(-math.pi*t)*(-math.pi*t*b*r)**k/math.factorial(k)
                assert abs(observed-expect)<2e-13
                tick("analytic_fourier_coefficients")

# Quantile Taylor bounds: g>=1-b, sup |g'|<=2pi b.
# For |j+1/2-LG(s)|<=5 and periodic lifts, inverse Taylor has
# |L*(q-s)-(j+1/2-LG(s))/g(s)| <= pi*b*25/(L*(1-b)^3).
for b in (.2,.5,.8):
    G = lambda x: x+b*math.sin(2*math.pi*x)/(2*math.pi)
    g = lambda x: 1+b*math.cos(2*math.pi*x)
    for L in (31,101,401):
        for s in np.linspace(-.04,1.04,43):
            v = L*G(s)
            for j in range(math.floor(v)-4,math.floor(v)+5):
                x = (j+.5)/L
                if abs(j+.5-v)>5:
                    continue
                q = brentq(lambda z:G(z)-x,x-1.,x+1.,xtol=5e-14)
                err=abs(L*(q-s)-(j+.5-v)/g(s))
                bound=math.pi*b*25/(L*(1-b)**3)
                assert err<=bound+1e-9
                tick("periodic_quantile_geometry")

# Conditional R/D mixture has global exact Cauchy characteristic (analytic
# circular average), but no deterministic D. Opposite sign in D also averages
# correctly, so the Fourier coefficient test above checks the sign separately.
for b in (.1,.4,.8):
    R=1+b*w.real
    D=-math.pi*b*w.imag
    assert abs(np.mean(R)-1)<1e-14
    assert abs(np.mean(D**2)-math.pi**2*b*b/2)<1e-14
    for t in (.1,.5,1.5,3.,6.):
        assert abs(np.mean(np.exp(1j*t*D-math.pi*t*R))-math.exp(-math.pi*t))<2e-14
        assert np.min(R)>0
        tick("lossless_nonergodic_mixture")
# Exact finite shift/turn scale needed in the K-fold lift.
for K in range(1,13):
    for L in range(1,17):
        for k in range(K):
            for q in (Fraction(1,7),Fraction(3,5)):
                s = Fraction(7,11)
                assert K*L*((k+q)/K-s)==L*(q-K*s)+k*L
                tick("exact_lift_indices")
print(json.dumps({"checks":counts,"total":sum(counts.values()),"scope":"finite controls only"},sort_keys=True))
