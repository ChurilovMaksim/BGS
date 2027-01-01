if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import product
import json
from math import sin,cos
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
EXPECT='d70a8314b0d90b19c290e0f2b2ba1d633415d4747d269f4bec87e5aced419f69'
def pulse(x):
 if x<=1:return 0.
 if x>=2:return 1.
 y=x-1;return 6*y**5-15*y**4+10*y**3
def pulse1(x):
 if x<=1 or x>=2:return 0.
 y=x-1;return 30*y*y*(y-1)**2
def pulse2(x):
 if x<=1 or x>=2:return 0.
 y=x-1;return 60*y*(2*y*y-3*y+1)
def q(u,s):return 1+.13*sin(u)*cos(s)+.05*cos(2*u)*sin(s)
def xi(u,s):return u+.13*(1-cos(u))*cos(s)+.025*sin(2*u)*sin(s)
def inv(t,s):return brentq(lambda u:xi(u,s)-t,-12,12,xtol=1e-14)
def main():
 p=Path(__file__).parent.parent/'early_kac/packet/native_canonical_diameter_all_cycle_fixed_fraction_signed_compensation.md';sha=sha256(p.read_bytes()).hexdigest()
 # source may receive scope-only citation change; independent controls parameterize unchanged Eq(2)-(5)
 assert sha==EXPECT,sha
 counts=Counter();errors=Counter();r=np.random.default_rng(20270101)
 for deg in (2,3,4,8,12,30,71):
  for trial in range(13):
   marks=r.uniform(-1.3,1.3,deg);v=marks[0];s=r.uniform(-1,1);lam=r.uniform(5,6);B=r.uniform(.8,1.2);chi=r.uniform(.1,.9);lo=min(marks);hi=max(marks);R=xi(hi,s)-xi(lo,s);D=R/B;actual=chi*(pulse(lam*D)-pulse(D));breaks=[B/lam,2*B/lam,B,2*B]
   f1=lambda t:chi*(lam/B*pulse1(lam*t/B)-1/B*pulse1(t/B));f2=lambda t:chi*((lam/B)**2*pulse2(lam*t/B)-(1/B)**2*pulse2(t/B));upper=3*B
   cake=quad(lambda t:f2(t)*max(t-R,0),0,upper,points=sorted(set(breaks+[R])) if R<upper else breaks,epsabs=1e-10)[0];err=abs(cake-actual);assert err<1e-9;errors['signed_layer_cake']=max(errors['signed_layer_cake'],err);counts['exact_layer_cake_integration']+=1
   # independently change endpoints a,b; integrate b by analytic derivative in u then a by exact Jacobian quadrature.
   amin=inv(xi(hi,s)-upper,s);bk=[inv(xi(hi,s)-t,s) for t in breaks if xi(hi,s)-t<=xi(lo,s) and xi(hi,s)-t>=xi(amin,s)]
   val=quad(lambda a:-q(a,s)*f1(xi(hi,s)-xi(a,s)),amin,lo,points=bk,epsabs=1e-10)[0] if amin<=lo else 0;err2=abs(actual-val);assert err2<1e-9;errors['endpoint_change_jacobian']=max(errors['endpoint_change_jacobian'],err2);counts['physical_endpoint_layer_cake']+=1
   for t in (.1,.4,.8,1.2,2.4):
    xx1=xi(hi,s)-t;xx2=xi(lo,s);w=max(xx2-xx1,0);count=0
    if xx2>=xx1:
      x=(xx1+xx2)/2;a=inv(x,s);b=inv(x+t,s);assert all(a-1e-13<=u<=b+1e-13 for u in marks);assert w>=0;counts['exact_same_interval_mask']+=1
   # pulse telescope uses exact diameter multiplicative covariance, not absolute anchored maximum
   d0=D/10000;sume=0;curr=d0
   for j in range(14):
    c=r.uniform(5,6);w=pulse(c*curr)-pulse(curr);assert w>=-1e-14;sume+=w;curr*=c
   assert abs(sume-(pulse(curr)-pulse(d0)))<2e-15 and sume<=1+1e-15;counts['diameter_exact_slide']+=1
 # Occupied bins + first index forms a unique product mask for every tuple, even q>M.
 for M,deg in ((2,9),(3,7),(4,6),(5,5)):
  patterns={}
  for word in product(range(M),repeat=deg):
   first={b:word.index(b) for b in sorted(set(word))};key=tuple(first.items());patterns.setdefault(key,0);patterns[key]+=1
   for i,x in enumerate(word):assert x in first and first[x]<=i and all(x==b for b,j in first.items() if j==i);counts['bin_product_pattern']+=1
  assert len(patterns)<=(1+deg)**M
  for key,n in patterns.items():
   d=dict(key);n0=1
   for i in range(deg):
    mask={b for b,j in d.items() if j<=i};forced=[b for b,j in d.items() if j==i]
    if forced:mask=set(forced)
    n0*=len(mask)
   assert n0==n;counts['exact_pattern_product_count']+=1
 # Flat hard stable gate adverse and smooth compact-support gate contrast at separated endpoints.
 for K in (30,60,120,240):
  # q=1; two smooth pulse edges, integrate one-dimensional difference density on I=[0,1].
  wt=lambda d:2*(1-d)*(pulse(5*d)-pulse(d));hard=quad(lambda d:wt(d)*(2-2*cos(K*d))/(d*d),.2,1,epsabs=1e-10)[0];limit=quad(lambda d:2*wt(d)/(d*d),.2,1,epsabs=1e-12)[0];assert hard>limit*.5
  # stable gate b=sin^2(pi s) has vanishing endpoints; its b^2 derivative is smooth with integrable derivatives.
  def gate(d):return quad(lambda t:sin(np.pi*t)**4*cos(K*d*t),0,1,epsabs=1e-10)[0]+1j*quad(lambda t:sin(np.pi*t)**4*sin(K*d*t),0,1,epsabs=1e-10)[0]
  ss=max(abs(K*gate(d)) for d in (.25,.4,.6,.81));counts['gated_nonlocal_flat_control']+=4
  if K>=120:assert ss<.8
  counts['hard_boundary_adverse']+=1
 print(json.dumps({'status':'PASS' ,'source':sha,'counts':dict(counts),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
