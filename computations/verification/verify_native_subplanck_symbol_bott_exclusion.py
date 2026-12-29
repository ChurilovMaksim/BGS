if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from fractions import Fraction
import math,json
import mpmath as mp
mp.mp.dps=70
heat=0; exponents=0;wind=0;frames=0;product=0;extract=0
for l in range(13):
 for j in range(1,51):
  x=mp.mpf(j)/7
  a=1-mp.exp(-x)*sum(x**k/mp.factorial(k) for k in range(l+1))
  assert -mp.mpf('1e-66')<=a<=x**(l+1)/mp.factorial(l+1)+mp.mpf('1e-66')
  heat+=1
for d in range(2,81):
 for u in range((d-1)//2+1):
  delta=Fraction(u,d)
  k=1
  while k*(1-2*delta)<=delta:k+=1
  assert k*d>(2*k+1)*u
  assert -k+(2*k+1)*delta<0
  exponents+=1
for x in range(-80,81):
 for y in range(-80,81):
  for sig in (-1,1):
   if x==3*x+sig*2*y and y==sig*4*x+3*y: assert x==y==0
   wind+=1
rng=np.random.default_rng(20261229)
for N in (3,5,7,9,13,17,21,29):
 x=np.arange(N);g=sum(np.exp(-math.pi*(x+k*N)**2/N) for k in range(-4,5)); g/=np.linalg.norm(g)
 z=np.array([(a,b) for a in range(N) for b in range(N)])
 G=np.column_stack([np.exp(2j*np.pi*b*x/N)*np.roll(g,a) for a,b in z])
 V=G.conj().T/np.sqrt(N)
 assert np.linalg.norm(V.conj().T@V-np.eye(N),2)<1e-12
 P=V@V.conj().T
 assert np.max(np.abs(np.sum(abs(P)**2,axis=1)-1/N))<1e-12
 frames+=1
 def aw(s):return V.conj().T@(s[:,None]*V)
 for j in range(8):
  ka,kb=rng.integers(-3,4,(2,2))
  a=np.exp(2j*np.pi*(z@ka)/N);b=np.exp(2j*np.pi*(z@kb)/N)
  ca=abs(P*(a[None,:]-a[:,None])); cb=abs(P*(b[None,:]-b[:,None]))
  ba=np.sqrt(np.max(np.sum(ca,axis=1))*np.max(np.sum(ca,axis=0)))
  bb=np.sqrt(np.max(np.sum(cb,axis=1))*np.max(np.sum(cb,axis=0)))
  actual=np.linalg.norm(aw(a*b)-aw(a)@aw(b),2)
  assert actual<=ba*bb+1e-11
  product+=1
  expr=np.diag(G.conj().T@aw(a)@G)
  bound=np.sum(abs(G.conj().T@G)**2*abs(a[None,:]-a[:,None]),axis=1)/N
  assert np.max(abs(expr-a)-bound)<1e-11
  extract+=1
print(json.dumps(dict(status='PASS finite controls only',scalar_heat_remainders=heat,rational_decay_exponents=exponents,integer_winding_controls=wind,exact_finite_frame_replays=frames,frame_schur_product=product,coherent_extraction=extract),indent=2))
