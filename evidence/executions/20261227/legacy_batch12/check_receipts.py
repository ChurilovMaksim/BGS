import json,glob
from pathlib import Path
from fractions import Fraction
root=Path('/tmp/bgs-audit-main/computations/verification/lineB/second_reader')
iv=json.load(open(root/'code/b1_intervals.json'))
fs=sorted((root/'logs/b1/out').glob('iv_*.jsonl'));assert len(fs)==len(iv)==93
mxr=Fraction(0); mxC=Fraction(0);prev=None;slack=None
for i,(p,(a,b)) in enumerate(zip(fs,iv)):
 rows=[json.loads(l) for l in open(p)];r=rows[:-1];s=rows[-1]
 assert len(r)==4 and {x['a'] for x in r}==set(range(4)) and all(x['valid'] for x in r)
 assert s['e0']==a and s['e1']==b and (prev is None or prev==a);prev=b
 rho=max(Fraction(x['rho']) for x in r)+Fraction(1,10**7)
 C=sum(Fraction(x['C']) for x in r)*(1+Fraction(1,10**6))
 assert rho<Fraction('0.999820') and C<Fraction('14300000')
 mxr=max(mxr,rho); mxC=max(mxC,C)
 balls=[]
 for j in range(24):
  lo=Fraction(a)+(Fraction(b)-Fraction(a))*j/24
  hi=Fraction(a)+(Fraction(b)-Fraction(a))*(j+1)/24
  mid=Fraction(float((lo+hi)/2));rad=Fraction(float((hi-lo)/2)*(1+1e-12)+1e-30)
  ss=min(lo-mid+rad,mid+rad-hi); balls.append((mid-rad,mid+rad))
  slack=ss if slack is None else min(slack,ss)
 cur=Fraction(a)
 for lo,hi in sorted(balls):
  assert lo<=cur,(i,lo-cur)
  cur=max(cur,hi)
 assert cur>=Fraction(b),(i,Fraction(b)-cur)
print('all historical 93*4 valid; exact padded maxima',float(mxr),float(mxC),'exact balls',93*24,'min slack',float(slack))
