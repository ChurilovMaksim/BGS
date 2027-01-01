if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import math,hashlib
from fractions import Fraction as Q
from itertools import product
import numpy as np
base=Path(__file__).resolve().parents[2]/'stationarity'
hashes={'native_binary_fourier_frame_subfraction_tomography.md':'426b12eb0f16435533fac52a3ef3789111fc8814a89b4258afebb22d5675f236',
'general_fixed_phase_reflection_arbitrary_growing_rank_clock_relaxation.md':'4f944f709ddc309f576f57348e006d44d7770eb81e049fc90f1a47676d00338f'}
assert all(hashlib.sha256((base/f).read_bytes()).hexdigest()==sha for f,sha in hashes.items())
ncase=0;rng=np.random.default_rng(998)
for N in (3,5,7,9,13,16,41):
  d,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
  for a,b in product(range(min(N,5)),repeat=2):
    for conj in (True,False):
      p=d[a]* (d[b].conjugate() if conj else d[b]);t=np.fft.fft(p)*1
      assert abs(np.sum(abs(t)**2)/N-np.sum(abs(p)**2))<1e-10
      assert np.sum(abs(t)**2)/N<=np.max(abs(d))**2+1e-10
      if N%2 and not conj:
        assert sorted((2*j)%N for j in range(N))==list(range(N))
      ncase+=1
# Exact positivity of Bonami scalar coefficient comparison.
assert all(x>=y for x,y in zip((1,28,294,1372,2401),(1,28,70,28,1)))
nb=0
for a,b in product(range(-6,7),repeat=2):
    lhs=((a+b)**8+(a-b)**8)//2
    assert lhs<=(a*a+7*b*b)**4
    nb+=1
# Exact weight summation by parts against arbitrary signs, including sparse translated clocks.
nw=0
for q0 in product(range(3),repeat=5):
    if not sum(q0):continue
    q=[Q(x,sum(q0)) for x in q0];ext=[Q(0)]+q+[Q(0)]
    delta=sum(abs(a-b) for a,b in zip(ext,ext[1:]))
    assert 2*max(q)<=delta
    assert sum(x*x for x in q)<=max(q)
    for f in product((-1,1),repeat=6):
      v=sum(q[j]*(f[j+1]-f[j]) for j in range(5))
      assert abs(v)<=delta
      nw+=1
print(hashes)
print(f"PASS: row-product covariances {ncase}; Bonami exact {nb}; Abel clock sign fixtures {nw}")
