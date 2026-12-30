from fractions import Fraction as F
from math import comb, factorial
from decimal import Decimal as D, localcontext
import json
def need(test,s):
 if not test:raise RuntimeError(s)
# independent exact summation of a polynomial on integral ranges via telescoping falling binomial basis.
def power_sum(n,p):
 vals=[k**p for k in range(p+1)]
 coeff=[]
 while vals:
  coeff.append(vals[0]);vals=[vals[i+1]-vals[i] for i in range(len(vals)-1)]
 return sum(c*comb(n+1,j+1) for j,c in enumerate(coeff) if j+1<=n+1)-(1 if p==0 else 0)
def rawmom(q,l):
 d=F(5,q);res=F(0)
 for lo,hi,c in [(q//4,3*q//10,F(5,4)),(3*q//10,7*q//20,F(7,4))]:
  if hi<=lo: continue
  for r,coef in [(2,d*d),(1,-2*d*c),(0,c*c)]:
   res+=256*d**l*coef*(power_sum(hi,l+r)-power_sum(lo,l+r))
 return res
for q in (41,1681):
 for l in range(7):
  w=lambda t:max(F(0),F(4)-16*abs(t-F(3,2)))**2
  need(rawmom(q,l)==sum(w(F(5*k,q))*F(5*k,q)**l for k in range(q//4+1,7*q//20+1)),"independent falling differences sum")
n=33;N=41**n;b=F(N**3,10**160);nu=F(6603300-112,4000**2)
H=[]
for l in range(23):
 H.append(sum(F(1,41**(2*j))*(rawmom(41**(j+1),l)-(rawmom(41**j,l) if j else 0)) for j in range(n)))
def series(d):return sum((-nu*b)**l*H[l]/factorial(l) for l in range(d+1))
lower,upper=series(21),series(22);err=F(830,10**22) # 8.30e-20
need(F("16.3352308464803835982")<lower-err<upper+err<F("16.3352308464803835984"),"R33 directed endpoints")
for n0 in range(34,46):
 N0=41**n0;s=F(N0,10**80);b0=F(N0**3,10**160)
 need(s<=F(5,10**8) and b0>31911,"literal corridor")
 need(F(3150*n0+3,N0)<F(3,10**50),"all conductor")
 # e^-b/8 less than 2^-floor(b/8) because e>2; no massive exponential needed
 need(F(24,2**3000)<F(1,10**100) and b0/8>3000,"exp direct bound")
with localcontext() as ctx:
 ctx.prec=55
 print(json.dumps({"result":"PASS","source_sha256":"88a31de5e64f1d120c4814b7531f18ce74fed993aaccb612de70a10eed78b48f","n33_lower_polynomial":str(D(lower.numerator)/D(lower.denominator)),"n33_upper_polynomial":str(D(upper.numerator)/D(upper.denominator)),"n33_error_used":"8.30e-20","literal_levels_checked":12,"falling_difference_small_controls":14,"moment_orders":23},indent=2,sort_keys=True))
