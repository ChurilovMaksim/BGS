"""Finite independent controls for Poisson balayage, zero-angle derivative plateau, and spline moment nulls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json
import numpy as np
rng=np.random.default_rng(28371)
def require(x,m):
    if not x: raise RuntimeError(m)
bal=0;spl=0;plateau=0
# Uniform spline 2p-fold exact shifted polynomials (epsilon=1);
# D^2k of density has zero moments through 2k-1, including even ones.
for p in range(5,11):
    n=2*p
    for k in range(1,p-2):
        order=2*k
        for j in range(k):
            # exact integration over y in [-n,n], by shifting x=y+n to [0,2n]
            # density sum alternating binomial (x-2i)_+^(n-1)
            total=F(0)
            for i in range(n+1):
                a=2*i; top=2*n-a; shift=a-n; deg=n-1-order
                for l in range(2*j+1):
                    total+=F((-1)**i*math.comb(n,i)*math.comb(2*j,l)*shift**(2*j-l)*top**(deg+l+1),math.factorial(deg)*(deg+l+1)*2**n)
            require(total==0,"vanishing spline moments")
            spl+=1
# Exact spectral positive flux congruence and signed Poisson moment numerical test.
for _ in range(180):
    n=int(rng.integers(2,7))
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); A*=.88/np.linalg.norm(A,2)
    r=float(rng.uniform(.1,.98)); theta=float(rng.uniform(-np.pi,np.pi)); z=r*np.exp(-1j*theta)
    R=np.linalg.inv(np.eye(n)-z*A)
    X=(np.eye(n)+z*A)@R
    lhs=(X+X.conj().T)/2
    rhs=R.conj().T@(np.eye(n)-r*r*A.conj().T@A)@R
    require(np.max(np.abs(lhs-rhs))<2e-11,"resolvent congruence")
    roots=np.linalg.eigvals(A);scalar=sum((1-abs(r*x)**2)/abs(1-z*x)**2 for x in roots)
    require(abs(np.trace(lhs).real-scalar)<2e-10,"Schur spectral sum")
    grid=np.arange(4096)*2*np.pi/4096; densities=(1-np.abs(roots[:,None])**2)/abs(np.exp(1j*grid)-roots[:,None])**2
    for h in range(1,5):
        require(abs(np.mean(np.exp(1j*h*grid)*densities.sum(axis=0))-np.sum(roots**h))<1e-8,"Poisson moments")
        bal+=1
# k=0 exact negative example and plateau critical scale. 
for N in [100,1000,10000,100000]:
    for c in [.1,.4,.8,1.2,2.0]:
        s=c/N
        z=2/N/math.expm1((s+1)/N)-2/N**2/math.expm1(s/N)
        require(abs(z-(2-2/c))<.08,"critical scale")
        plateau+=1
print(json.dumps(dict(status='PASS',poisson=bal,spline_nulls=spl,critical_scale=plateau,scope='finite controls, not actual signed limit')))
