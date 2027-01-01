#!/usr/bin/env python3
from fractions import Fraction as F
import random,json,math
from pathlib import Path
rng=random.Random(920)
out={'status':'PASS','distinct_duration_lists':0,'total_angle_gate':0,'cone_calibration':0,'summable_recovery':0,'scale_log_checks':0}
for _ in range(500):
 k=rng.randint(2,180);L=rng.randint(10*k*k,30*k*k)
 a,rem=divmod(L-k*(k-1)//2,k)
 ds=[a+i+int(i>=k-rem) for i in range(k)]
 assert len(set(ds))==k and sum(ds)==L and min(ds)*2*k>=L and max(ds)*k<=2*L
 out['distinct_duration_lists']+=1
# Given any (potentially large) other-angle sum, one conditional angle
# exactly fills same cone fraction; no per-slot wedge penalty.
for _ in range(500):
 q=rng.randrange(16,256)*4;k=rng.randint(2,300)
 others=sum(rng.randrange(q) for _ in range(k-1))
 zeta=rng.randrange(q);width=rng.randrange(1,q//8)
 count=sum(1 for a in range(q) if (a+others-zeta)%q<width)
 assert count==width
 out['total_angle_gate']+=1
for _ in range(500):
 k=rng.randint(2,30);base=3**k;A,B,C,E=[F(rng.randint(2,9)*base,rng.randint(1,2)) for _ in range(4)]
 kap=F(base,3);den=A*E+B*C
 lp,lm=kap*E/den,kap*B/den
 assert 0<lp<=1 and 0<lm<=1 and lp*A+lm*C==kap and lp*B-lm*E==0
 out['cone_calibration']+=1
for K in (4,10,100,1000):
 # candidate count <=4k and subset bound <=(4e)^k <12^k;
 # normalization 4 k^3 12^k absorbs cyclic starting k.
 s=F(0)
 for k in range(2,K+1):
  assert math.comb(4*k,k)<=12**k
  s+=F(k*math.comb(4*k,k),4*k**3*12**k)
 assert s<1
 out['summable_recovery']+=1
# Symbolic asymptotic guard ratios evaluated at log N to avoid overflow.
for A in (6,7,9):
 for logN in (30,60,120,240,480,1000,10000):
  # D=√N log^A N; k<=3.5 N/D: k logN/J <=3.5 logN^(1-A).
  assert 3.5*logN**(1-A)<1e-5
  assert 12.25*logN**(-2*A)<1e-5 # k²/N
  assert logN**(-A)<1e-5       # J/D
  # Delta^2=R²/D, N Delta² huge in large N, omitted finite onset.
  logND2=logN/2-A*math.log(logN)+2*math.log(math.log(logN))
  if logN>=240:assert logND2>0
  out['scale_log_checks']+=1
out['scope']='finite combinatorial/scale controls only, not independent dynamical orbit geometry'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
