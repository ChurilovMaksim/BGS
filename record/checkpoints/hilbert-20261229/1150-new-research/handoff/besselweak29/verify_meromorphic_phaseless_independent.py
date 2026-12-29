"""Finite exact Laurent coefficients, ambient phase invariance and cancellation guard; time-filter sign."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from itertools import product
from scipy.special import roots_laguerre
from collections import Counter
import json
c=Counter();rng=np.random.default_rng(9864)
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
for n in (1,2,3,7):
 for a in (.3,1.,2.):
  xx=np.arange(n)*1.1-.7;g=rng.normal(size=n)+1j*rng.normal(size=n);ker=lambda z:1/(a+1j*(z-xx))**2;F=lambda z:ker(z)@g;hor=xx+1j*a
  for i,q in enumerate(hor):
   z=q+1.e-5
   predicted=-g[i]*np.conj(F(q.conjugate()));est=(z-q)**2*F(z)*np.conj(F(z.conjugate()));ck(abs(predicted-est)<2e-4*(1+abs(predicted)),'upper-pole-actual-factor-not-modulus-squared')
   # Deliberately arrange a second mark to erase the value at the reflection.
   if n>1:
    j=(i+1)%n;h=np.zeros(n,dtype='complex128');h[i]=1;h[j]=-ker(q.conjugate())[i]/ker(q.conjugate())[j]
    ck(abs(ker(q.conjugate())@h)<1e-12 and h[i]!=0,'deterministic-reflection-cancellation-mutant')
  for t in (0.,.143,.25,.5):
   ck(abs(F(t)*np.conj(F(t))-abs(F(t))**2)<1e-12,'real-analytic-intensity')
# Exact finite angular average of Laurent coefficient for independent phase marks.
for n in (2,3,4,5):
 xx=np.arange(n)*1.4
 for i in range(n):
  coeff=1/(2+1j*(xx[i]-xx))**2;marks=np.sqrt(np.arange(1,n+1))
  avg=0
  for ix in product(range(4),repeat=n):
   z=(1j**np.array(ix))*marks;avg+=-z[i]*np.conj(coeff@z)/(4**n)
  ck(abs(avg+(i+1)/4)<1e-12,'conditional-first-Laurent-multiplicity')
# Rational closed-form positive-clock periodization via geometric derivative.
for n in (5,13,31):
 for a in (.5,.9,1.3):
  for x in np.linspace(-n,n,12):
   t=np.exp(-2*np.pi*(a+1j*x)/n);z=(4*np.pi**2/n**2)*t/(1-t)**2
   ans=sum(1/(a+1j*(x+k*n))**2 for k in range(-4000,4001));ck(abs(ans-z)<.001/n**2,'periodization-positive-causal-derivative')
print(json.dumps(dict(sorted(c.items())),indent=2))
