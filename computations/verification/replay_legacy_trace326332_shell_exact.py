if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import nextafter,inf
import json
root=Path(__file__).resolve().parents[2]
data=root/'evidence/executions/20261101/lineNgas/N20/logs'
old=root/'computations/verification/lineN15/logs/a_cert3.jsonl'
MODEL={(1,0),(0,1),(2,0),(0,2)}
rows={}
for f in [old]+sorted(data.glob('a_cert_ext*.jsonl')):
    for l in f.open():
        r=json.loads(l);ab=(r['a'],r['b'])
        assert ab not in rows
        rows[ab]=r
def sg(x,y):
    if not x:return (y>0)-(y<0)
    if not y:return (x>0)-(x<0)
    if (x>0)==(y>0):return 1 if x>0 else -1
    if x*x>2*y*y:return 1 if x>0 else -1
    return 1 if y>0 else -1
def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def sc(a,k):return a[0]*k,a[1]*k
def add(a,b):return a[0]+b[0],a[1]+b[1]
# For all j<=14, |a+b sqrt2|<sqrt(λ 2^15)<438;
# |a-b sqrt2|<=a+b sqrt2. Hence |a|<438, |b|<310.
allreps=set()
for a in range(-440,441):
  for b in range(-311,312):
    N=abs(a*a-2*b*b)
    if not 1<=N<2**15:continue
    x=(a,b);y=(a,-b)
    if sg(*x)<=0:continue
    if sg(*y)<0:y=sc(y,-1)
    if sg(*sub(x,y))<0 or sg(*sub(x,mul((3,2),y)))>=0:continue
    allreps.add((a,b))
print('exact reps',len(allreps),'logged',len(rows),'missing',len(allreps-set(rows)),'extra',len(set(rows)-allreps))
assert allreps==set(rows)
# Exact epsilon-chain using quadratic ring, denom 4.
powm={0:(1,0)};powp={0:(1,0)}
for k in range(1,41):
    powm[k]=mul(powm[k-1],(-1,1)) # eps^-1
    powp[k]=mul(powp[k-1],(1,-1)) # eps conjugate
def red4(x):
    # exact floor((x+2)/4), approximate seed then adjust with integer sign.
    a,b=x; j=round((a+b*2**.5)/4)
    while sg(a-4*j+2,b)<0:j-=1
    while sg(a-4*j-2,b)>=0:j+=1
    return (a-4*j,b)
def digitgap(a,b):
    mu=(2*b,a);mc=(2*b,-a)
    tau={}
    for k in range(-36,37):
        x=mul(mu,powm[-k]) if k<=0 else sc(mul(mc,powp[k]),-1)
        tau[k]=red4(x)
        if abs(k)>=30:
            assert sg(tau[k][0]-1,tau[k][1])<0 and sg(tau[k][0]+1,tau[k][1])>0
    nz=[]
    for k in range(-34,37):
        d=sub(sub(tau[k],sc(tau[k-1],2)),tau[k-2]);assert d[1]==0 and d[0]%4==0
        if d[0]:nz.append(k)
    return max([0]+[y-x-1 for x,y in zip(nz,nz[1:])]),(nz[-1]-nz[0]+1 if nz else 0)
bad=Counter(); S2=defaultdict(F);Sw=defaultdict(F);dis=[];span=[]
for ab,r in rows.items():
    j=abs(ab[0]**2-2*ab[1]**2).bit_length()-1
    assert j==r['j'];zr,sp=digitgap(*ab)
    if zr!=r['zr']:dis.append((ab,j,zr,r['zr']))
    if 'span' in r and sp!=r['span']:span.append((ab,j,sp,r['span']))
    assert (zr<4)==(r['zr']<4)
    if ab in MODEL or zr>=4:continue
    bad[j]+=1
    # rArB2_up computed as rounded product^2; allow relative 1e-12.
    # For N20 ext rows with explicit absA/B up, independently multiply with
    # 4 ulps each then square, preserve conservative bound.
    v=F(nextafter(r['rArB2_up'],inf))*(1+F('1e-12'))
    if 'absA_up' in r:
        z=F(nextafter(r['absA_up'],inf))*F(nextafter(r['absB_up'],inf))
        v=max(v,z*z)
    S2[j]+=v;Sw[j]+=F(nextafter(r['absw_up'],inf))*(1+F('1e-12'))
print('zr mismatches',len(dis),'span mismatches',len(span),'samples',dis[:5],span[:5])
for j in sorted(bad):print(j,bad[j],float(S2[j]),float(Sw[j]))
# Confirm registered upper margins using q/rate factors, conservative rational
# 2^(beta(.2726)-1)<1.388? inspect and use safe exact upper.
# beta=2 ln(1/.2726)/ln λ. Compute factor upper via rational power (below).
