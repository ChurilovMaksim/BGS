if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt,nextafter,inf
from collections import Counter
from pathlib import Path
import json
root=Path(__file__).resolve().parent
rows=[json.loads(l) for l in (root/'lineN15/logs/c3_mid.jsonl').open()]
# float endpoints may be inward by one ulp from x +/- rad: expand
# to adjacent float and calculate all arithmetic exactly.
def iv(a,b):return F(nextafter(a,-inf)),F(nextafter(b,inf))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def prod(a,b):
    s=[x*y for x in a for y in b];return min(s),max(s)
def cp(a,b):
    return (add(prod(a[0],b[0]),neg(prod(a[1],b[1]))),add(prod(a[0],b[1]),prod(a[1],b[0])))
def cm(a,b):return tuple(add(x,neg(y)) for x,y in zip(a,b))
def box(w):return iv(*w['re']),iv(*w['im'])
def cube(a):
    # use direct real/imag polynomial terms (conservative)
    return cp(cp(a,a),a)
def W(r):return cube(cp(box(r['A']),box(r['B'])))
def modulus_upper(a):
    ss=sum(max(abs(x),abs(y))**2 for x,y in a)
    D=10**40
    v=isqrt((ss.numerator*D*D)//ss.denominator)+1
    return F(v,D)
S={(r['name'],0 if r['kind']=='single' else 1):W(r) for r in rows if r['kind'] in ['single','single_eps']}
pairs=[r for r in rows if r['kind']=='pair']
assert len(pairs)==1350
T=sum(modulus_upper(cm(W(r),cp(S[(r['name'].split('+')[0],0)],S[(r['name'].split('+')[1],r['h'])]))) for r in pairs)
print('all pairs',len(pairs),'interval upper',float(T),'target',float(F('5.14476e-7')))
# If dependency overestimation wider than target, use center+disk analytic Taylor
# bounding the overall deviation without rectangle term repeats. Exact arithmetic.
def midrad(w):
    # use exact rational enclosure from expanded endpoints.
    b=box(w)
    m=tuple((x+y)/2 for x,y in b)
    r=modulus_upper(tuple((-(y-x)/2,(y-x)/2) for x,y in b))
    return m,r
def cprod(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cmod(a):return modulus_upper(tuple((x,x) for x in a))
def dprod(a,b):
    x,r=a;y,s=b
    return cprod(x,y),cmod(x)*s+cmod(y)*r+r*s
def dcube(a):return dprod(dprod(a,a),a)
def dW(r):return dcube(dprod(midrad(r['A']),midrad(r['B'])))
D={ (r['name'],0 if r['kind']=='single' else 1):dW(r) for r in rows if r['kind'] in ['single','single_eps']}
T2=F(0)
for r in pairs:
    a,b=dW(r);x,y=dprod(D[(r['name'].split('+')[0],0)],D[(r['name'].split('+')[1],r['h'])])
    T2+=cmod(tuple(v-w for v,w in zip(a,x)))+b+y
print('disk upper',float(T2))
# exact decimal parse of archived reported bounds, and allow 1 last digit in
# binary64 serialization outward (conservative).
def val(path,k,direction):
    a=json.load(open(root/path))[k]
    return F(nextafter(a,direction))
fam=val('lineN8/logs/n8_cert_fam.json','Re_w_lower',-inf)
n0=val('lineN8/logs/n8_cert_near0.json','Re_w_lower',-inf)
z4=val('lineN9/logs/n9_cert_z0_e4.json','Re_w_lower',-inf)
e4=val('lineN9/logs/n9_cert_z0_e4s2.json','absw_upper',inf)
L=2*(fam+n0+z4-e4)
print('Lambda lower',float(L));assert L>F('6.238e-4')
L2=L-20*F(22,10**9)
print('charged exact',float(L2));assert F('6.2339e-4')<L2<F('6.234e-4')
