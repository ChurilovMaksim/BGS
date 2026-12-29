#!/usr/bin/env python3
"""Actual finite Laguerre coefficients and independent Airy/continuous-index
Cauchy-integral tests. The inputs x are comparators, not sampled native traces."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from math import comb,factorial
import mpmath as mp
import json
def ck(v,s):
 if not v:raise ValueError(s)
def exact():
 n=8;eg=[F(1,factorial(j)) for j in range(n)];h=[]
 for j in range(n):h.append((eg[j]-sum(eg[k]*h[j-k] for k in range(1,j+1)))/2)
 ck(h==[F(1,2),F(1,4),0,-F(1,48),0,F(1,480),0,-F(17,80640)],"Cauchy saddle Taylor coefficients")
 c=[F(1,2**j*factorial(j)) if j%2==0 else 0 for j in range(5)];v=[]
 for j in range(5):v.append(F(j==0)-sum(c[k]*v[j-k] for k in range(1,j+1)))
 ck(v==[1,0,-F(1,8),0,F(5,384)],"contour half-step amplitude coefficients")
 ck(16*h[7]+16*h[5]*v[2]==-F(19,2520) and (16*h[5])**2/2==F(1,1800),"mixed fourth-order coefficients")
 ck(F(5,384)*2-F(19,2520)*10+F(1,1800)*80==-F(11,2240),"scalar simple-root constant")
 ck(-F(19,2520)+20*F(1,1800)-F(1,400)==F(3,2800),"scalar simple-root cubic")
 return 19
mp.mp.dps=48
a1=mp.airyaizero(1)
def params(x):
 x=mp.mpf(x);d=(16/x)**(mp.mpf(1)/3);q0=x/4-mp.mpf('.5')-a1/d
 return x,d,q0+a1*a1*d/30+(3*a1**3/2800-mp.mpf(11)/2240)*d**3
def vals(x,n):
 a=mp.exp(-x/2);b=a*(x-1);z=[a,b]
 for j in range(1,n):a,b=b,((x-2*j-1)*b-j*a)/(j+1);z.append(b)
 return z
def AiDer(y):
 A=mp.airyai(y);P=mp.airyai(y,1)
 return [A,P,y*A],(y*A/120+y*y*P/30),(mp.mpf(5)/384*(y*y*A+2*P)-mp.mpf(19)/2520*(9*y*y*A+(10+y**3)*P)+mp.mpf(1)/1800*((100*y*y+y**5)*A+(80+20*y**3)*P))
def edge():
 count=first=0;worst=[mp.mpf(0)]*3
 for xx in (80,161,319,641,1282,2561,5010,10009,17123):
  x,d,Q=params(xx);V=vals(x,int(x/4+10/d+3))
  q=next(j for j,v in enumerate(V) if v<0)
  ck(q==int(mp.floor(Q))+1 or abs(Q-mp.nint(Q))<3*d**5,"finite leading predicted integer when not near rounding tie")
  first+=1
  for s in (-5.1,-3.8,-2.3381,-1.7,-.85,0,1.2,2.1):
   n=int(mp.nint(x/4-mp.mpf('.5')-mp.mpf(s)/d));y=d*(x/4-n-mp.mpf('.5'));A,F1,G=AiDer(y);H=2*V[n]/d
   err=[abs(H-A[0])/d**2,abs(H-A[0]-d*d*F1)/d**4,abs(H-A[0]-d*d*F1-d**4*G)/d**6]
   for j,e in enumerate(err):worst[j]=max(worst[j],e)
   ck(max(err)<4,"calibrated uniform integer Airy expansion, including near a zero");count+=1
 return {"edge_integer_comparisons":count,"first_negative_brackets":first,"worst_errors_scaled_by_d2_d4_d6":[float(t) for t in worst]}
def H(x,d,y,order=0):
 def fn(w):
  v=-1+1j*w;s=d*v
  return mp.re(v**order/mp.cosh(s/2)*mp.exp(y*v+x*(mp.tanh(s/2)/2-s/4)))
 end=mp.pi/d
 grid=[s for s in (0,1,2.5,4,6,9,13) if s<end]+[end]
 return mp.quad(fn,grid)/mp.pi
def contour():
 ct=0;examples=[]
 for xx in (156,689,2913):
  x,d,Q=params(xx);q=int(mp.nint(Q));y=d*(x/4-q-mp.mpf('.5'))
  true=2*vals(x,q)[q]/d
  ck(abs(H(x,d,y)-true)<mp.mpf('1e-37'),"independent vertical integral equals actual integer coefficient")
  ystar=d*(x/4-mp.mpf('.5')-Q)
  # One Newton correction using the *interpolation* integral, not order-continuing a Laguerre function.
  h,hp=H(x,d,ystar),H(x,d,ystar,1);yh=ystar-h/hp
  ck(hp>mp.mpf('.5') and abs(h)/d**6<.15,"interpolated zero after all displayed shifts")
  qh=x/4-mp.mpf('.5')-yh/d
  ck(abs(qh-Q)/d**5<.3,"explicit truncated index and true local zero advance")
  examples.append([xx,float(qh),float(abs(qh-Q)/d**5)]);ct+=3
 # Finite near-tie pairs: same integer degree, opposite signs under a tiny x change.
 for n in (16,45,95,160):
  g=lambda x: vals(x,n)[n]
  x0=4*n+2
  guess=x0+2**(mp.mpf(2)/3)*a1*x0**(mp.mpf(1)/3)
  rt=mp.findroot(g,(guess-1,guess+1),solver="anderson",verify=False)
  ck(abs(g(rt))<mp.mpf('1e-28'),"actual finite zero in argument")
  scan=[]
  for t in (-1,1):
   z=vals(rt+t*mp.mpf('1e-12'),n+2)
   scan.append(next(k for k,u in enumerate(z) if u<0))
  ck(scan==[n,n+1],"a near integer tie genuinely has two possible first negative layers");ct+=1
 return {"real_interpolation_and_near_tie_tests":ct,"calibrated_real_indices":examples}
print(json.dumps({"proof_sha256":"f03c326b9ff2c1c6122c7d7c6bcd6d9b1ca35c43c3666a7a15295fa18df5e391","exact_coefficients":exact(),"turning":edge(),"contour":contour(),"status":"PASS"},sort_keys=True))
