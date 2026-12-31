import numpy as np
import math
assert __debug__
rng=np.random.default_rng(20261231)
# Positive relative interval control on dyadic finite measures (synthetic, not actual h).
q=.72
for _ in range(120):
 m=np.ones(1)
 for j in range(8):
  p=rng.uniform(1-q,q,len(m));m=np.ravel(np.c_[m*p,m*(1-p)])
 assert abs(m.sum()-1)<1e-14
 for depth in range(1,9):
  blocks=m.reshape(2**depth,-1).sum(axis=1)
  assert blocks.max()<=q**depth+1e-14
print('PASS 120 dyadic relative mass trees')
# Ball porosity center/sign construction for arbitrary varying smooth monotone controls.
# Direct numerical hole verification at product points; not uniform actual leaf theorem.
count=0
for _ in range(500):
 signs=rng.choice([-1,1],4);coef=np.exp(rng.uniform(-2,2,4));curv=rng.uniform(-.1,.1,4)
 def f(t):return coef*(t+curv*t*t*t)
 center=rng.uniform(-.3,.3,4);delta=rng.uniform(.01,.1);baseline=rng.uniform(-.1,.1)
 q0=baseline-signs@f(center);Q=lambda x:q0+signs@f(x)
 M=f(center+delta)-f(center-delta);j=M.argmax();direction=(1 if baseline>=0 else -1)*signs[j]
 z=center.copy();z[j]+=direction*delta/2
 assert abs(Q(z))>=.18*M[j]
 eta=.01;eps=.08*M[j]
 for _ in range(25):
  v=rng.normal(size=4);v*=eta*delta*rng.random()/np.linalg.norm(v)
  assert np.linalg.norm(z+v-center)<delta and abs(Q(z+v))>eps
  count+=1
print('PASS maximal-oscillation ball hole fixtures',count)
# Signed line group imbalance test under arbitrary branch b_i monotonicity and amplitudes.
count=0
for _ in range(300):
 signs=rng.choice([-1,1],4);dominant=rng.integers(0,4);v=np.zeros(4);v[dominant]=1
 for i in range(4):
  if i!=dominant:v[i]=rng.uniform(.001,.01) if signs[i]!=signs[dominant] else rng.uniform(.001,1)
 slopes=rng.uniform(.7,1.3,4);curv=rng.uniform(-.03,.03,4)
 b=lambda t:slopes*(t+curv*t*t*t)
 for t in np.linspace(.5,1,20):
  assert signs[dominant]*(signs@b(v*t))>.2
  assert signs[dominant]*(signs@b(-v*t))<-.2
  count+=2
print('PASS signed imbalance half-shell fixtures',count)
# Adverse: exact signed pairing across two same velocities gives totally flat line.
for t in np.linspace(-1,1,31):assert (t+t**3)-(t+t**3)==0
print('PASS exact paired balance adverse')
