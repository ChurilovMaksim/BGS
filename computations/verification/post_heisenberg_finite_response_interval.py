"""Work-supplied directed interval certificates, replayed against the audit.

Requires SymPy and mpmath. Counts and selected constants are finite.
No fixed-coupling asymptotic is certified by this script.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


from mpmath import iv
iv.dps = 35
D, B = 512, 10**8
values = [B * iv.exp(-iv.mpf(D**2) / (D**2 - j*j))
          for j in range(D)] + [iv.mpf(0)]
low = {i: int(values[max(abs(i), abs(i+1))].a) for i in range(-D, D)}
up = {i: int(values[min(abs(i), abs(i+1))].b) + 1 for i in range(-D, D)}
def convolution(a, k):
    return sum(v * a.get(k-1-i, 0) for i, v in a.items())
numerator = D * convolution(low, D)**2
denominator = sum(convolution(up, k)**2 for k in range(D, 2*D))
assert 100000 * numerator > 752946 * denominator

from fractions import Fraction as Fr
from functools import lru_cache

@lru_cache(None)
def sq(k, upper):
    return convolution(up if upper else low, k)**2

def bound(t, upper):
    v = D*t
    k = v.numerator//v.denominator if upper else -(-v.numerator//v.denominator)
    return sq(k, upper)

Wlo = Fr(sum(sq(k, False) for k in range(D+1, 2*D+1)), D)
Whi = Fr(sum(sq(k, True) for k in range(D, 2*D)), D)
for p, left, right in [(3, 50, 62), (5, 168, 187)]:
    lo, hi, J = 0, 0, 5
    for j in range(J):
        q = p**j
        for ell in range(1, 2*q+1):
            t = Fr((p+1)*ell, p*q)
            if ell % p and 1 < t < 2:
                lo += Fr(bound(t, False), q*q)
                hi += Fr(bound(t, True), q*q)
    hi += bound(Fr(1), True)*(Fr(1,p**J)/(1-Fr(1,p))
                              + Fr(1,p**(2*J))/(1-Fr(1,p*p)))
    assert 100*lo > left*Whi and 100*hi < right*Wlo

from fractions import Fraction as Fr
from mpmath import iv

iv.dps = 50
tau = iv.mpf(1) / 10**80
CA = iv.mpf(6) / 5
N = 3**105
J = (2*N-1).bit_length()
y = tau*N*iv.sqrt(N)
err = 12*J*y + 140*y**2*(3*J + 22*iv.sqrt(106))
assert err < iv.mpf(2828)/100000
for k in range(1, 51):
    N = 11**k
    R = 12*(N//11)
    eps = tau*N
    total = CA*eps*iv.sqrt(R)
    for j in range(1, (R-1).bit_length()+1):
        cap = (R + (1 << j) - 1) >> j
        total += CA**2*eps**2*R/2 * iv.sqrt(6 + iv.mpf(4*(k+1)*cap)/N)
    assert total < iv.mpf(73)/1000
assert bound(Fr(1), True) < Fr(808,100)*Wlo
assert bound(Fr(12,11), False) > Fr(405,100)*Whi

import sympy as sp
from collections import defaultdict
from mpmath import iv
z = sp.symbols("z", nonzero=True)
r = sp.expand((1-(z**7+z**-7)/2)*(1+(z+z**-1)/2))
f = sp.expand((z**7+z**-7)/2+r/10+r*(z-z**-1)/(200*sp.I)-sp.Rational(1,10))
groups = defaultdict(int)
for l in (-1, 0, 1):
    for b in range(-9, 10):
        c = (f.coeff(z,b) if l==0 else
             r.coeff(z,b)*((-3+4*sp.I)/5)**(-l)/200)
        groups[l*l-2*b*b] += c
assert sp.simplify(sum(v*sp.conjugate(v) for v in groups.values())) == sp.Rational(412563,500000)
iv.dps = 50
k = 49
N = 11**k
R = 12*(N//11)
eps = iv.mpf(N)/10**80
x = eps*iv.sqrt(iv.mpf(412563)*R/500000)
root = lambda L: iv.sqrt(6 + iv.mpf(4*(k+1)*L)/N)
err = (iv.mpf(6)/5)**2*eps**2*R/2*(root(R)+sum(
    root((R+(1<<j)-1)>>j) for j in range(1,(R-1).bit_length()+1)))
assert x > err
assert (x-err)**2 > iv.mpf(826)/10**10
assert (x+err)**2 < iv.mpf(140)/10**9

from math import isqrt
from fractions import Fraction as Fr
from mpmath import iv

p, rho, kap = 11, Fr(12,11), Fr(412563,500000)
gainlo = kap/rho*sum(Fr(k,D)**2*sq(k+1,False) for k in range(D,2*D))/D/Whi
gainhi = kap/rho*sum(Fr(k+1,D)**2*sq(k,True) for k in range(D,2*D))/D/Wlo
assert Fr(889,1000)<gainlo and gainhi<Fr(980,1000)
assert Fr(3651,1000)<rho*kap*bound(rho,False)/Whi
assert rho*kap*bound(rho,True)/Wlo<Fr(3990,1000)
assert bound(rho,True)/Wlo<Fr(444,100)

early = 0
for j in range(1,4):
    q = p**j
    for l in range(1,2*q):
        t = rho*l/q
        if l%p and 1<t<2:
            early += t*bound(t,True)*(1+isqrt(q)+abs(l-q))/q**2
assert early/Wlo<Fr(428,1000)
iv.dps = 50
u = 1/iv.sqrt(p)
def tail(r):
    return r**4*((3+4*iv.log(p))/(1-r)+iv.log(p)*r/(1-r)**2)
assert 2*(iv.mpf(11)/12*tail(u)+iv.mpf('8.08')*tail(u/p))<iv.mpf('0.296')

k = 36
N = p**k
R = 12*(N//p)
C = iv.mpf(6)/5
J = (2*N-1).bit_length()
B = iv.sqrt(6+8*(k+1))
y = iv.mpf(N)*iv.sqrt(N)/10**80
b0 = k//2
T = iv.sqrt(1/iv.mpf(N)+iv.mpf(p)**(-b0-1)/(1-iv.mpf(1)/p)
            +iv.mpf(p)**(-2*b0-2)/(1-iv.mpf(1)/p**2))
d2 = C**2*B*(40+4*iv.sqrt(2)*J)
L = iv.mpf('8.08')
assert 2*L*T*d2 < iv.mpf('0.000041')
assert (3*L/N+2*C**2*L*(2+iv.log(R))/p**8)<iv.mpf('0.000011')
assert 4*C*L*(2+iv.log(R))/(iv.sqrt(N)*p**9*y)<iv.mpf('0.153')
assert 2*C*y*iv.sqrt(N)<1
assert 240*C**3*B*y*iv.sqrt(N)<iv.mpf('0.069')

print("PASS: weight, bare layers and physical response interval certificates")
