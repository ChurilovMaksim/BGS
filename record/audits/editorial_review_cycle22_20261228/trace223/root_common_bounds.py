#!/usr/bin/env python3
"""Independent exact decision of outward rounded common bounds (not a raw matrix certificate)."""
from fractions import Fraction as F
import json
from pathlib import Path
p=Path(__file__).with_name('tight-common-intervals.json')
x=json.loads(p.read_text())
def req(ok,msg):
    if not ok: raise ArithmeticError(msg)
for row in x['pairs']:
    lo,hi=map(F,row['conservative_common_bounds'])
    a=F(row['modulus_lower_exact_outward']); b=F(row['modulus_upper_exact_outward'])
    g=F(row['max_F_upper_exact'])
    req(0<lo<=a<=b<=hi,'outward interval')
    req(0<g<F('0.660718')<1,'strict contour guard')
    if row['class']=='2:1':
        req(lo*F('1.9154712')>F('2.4586894'),'inherited growth lower guard')
print('PASS three exact common moduli, all strict F upper, inherited product lower; conditional scalar arithmetic only')
