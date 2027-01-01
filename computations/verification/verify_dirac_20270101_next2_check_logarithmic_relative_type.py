if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
from fractions import Fraction as Q
import hashlib,math,cmath
import numpy as np
B=Path(__file__).resolve().parents[2]/'mathematics/fixed-map/native_logarithmic_contiguous_stationary_rank_uniform_relative_analytic_type.md'
sha=hashlib.sha256(B.read_bytes()).hexdigest()
assert sha=='1a386d0c364dac1038c3d5c42b705171be5d5dadf132ea33f571607a90330ec4'
# Exact arithmetic controls for the relative geometric slopes and normalizing scales.
ng=0
for m in range(1,151):
    assert sum(Q(1,16)**(m-1-j)*8**(m-j) for j in range(m)) < 16
    assert Q(1,16)**m <= Q(1,8)**m
    # actual relative pair sum bound for all center splits, arbitrary positive endpoint scales
    for A,B0 in ((Q(1),Q(1)),(Q(1,41)**3,Q(1)),(Q(1),Q(1,41)**50)):
        s=sum(min(8**j*A,8**(m-j)*B0) for j in range(m+1))
        assert s <= 4*8**((m+1)//2)*(A+B0)
        ng+=1
# Complex segment exponential estimate and bare complex slope contraction disk.
rng=np.random.default_rng(411)
nc=0
for _ in range(500):
    u=complex(rng.uniform(-15,15),rng.uniform(-20,20))
    v=complex(rng.uniform(-15,15),rng.uniform(-20,20))
    assert abs(cmath.exp(-u)-cmath.exp(-v))<=max(math.exp(-u.real),math.exp(-v.real))*abs(u-v)+1e-10
    w=-1/math.sqrt(2)+.15*rng.random()*np.exp(1j*rng.uniform(0,2*np.pi))
    den=3-4*w;wp=(-2+3*w)/den
    assert abs(den)>5 and abs(1/den**2)<1/16 and abs(wp+1/math.sqrt(2))<.15
    nc+=1
# Relative small-/large-delta algebra even at astronomically small actual endpoint shifts.
na=0
t=Q(1,10**81);Ms=10**13;eps0=Q(1,10**24)
for e in range(1,301):
    b=Q(1,8)**e
    for factor in (Q(0),Q(1,1000),Q(1,100),Q(1),Q(100)):
      d=factor*b/(Ms*t)
      if d>Q(1,2):continue
      # choose worst allowed near-alias by saturating Z0 inequality.
      h=(2*d+b/t)*eps0*t/(1-eps0*t)
      Z0=d+abs(d-h)+b/t
      assert h<=eps0*t*Z0+2*h*eps0*t
      if d<=b/(100*Ms*t):assert h<=3*eps0*b
      elif d>0:assert  Z0<=(3+200*Ms)*d
      na+=1
print(f"{sha}; {ng} relative deck/geometric controls; {nc} complex log/cone controls; {na} scaled endpoint near-alias controls; PASS (analytic uniform type not numerically inferred).")
