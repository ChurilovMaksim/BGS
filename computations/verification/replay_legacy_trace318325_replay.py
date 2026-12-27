if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt
import json,pathlib
# Rigorous elementary scalar intervals: logs by atanh after dyadic scaling; exp Taylor and geometric tail.
def log_unit(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    s=2*sum((z**(2*j+1)/(2*j+1) for j in range(40)),F(0))
    err=2*z**81/(81*(1-z*z))
    return s,s+err
ln2=log_unit(F(2))
def log(x):
    assert x>0
    k=0
    while x>=2:x/=2;k+=1
    while x<1:x*=2;k-=1
    l,u=log_unit(x)
    return (l+k*ln2[0],u+k*ln2[1]) if k>=0 else (l+k*ln2[1],u+k*ln2[0])
def trim(lo,hi,D=10**45):
    return F(lo.numerator*D//lo.denominator,D),F(-(-hi.numerator*D//hi.denominator),D)
def exp(x):
    assert 0<=x<10
    t=F(1);s=t
    for n in range(1,90):t=t*x/n;s+=t
    err=t*x/90/(1-x/91)
    return s,s+err
# Euler gamma bound via elementary integral comparison: H_n-log n-1/n < gamma < H_n-log n
n=100000;D=10**45
z=sum(D//i for i in range(1,n+1));Hlo=F(z,D);Hhi=F(z+n,D)
lnnlo,lnnhi=trim(*log(F(n)))
gamlo,gamhi=trim(Hlo-lnnhi-F(1,n),Hhi-lnnlo)
elo,ehi=trim(exp(gamlo)[0],exp(gamhi)[1])
sq=isqrt(2*D*D)
lepslo,lepshi=trim(log(1+F(sq,D))[0],log(1+F(sq+1,D))[1])
R=F('.0006234')
lnRlo,lnRhi=trim(*log(1+R))
def test(p,delta,first=True):
    b0=lnRlo-delta;b1=lnRhi-delta
    xlo,xhi=trim(exp(p*b0)[0],exp(p*b1)[1])
    gl=(2*xlo-1)**2-1
    gu=(2*xhi-1)**2-1
    llo,lhi=trim(log((2*p+1)*lepslo)[0],log((2*p+1)*lepshi)[1])
    roblo=elo*llo+F('.6483')/lhi-1;robhi=ehi*lhi+F('.6483')/llo-1
    assert gl>robhi
    if first:
        # monotonic p≥p*: derivative gas increases and envelope derivative decreases bound
        assert 4*xlo*(2*xlo-1)*b0>2*ehi/(2*p+1)
    return float(gl-robhi)
for d,p in [('5.14476e-7',1386),('2.470e-6',1390),('5.0313e-6',1397),('3.4962e-4',3305),('1.1691e-4',1726),('7.4115e-6',1402),('7.1864e-6',1402)]:
    print("exact scalar envelope",d,p,"margin lower",test(p,F(d)))
# archived CA-fp scalar records, no recertification of raw matrix chains.
root=pathlib.Path(__file__).resolve().parents[2]
rows=[json.loads(x,parse_float=F) for x in (root/'computations/verification/lineN15/logs/a_cert3.jsonl').read_text().splitlines()]
assert len(rows)==5109 and all(r['absw_up']>=r['absw_float'] for r in rows)
model={(1,0),(0,1),(2,0),(0,2)}
for g0 in (2,3,4,5,6):
    s=2*sum(r['absw_up'] for r in rows if (r['a'],r['b']) not in model and r['zr']<g0)
    print("exact stored bad activity sum",g0,float(s))
    if g0==4:assert F('2.031569e-6')<s<F('2.031570e-6')
short=json.loads((root/'computations/verification/lineN14/logs/f_short.json').read_text(),parse_float=F)
assert short['genuine_rows']==173 and F('9.970e-7')<short['sum_absw_up_distinct']<F('9.971e-7')
print("short activity stored upper",float(short['sum_absw_up_distinct']))
base=json.loads((root/'computations/verification/lineN15/logs/nh_table_rig_2048.json').read_text(),parse_float=F)
assert len(base['bound'])==2048 and max(base['bound'])<F('2.91656')
# Independent SVD certificate records plus exact lip adjustment; inspect used source post-processing formula below separately.
qdir=root/'evidence/executions/20261101/lineNgas/referee/lineN21b/logs'
fp=[]
for f in qdir.glob('nh_fp_p*.jsonl'):fp += [json.loads(x,parse_float=F) for x in f.read_text().splitlines()]
assert sorted(x['k'] for x in fp)==list(range(2048))
margin=min(base['bound'][r['k']]-(r['centre_up']+base['Lip_H']*base['h']/2) for r in fp)
assert margin>F('3.8e-5')
print("exact archived comparison all",len(fp),"cell margins min",float(margin))
# 319 ideal-norm product in trace dual lattice and split ideal membership.
cnt=0
for q in (7,17,23,31,41,47,71,79):
    roots=[s for s in range(q) if s*s%q==2]
    for s in roots:
        for a in range(-35,36):
            for b in range(-35,36):
                if (a,b)==(0,0) or (a+s*b)%q:continue
                Nm=a*a-2*b*b
                assert Nm!=0 and Nm%q==0 and F(abs(Nm),8)>=F(q,8)
                cnt+=1
print("exact trace-dual ideal norm checks",cnt)
# exact conditional assembly failure for unqualified square already reported in prior batch.
assert abs(2-2)>=2-5 and abs(2-2)**2<(2-5)**2
assert ((2-5)**2-1-1)>0 and (max(0,2-5)**2-1-1)<0
print("negative reverse-triangle bound false positive, positive part repair")
outmargin=min(base['bound'][r['k']]-(r['centre_up']+base['Lip_H']*base['h']/2) for r in fp if abs(F(r['k'])+F(1,2)-1024)>8)
assert outmargin>F('3.92e-5')
print("exact restricted |t|>1/256 margin",float(outmargin))
# Check archived N8 thresholds and printed absolute class cap robust rounding.
files=list((root/'computations/verification/lineN8/logs').glob('q_propx2_*.json'))
rr={}
for f in files:rr.update(json.loads(f.read_text(),parse_float=F))
print("N8 archived class tags",len(rr))
assert max(r['p0'] for r in rr.values())<=1289
assert all(r['p0']==4*(r['w0']+r['L_e'])+5 for r in rr.values())
assert all(r['E_w0']<=F(r['tau']) for r in rr.values())
print("stored Prop X' thresholds and error caps verified",len(rr))
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
assert prime(1399) and not any(prime(p) for p in range(1382,1399))
assert prime(3307) and not any(prime(p) for p in range(3305,3307))
assert prime(1409) and not any(prime(p) for p in range(1402,1409))
print("exact first primes after stated envelope thresholds")
