if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import random, math
import mpmath as mp
import numpy as np
import sympy as sp
mp.mp.dps=70
random.seed(2230812)
# Exact cluster covariance / whole drift stress. Include circular block rotations and near collisions.
checks=0; max_drift_gap=mp.mpf('-inf'); max_external=mp.mpf('-inf'); max_cov_err=mp.mpf('0')
for N in [3,5,11,21,41]:
  for r in range(2,min(N,10)+1):
    for _ in range(22):
      xs=sorted(mp.mpf(random.uniform(0,N)) for i in range(N));
      if _%3==0: xs[1]=xs[0]+mp.mpf('1e-30')
      start=random.randrange(N); ys=xs[start:]+[t+N for t in xs[:start]]; block=ys[:r]; external=ys[r:]; mean=sum(block)/r
      k=lambda t:mp.pi/N*mp.cot(mp.pi*t/N)
      inter=2*sum((x-y)*k(x-y) for i,x in enumerate(block) for y in block[i+1:]); ext=mp.mpf(0)
      for z in external:
        bs=[k(x-z) for x in block]
        cv=sum((x-mean)*b for x,b in zip(block,bs)); pair=sum((x-y)*(b-t) for x,b in zip(block,bs) for y,t in zip(block,bs))/(2*r)
        max_cov_err=max(max_cov_err,abs(cv-pair)); max_external=max(max_external,cv)
        if not (cv<=mp.mpf('1e-35')):
            raise RuntimeError('original finite predicate failed at line 21')
        ext+=2*cv
      drift=(r-1)+inter+ext; max_drift_gap=max(max_drift_gap,drift-(r*r-1));checks+=1
      if not (drift<=r*r-1+mp.mpf('1e-35')):
          raise RuntimeError('original finite predicate failed at line 23')
print('circular cluster cases',checks,'max external covariance',mp.nstr(max_external,9),'max covariance identity error',mp.nstr(max_cov_err,9),'max drift−cap',mp.nstr(max_drift_gap,9),'PASS')
# Finite matrix Taylor approximation bound; use quadrature weighted kernel and compare singular tail.
from math import comb
ns=256; ts=np.linspace(-.5,.5,ns); wx=np.ones(ns)/ns
for L in [1,3,7,10]:
    xx=np.linspace(-L/2,L/2,ns); y=2*np.pi*np.outer(xx,ts); A=np.exp(1j*y)*math.sqrt(L)/ns
    sv=np.linalg.svd(A,compute_uv=False)
    for k in [3,6,9,12,16]:
      P=np.zeros_like(A)
      for j in range(k): P+=(1j*y)**j/math.factorial(j)*math.sqrt(L)/ns
      err=np.linalg.norm(A-P,'fro')**2; bound=L*(np.pi*L/2)**(2*k)/math.factorial(k)**2
      if not (err<=bound*(1+1e-5)+1e-20):
          raise RuntimeError('original finite predicate failed at line 35')
      if not (np.sum(sv[k:]**2)<=err*(1+1e-6)+1e-20):
          raise RuntimeError('original finite predicate failed at line 36')
print('weighted Fourier matrix Taylor/singular tail checks 20 PASS')
# Gaussian cancellation plane wave (finite scalar symbolic checks for mixed signs).
s,S,v,l1,l2,x1,x2=sp.symbols('s S v l1 l2 x1 x2', real=True)
for e1,e2 in [(1,1),(1,-1),(-1,1),(-1,-1)]:
 g=sp.exp(l1*x1+l2*x2+sp.Rational(1,2)*(s*(e1*l1*l1+e2*l2*l2)+(v+e1*(S-s))*l1*l1+(v+e2*(S-s))*l2*l2))
 if not (sp.simplify(sp.diff(g,s))==0):
     raise RuntimeError('original finite predicate failed at line 42')
print('mixed Gaussian convolution symbolic cancellation 4 signatures PASS')
# Signed centroid cancellation scalar exact coefficient and gauge triple identity.
z1,z2,z3,z4,t=sp.symbols('z1 z2 z3 z4 t')
# restrict z4=z1+z2-z3; product numerator-denom leading terms cancel
num=(t-z1)*(t-z2);den=(t-z3)*(t-(z1+z2-z3))
if not (sp.expand(num-den).coeff(t,1)==0 and sp.expand(num-den).coeff(t,2)==0):
    raise RuntimeError('original finite predicate failed at line 48')
print('balanced rational 1/x cancellation symbolic PASS')
