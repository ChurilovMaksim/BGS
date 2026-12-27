#!/usr/bin/env python3
"""Optional exact arithmetic margins for the n42--44 extension of F8.
This checks finite constants, not the analytic transfer theorem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import json
p=41
L=15*10**40
eta=Q(33,1000)
mu=Q(17,10000)
high=Q(58,p**3)+Q(17*45*5*p**21*170,L)
mixed=Q(2*p**44,L**2)+Q(148*44,L)
assert high<eta and mixed<mu**4
M=Q(184,100)
lower=4-8*eta-2*(M-2*eta)*(1+Q(2,p**20))-4*mu
assert lower>Q(181,1000)
assert Q(2365,1000)*Q(1671,1000)+Q(215,1000)*Q(1000002,1000000)<Q(42,10)
assert (2+Q(40001,10**10))/Q(717,1000)<Q(279,100)
assert Q(2226,1000)**2>Q(2006,1000)/Q(405,1000)
rows=[]
for n in [42,43,44]:
    N=p**n
    beta=Q(N,10**80)
    B=beta*beta
    m0=Q(5*N,4)
    c=Q(2000)/(B*m0)
    assert beta<=Q(1,10**9) and 0<c<=Q(46,1000)
    assert N<L*L and L<5*p**(n-1)
    upper=c*(Q(2226,1000)+Q(168,10)*L*B)**2
    assert upper<Q(94,1000)
    pref=Q(2125,1000)*10**6*N**5
    power=c*B*(m0-1)
    assert pref<10**362 and power>868*Q(2303,1000)
    rows.append({'n':n,'beta':float(beta),'upper':float(upper),'final_error_exponent':-506})
print(json.dumps({'high':float(high),'mixed4':float(mixed),'lower':float(lower),'rows':rows},indent=2))


