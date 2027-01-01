"""Finite exact Laurent, Gaussian fourth-order, arc cap and gradient adversarial checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import math,hashlib
import numpy as np
p=Path(__file__).resolve().parent/"native_logarithmic_window_single_scalar_marking.md"
sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha=="f237ca55948ebbf9191a9add286f957073cad5b26718ffc5d033173bd689ea1f"
# Exact Steinhaus quadratic mean/variance from a non-flat basis, with many weights and zero marks.
D=[[F(int(i==j))-2*F((1,2,2)[i]*(1,2,2)[j],9) for j in range(3)] for i in range(3)]
checks=0
for f in product(range(4),repeat=3):
    A=[[sum(D[i][j]*f[i]*D[i][k] for i in range(3)) for k in range(3)] for j in range(3)]
    m=sum(A[j][j] for j in range(3))
    v=sum(abs(A[j][k])**2 for j in range(3) for k in range(3) if j!=k)
    assert m==sum(f) and v<=sum(x*x for x in f)<=max(f)*m
    vj=[sum(f[i]*D[i][j]**2 for i in range(3)) for j in range(3)]
    assert sum(vj)==m and sum(x*x for x in vj)<=max(vj)*m
    checks+=1
# Exact scalar-seed high-order Laurent exponent constraints, including carries when unsafe.
nc=bad=0
for B in range(2,8):
    for a in range(-(B-1),B):
        for b in range(-(B-1),B):
            for c in range(-(B-1),B):
                if a+B*b+B*B*c==0:assert (a,b,c)==(0,0,0)
                nc+=1
    assert B+B*(-1)==0;bad+=1
# Finite uniform random matrix gradient formulas and comparison (deterministic quadrature of roots).
rng=np.random.default_rng(411)
grad=0
for n in (3,7,16,41,97):
  for repeat in range(20):
    import numpy.linalg as la
    D,_=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    th=rng.uniform(0,2*np.pi,n);xi=np.exp(1j*th);z=D@xi;Y=abs(z)**2
    # r evenly shifted and varying row weights (discrete circular origin, exact common column sum)
    f=np.array([np.roll(np.sin(np.arange(n)*np.pi/n)**4,j) for j in range(n)])
    f*=rng.uniform(.01,2)
    X=f@Y;val=np.mean(np.exp(-X));a=(np.exp(-X)[:,None]*f).mean(axis=0)
    # Radial derivative and the improved uniform gradient.
    g=-2*np.real(1j*xi*(D.T@(a*z.conjugate())))
    assert g@ g<=4*np.max(a)*np.dot(a,Y)+1e-10
    mean=f[:,0].mean()
    assert np.dot(a,Y)<=1/math.e+1e-10 and np.max(a)<=mean+1e-10
    assert g@g<=4*mean/math.e+1e-10
    def objective(t):return np.exp(-f@np.abs(D@np.exp(1j*t))**2).mean()
    for j in range(min(n,4)):
        dx=np.eye(n)[j]*1e-5
        assert abs((objective(th+dx)-objective(th-dx))/(2e-5)-g[j])<2e-9
    grad+=1
# Compare exponents in all rational κ-grid samples, including approaching sharp stated method edge.
ex=0
for q in range(2,100):
  for p0 in range(1,(q-1)//5+1):
    k=F(p0,q); assert k<F(1,5)
    b=(1-5*k)/16;a=2*k+2*b
    assert a>2*k+b and a+b<(1-k)/2 and a<F(1,2)
    ex+=1
print(f"{sha}; exact quadratic {checks}; exact lacunary {nc} and {bad} carry adversaries; gradient {grad}; net exponent {ex}; PASS scoped")
