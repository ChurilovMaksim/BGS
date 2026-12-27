if not __debug__:
    raise SystemExit('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from fractions import Fraction as F
from flint import arb,ctx
ctx.prec=128
dom=json.load(open('dom.json'))['best']; disc=json.load(open('disc.json'))['best']
assert dom['certified'] and dom['count']==3 and arb(dom['F_str'])<1
assert disc['certified'] and disc['count_in_disc']==1 and arb(disc['F_str'])<1
assert F(disc['abs_lower'])>=F('1.28359503')
assert F(disc['abs_upper'])<=F('1.28359524')
assert F('1.9154712')*F('1.28359503')>=F('2.4586893')
assert F('2.4586893')/F('2.4142136')>=F('1.0184224')
print('Fresh top count=3, disc count=1, conservative common upper/lower, xi product and growth pass')
r=json.load(open('rest_b0.json'))
assert r['certified'] and r['R']=='1.176' and arb(r['F_R2_str'])<1
print('Fresh competing block rest strict',r['F_R2_str'])
