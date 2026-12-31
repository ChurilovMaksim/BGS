import numpy as np,json
# Exact rational Cantor support lengths and complex polynomial surrogate primitive on intervals.
from fractions import Fraction as F
rng=np.random.default_rng(3112); cases=0; beta_checks=0; worst=0.;wrong=0
for n in range(1,10):
 I=[(F(0),F(1))]
 for _ in range(n):I=[z for a,b in I for z in [(a,a+(b-a)/3),(b-(b-a)/3,b)]]
 ell=sum(b-a for a,b in I); assert ell==F(2,3)**n
 for a in range(0,7):
  # integral of e^{2πias} on union; p(s,u)=e^{2πi(as+bu)}; derivative is exact
  b=int(rng.integers(1,12));u=float(rng.random())
  phase=np.exp(2j*np.pi*b*u)
  ints=[float(y-x) if a==0 else (np.exp(2j*np.pi*a*float(y))-np.exp(2j*np.pi*a*float(x)))/(2j*np.pi*a) for x,y in I]
  bn=phase*sum(ints)
  assert abs(bn)<=float(ell)+1e-12
  assert abs(2j*np.pi*b*bn)<=2*np.pi*b*float(ell)+1e-12
  points=np.linspace(0,1,73)
  vals=[]
  for s in points:
   part=0j
   for x,y in I:
    x,y=float(x),min(float(y),s)
    if y<=x:continue
    part+=y-x if a==0 else (np.exp(2j*np.pi*a*y)-np.exp(2j*np.pi*a*x))/(2j*np.pi*a)
   vals.append(phase*part-s*bn)
  vals=np.array(vals); assert abs(vals[0])+abs(vals[-1])<1e-12
  assert np.max(abs(vals))<=2*float(ell)+1e-12
  assert np.max(abs(2j*np.pi*b*vals))<=4*np.pi*b*float(ell)+1e-12
  if np.max(abs(2j*np.pi*b*vals))>2*float(ell):wrong+=1
  worst=max(worst,np.max(abs(vals))/float(ell));cases+=1
for K in [4,8,12,16]:
 for b0 in [.000001,.001,.1]:
  sigma=b0/(3*(K+1)); assert -b0+sigma*(K+1)<-b0/2;beta_checks+=1
print(json.dumps(dict(complex_cutoff_cases=cases,slow_exponents=beta_checks,wrong_derivative_factor_controls=wrong,max_primitive_over_length=worst)))
