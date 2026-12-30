#!/usr/bin/env python3
"""Exact rational certificate and finite dual inequality checks only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from random import Random
import json
F=Q(15552,25); b=Q(63,41); a=Q(35,164)
assert b+a==Q(7,4) and F==12*(b/a)**2 and F>432
Qlo=4-256*(Q(7,12)*a**3-a**4/4)
for i in range(1,129):
    l=b+a*Q(i-1,128); r=b+a*Q(i,128)
    Qlo+=F*Q(64,15)*((Q(7,4)-l)**5-(Q(7,4)-r)**5)/r
assert Qlo>Q(6857,2000)
E=Q(6857,2000)-Q(8,3)
assert E==Q(4571,6000)
assert E/(F-1)==Q(4571,3726480)
assert E/F==Q(4571,3732480)

def w(t):
    return 16*max(0,1-4*abs(t-Q(3,2)))**2

def H(t):
    if t>=Q(3,2): return Q(64,3)*(Q(7,4)-t)**4
    x=t-Q(5,4); y=Q(1,4)
    return 256*((y**4-x**4)/4-x*(y**3-x**3)/3+(Q(7,4)-t)*y**3/3-y**4/4)

def f(t):
    h=H(t)
    return F if not h else min(F,t*t*w(t)/h)

checks=0
for den in range(1,260):
    ts=sorted({Q(5,4),Q(3,2),b,Q(7,4),*(Q(i,den) for i in range((5*den+3)//4,7*den//4+1))})
    assert H(Q(3,2))==Q(1,12) and H(Q(7,4))==0
    for t in ts:
        h=H(t); ff=f(t)
        assert h>=0 and 0<=ff<=F
        assert ff*h<=t*t*w(t)
        if t<=b: assert ff*h==t*t*w(t)
        else: assert ff==F
        checks+=1
    assert all(H(t)>=H(t1) for t,t1 in zip(ts,ts[1:]))

# Adversarial finite real calendars: arbitrary signs, large net mass, empty selections.
rng=Random(550034)
calendar_checks=0
for n in range(1,128):
    cells=[Q(rng.randrange(-1000,1001),rng.randrange(1,30)) for _ in range(n)]
    positive=sum(max(c,0) for c in cells); negative=sum(max(-c,0) for c in cells)
    assert positive-negative==sum(cells)
    coeffs=[F*Q(rng.randrange(101),100) if rng.randrange(2) else 0 for _ in cells]
    subtotal=sum(c*u for c,u in zip(coeffs,cells))
    assert subtotal>=-F*negative
    # Synthetic dual premise, chosen independently; the conclusion follows only if premise holds.
    v=Q(8,3)+positive-negative
    if F*negative>=Qlo-v:
        assert positive+(F-1)*negative>=Qlo-Q(8,3)
        assert positive+negative> E/(F-1)
    calendar_checks+=1
print(json.dumps({'tail_rational_intervals':128,'Q_lower_decimal':float(Qlo),'f_cap_decimal':float(F),'variation_guaranteed':float(E/(F-1)),'plateau_each_sign_guaranteed':float(E/F),'rational_hinge_and_multiplier_checks':checks,'arbitrary_signed_calendar_checks':calendar_checks},sort_keys=True,indent=2))
