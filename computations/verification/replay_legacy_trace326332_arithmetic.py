if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt,factorial,nextafter,inf
from pathlib import Path
from collections import defaultdict
import json
root=Path(__file__).resolve().parents[2]
D=10**24
def floor(x):return F((x*D).numerator//(x*D).denominator,D)
def ceil(x):return -floor(-x)
def sqrt_upper(x):return F(isqrt(x.numerator*D*D//x.denominator)+1,D)
def sqrt_lower(x):return F(isqrt(x.numerator*D*D//x.denominator),D)
def logsmall(t):
    y=(t-1)/(t+1);assert 0<=y<=F(1,3)
    a=2*sum(y**(2*k+1)/F(2*k+1) for k in range(70))
    return a,a+2*y**141/(141*(1-y*y))
ln2=logsmall(F(2))
def log(x):
    n=0
    while x>=2:x/=2;n+=1
    while x<1:x*=2;n-=1
    l,h=logsmall(x)
    return floor(l+n*(ln2[0] if n>=0 else ln2[1])),ceil(h+n*(ln2[1] if n>=0 else ln2[0]))
def exp_upper(x):
    assert 0<=x<=1
    a=sum(x**k/factorial(k) for k in range(13))
    return ceil(a+x**13/factorial(13)/(1-x/14))
def exp_lower(x):
    assert 0<=x<=1
    return floor(sum(x**k/factorial(k) for k in range(13)))
lamlo=3+2*sqrt_lower(F(2));lamhi=3+2*sqrt_upper(F(2))
def beta(r):
    return floor(2*log(1/r)[0]/log(lamhi)[1]),ceil(2*log(1/r)[1]/log(lamlo)[0])
# Prop F fixed-point shadowing arithmetic
d=F('.00169'); g=F('1.707107')
assert (1+sqrt_upper(F(2)))/(sqrt_lower(F(2)))<g
ex=F('1.01e-12')*10**10+4260*g*d*d
assert exp_upper(ex)<F('1.0314')
assert F('1.0314')*(F('167.214')*g*d+10**10*F('6.85e-16'))<F('.4976')
assert 2*sqrt_lower(F(2))*d*d*F('.502')**4>F('5.13e-7')
print('Prop F exact arithmetic PASS')
# Rate factors for shell law.
bs=[]
for rr in ['.2726','.28']:
    lo,hi=beta(F(rr));factor=exp_upper(ceil((hi-1)*ln2[1]))
    print('rho',rr,'beta upper',float(hi),'factor upper',float(factor))
    bs.append(factor)
# Recompute shell sum from deposited records with relative inflation and
# independent exact outgoing C bounds.
data=root/'evidence/executions/20261101/lineNgas/N20/logs'
old=root/'computations/verification/lineN15/logs/a_cert3.jsonl'
rows={}
for f in [old]+sorted(data.glob('a_cert_ext*.jsonl')):
    for l in f.open():
        rr=json.loads(l);rows[(rr['a'],rr['b'])]=rr
MODEL={(1,0),(0,1),(2,0),(0,2)}
S2=defaultdict(F)
for ab,r0 in rows.items():
    if ab in MODEL or r0['zr']>=4:continue
    S2[r0['j']]+=F(nextafter(r0['rArB2_up'],inf))*(1+F('1e-12'))
Cs={}
for j,s in S2.items():
    C=max(s*b**j for b in bs);Cs[j]=C
    assert C<F('4.36e-4') and (j<8 or C<F('5.9e-5'))
print('shell max all',float(max(Cs.values())),'j>=8',float(max(v for j,v in Cs.items() if j>=8)))
# Conditional KP arithmetic, given H1, logged core weights and span bound.
blo,bhi=beta(F('.28'));qhi=ceil(1/exp_lower(floor(F(3,2)*(blo-1)*ln2[0])))
assert qhi<F('.630056773')
spans={(r['a'],r['b']):r['span'] for r in map(json.loads,(root/'computations/verification/lineN14/logs/a_enum.jsonl').open())}
WS=defaultdict(F)
for ab,r0 in rows.items():
    if ab in MODEL or r0['zr']>=4 or r0['j']>12:continue
    length=spans[ab]+4
    WS[length]+=2*F(nextafter(r0['absw_up'],inf))*(1+F('1e-12'))
print('span keys',len(WS),min(WS),max(WS))
for Cstr,astr in [('.082','.0026925'),('.04','.0008660'),('.00088','.00000825'),('.00044','.00000649')]:
    C=F(Cstr);a=F(astr)
    S0fin=sum(w*exp_upper(a*l) for l,w in WS.items());S1fin=sum(w*l*exp_upper(a*l) for l,w in WS.items())
    r=ceil(qhi*exp_upper(2*a));assert r<1
    J=13
    geom=r**J/(1-r);geomj=r**J*(J-(J-1)*r)/(1-r)**2
    pref=2*C*sqrt_upper(C)*exp_upper(4*a)
    T0=pref*geom;T1=pref*(2*geomj+4*geom)
    S0=S0fin+T0;S1=S1fin+T1;lhs=S0+S1/5
    budget=F('6.23397e-4')-S0-F('5.0313e-6')
    print('C',Cstr,'a',astr,'S0 upper',float(S0),'lhs upper',float(lhs),'budget lower',float(budget))
    assert lhs<a and budget>0
    if C==F('.082'):assert budget>F('2.738e-4')
print('330/332 scalar arithmetic PASS with corrected 6.23397e-4')
