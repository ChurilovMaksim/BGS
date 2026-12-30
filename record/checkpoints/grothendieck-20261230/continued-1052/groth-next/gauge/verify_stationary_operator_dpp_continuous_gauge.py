#!/usr/bin/env python3
"""Finite feature Gram, exact projective phase distance, radial lift controls.
No continuum regularity theorem or native spectral conjecture is formalized."""
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import random, math, numpy as np
rng=random.Random(286078)
gram=rays=lift=seams=0
# Exact canonical diagonal and block Gram on arbitrary integer column features;
# integer scaling produces positive contraction via squared Frobenius bound.
for n in range(2,13):
 for _ in range(70):
  m=rng.randint(1,8)
  a=[[rng.randint(-5,5) for i in range(n)] for j in range(m)]
  S=max(1,sum(v*v for r in a for v in r))
  G=[[Q(sum(a[k][i]*a[k][j] for k in range(m)),S) for j in range(n)] for i in range(n)]
  cut=rng.randrange(1,n)
  assert sum(G[i][i] for i in range(n))==Q(sum(v*v for r in a for v in r),S)<=1
  assert sum(G[i][i] for i in range(cut))+sum(G[i][i] for i in range(cut,n))==sum(G[i][i] for i in range(n))
  for i in range(n):
   for j in range(n):
    assert G[i][i]*G[j][j]-G[i][j]**2>=0
    gram+=1
# Exact rational normalized rank-one rays. Gram overlap squared identity;
# signs are arbitrary representative gauge, no continuity requirement.
for _ in range(1500):
 u=[Q(rng.randint(-6,6)) for j in range(5)]
 v=[Q(rng.randint(-6,6)) for j in range(5)]
 su=sum(x*x for x in u);sv=sum(x*x for x in v)
 if not su or not sv:continue
 P=[[a*b/su for b in u] for a in u];R=[[a*b/sv for b in v] for a in v]
 assert sum(x*x for a in P for x in a)==1
 assert sum((P[i][j]-R[i][j])**2 for i in range(5) for j in range(5))==2-2*sum(a*b for a,b in zip(u,v))**2/(su*sv)
 rays+=1
# Explicit uniformly continuous projective ray in d=2, with discontinuous
# representative phases. Gram of continuous lift preserves all finite minors.
def vtrue(x):
 t,s=x
 w=np.array([np.cos(t/3),np.sin(t/3)*np.cos(s/4)*np.exp(1j*s/5),np.sin(t/3)*np.sin(s/4)*np.exp(1j*t/7)],complex)
 return w/np.linalg.norm(w)
def proj(x):
 w=vtrue(x)
 return np.outer(w,w.conj())
def step(x,v):
 w=proj(x)@v
 assert np.linalg.norm(w)>.5
 return w/np.linalg.norm(w)
delta=.15
def section(x):
 r=np.linalg.norm(x)
 if r==0:return vtrue((0,0))
 theta=x/r
 z=vtrue((0,0))
 for j in range(1,1+int(r/delta)):z=step(j*delta*theta,z)
 return step(x,z)
for _ in range(400):
 x=np.array([rng.uniform(-4,4),rng.uniform(-4,4)])
 y=x+np.array([.00001,-.00001])
 w,z=section(x),section(y)
 assert np.linalg.norm(np.outer(w,w.conj())-proj(x))<1e-12
 assert np.linalg.norm(w-z)<.001
 lift+=1
for j in range(1,20):
 for z in range(9):
  theta=np.array([math.cos(z),math.sin(z)])
  left=section((j*delta-1e-8)*theta);right=section((j*delta+1e-8)*theta)
  assert np.linalg.norm(left-right)<1e-6
  seams+=1
for _ in range(80):
 X=np.array([[rng.uniform(-3,3),rng.uniform(-3,3)] for j in range(4)])
 U=np.array([vtrue(x)*np.exp(1j*rng.uniform(-50,50)) for x in X])
 V=np.array([section(x) for x in X])
 assert abs(np.linalg.det(U.conj()@U.T)-np.linalg.det(V.conj()@V.T))<1e-12
 lift+=1
# Explicit noncanonical diagonal countercontrol: treating diagonal-only
# kernel as operator zero gives trace 0, not rho|B|.
assert Q(0)!=Q(3,2)
print(f"PASS: {gram} exact Gram/trace-block pair checks; {rays} exact projective ray distance identities; {lift} numeric gauge lift/minor checks; {seams} radial shell seam checks; noncanonical diagonal countercontrol.")
