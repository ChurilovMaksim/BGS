if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict
from pathlib import Path
from decimal import Decimal
import json
ROOT=Path(__file__).resolve().parents[2]
def loadlines(p):
 return [json.loads(l,parse_float=Decimal) for l in open(p)]
def expup(x,n=32):
 assert 0<=x<=4
 t=F(1);s=t
 for i in range(1,n+1):
  t=t*x/i;s+=t
 return s+t*x/(n+1)/(1-x/(n+2))
def log_bounds(x,n=160):
 assert x>=1
 k=0
 while x>=2:x/=2;k+=1
 def ser(y):
  z=(y-1)/(y+1); t=z;s=F(0)
  for i in range(n):
   s+=2*t/(2*i+1);t*=z*z
  return s,s+2*t/((2*n+1)*(1-z*z))
 a,b=ser(x);c,d=ser(F(2))
 return a+k*c,b+k*d
def sqrtup(x,D=10**15):return F(isqrt(x.numerator*D*D//x.denominator)+1,D)
# Certify coarse rational theta,q upper bounds.
epslo=F(1)+F(1414213562373094,10**15); epshi=F(1)+F(1414213562373096,10**15)
ln2=log_bounds(F(2));le=log_bounds(epslo)[0],log_bounds(epshi)[1]
theta=F(78644,100000)
assert ln2[1]/le[0]<theta
beta_lo=log_bounds(F(25,7))[0]/le[1]
# log q =1.5*(1-beta)*ln2; negative coefficient, use ln2 lower for upper
assert beta_lo>1
lnq_up=F(3,2)*(1-beta_lo)*ln2[0]
q=F(630057,1000000)
assert log_bounds(1/q)[1] < -lnq_up
span={(r['a'],r['b']):r['span'] for r in loadlines(ROOT/'computations/verification/lineN_span/logs/span_census_J16.jsonl')}
rows=loadlines(ROOT/'computations/verification/lineN15/logs/a_cert3.jsonl')
for f in sorted((ROOT/'evidence/executions/20261101/lineNgas/N20/logs').glob('a_cert_ext*.jsonl')):
 rows+= [r for r in loadlines(f) if not r.get('coded')]
MODELS={(1,0),(0,1),(2,0),(0,2)}
def sums(C,J0,a,kap):
 WS=defaultdict(F)
 seen=set()
 for r in rows:
  ab=(r['a'],r['b'])
  if r['j']>J0 or ab in MODELS or r['zr']>=4:continue
  assert ab not in seen;seen.add(ab)
  WS[span[ab]+4]+=F(r['absw_up'])
 s=s1=F(0)
 for L,w in WS.items():
  v=2*w*expup(a*L+kap*(L+7))*F(1000000001,10**9)
  s+=v;s1+=L*v
 # tail bound L <= theta*j+7, a+kap exponent; q ratio upper.
 r=q*expup(theta*(a+kap));assert r<1
 j=J0+1; pref=2*C*sqrtup(C)*expup((a+kap)*7+7*kap)
 g=r**j/(1-r);gj=r**j*(j-(j-1)*r)/(1-r)**2
 s+=pref*g;s1+=pref*(theta*gj+7*g)
 return s,s1
for a,kap,cp,C,J in [(F('.004410'),F('.001113'),F('.00263'),F('.082'),12),
 (F('.004410'),F('.001113'),F('.00264'),F('.082'),12),
 (F('.002672'),F('.001089'),F('.00259'),F('.00088'),12)]:
 S,S1=sums(C,J,a,kap); M=F('.00103')
 bM=7*(cp+a+S)+S1
 U=M*expup(bM)
 ok1=F(12,5)*U<=cp
 ok2=expup(7*cp)*U<=kap
 ok3=S+(S1+12*kap)/5<=a
 assert ok1 and ok2 and ok3
 print(float(a),float(kap),float(cp),float(S),float(S1),float(F(12,5)*U),float(expup(7*cp)*U),float(S+(S1+12*kap)/5), ok1,ok2,ok3)
