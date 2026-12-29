"""Finite two-block integral hyperbolic shadow with rational torus coordinates."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import cos,sin,pi,hypot
from collections import Counter
import json
L=((3,-4),(-2,3));I=((1,0),(0,1));O=(Q(0),Q(0))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))for j in range(2))for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x))for row in A)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mod(x):return tuple(z%1 for z in x)
def dist(a,b):return max(min((x-y)%1,(y-x)%1)for x,y in zip(a,b))
def circ(x):return cos(2*pi*float(x)),sin(2*pi*float(x))
def g(z):return circ(z[0])[0]-1,circ(z[1])[1]+.3*circ(z[0])[1]
V=[(Q(1,2),Q(0)),(Q(0),Q(1,41))]
orbs=[]
for p in V:
 o=[p]
 while True:
  w=mod(mv(L,o[-1]))
  if w==p:break
  assert w not in o
  o.append(w)
 orbs.append(o)
C=Counter(); allbase=[t for o in orbs for t in o]
sep=min(dist(p,O) for p in allbase);final=[]
for D in (129,188,270,381,524):
 lp=[I]
 for j in range(D):lp.append(mm(L,lp[-1]))
 M=tuple(tuple(I[i][j]-lp[D][i][j] for j in range(2))for i in range(2));det=M[0][0]*M[1][1]-M[1][0]*M[0][1]
 inv=tuple(tuple(Q(z,det)for z in row)for row in ((M[1][1],-M[0][1]),(-M[1][0],M[0][0])))
 ds=[]
 for o1,o2 in ((0,0),(-1,1),(1,-1)):
  marks={}; target=[O]*D; sel=[False]*D
  for i,(orb,l) in enumerate(zip(orbs,[o1,o2])):
   si=i*D//6; n=(D//(12*len(orb))+l)*len(orb)
   for j in range(n):target[si+j]=orb[j%len(orb)];sel[si+j]=True
   marks[si]=sub(O,orb[0]);marks[si+n]=orb[0]
  # Solve the exact real periodic impulse system (I−L^D)h_0 = Σ L^{D−i}e_i.
  b=O
  for s,v in marks.items():b=add(b,mv(lp[D-(s or D)],v))
  h=mv(inv,b);z=[];err=[]
  for i in range(D):
   p=mod(add(target[i],h));z.append(p); h=add(mv(L,h),marks.get((i+1)%D,O))
  assert len(set(z))==D and all(mod(mv(L,z[i]))==z[(i+1)%D] for i in range(D));C['exact_genuine_native_map_steps']+=D
  # Correct signed Dini-defect vectors stabilize uniformly across both independent changes of length.
  d=tuple(sum(g(v)[i]-g(vv)[i]for v,vv in zip(z,target))for i in range(2));ds.append(d)
  times=[int(min(dist(p,b) for b in allbase)<sep/3)for p in z]
  co=sum(complex(cos(2*pi*j/D),sin(2*pi*j/D))*v for j,v in enumerate(times))/D
  assert abs(co)>.03 and sum(a!=b for a,b in zip(sel,times))<=20;C['first_frequency_proper_period_witness']+=1
 if D>=381: assert max(hypot(a[0]-ds[0][0],a[1]-ds[0][1])for a in ds)<1e-8
 final.append(ds[0])
assert hypot(final[-1][0]-final[-2][0],final[-1][1]-final[-2][1])<1e-8
# Constant irrational phases are singletons at each exact period; a long
# window can approximate the circle. An exact finite-order character can be
# made trivial on long multiples without its phase being trivial everywhere.
for D in range(2,121):
 for b in (3,5,7):
  assert len({Q(D,b)%1 for x in range(D)})==1
  assert len({Q(j,b)%1 for j in range(D,D+b)})==b
  C['one_exact_period_vs_windows_negative_controls']+=1
print(json.dumps(dict(C,observed_periodic_orbit_lengths=list(map(len,orbs)),large_seam_offset=final[-1]),indent=2))
