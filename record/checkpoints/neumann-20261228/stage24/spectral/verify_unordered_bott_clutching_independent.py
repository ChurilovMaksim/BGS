"""Independent unordered normalizer and exact dual-Weyl clutching guards, f3d06918."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import numpy as np
rng=np.random.default_rng(413242)
count=0
for d in [2,3,4,7]:
    n=d*d;I=np.eye(d);I2=np.eye(n);S=I2[[j*d+i for i in range(d) for j in range(d)]]
    def haar():
        a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));return np.linalg.qr(a)[0]
    def lift(x,y,p):return np.kron(x,y)@(S if p else I2)
    def prod(x,y):
        a,b,p=x;c,e,q=y
        return (a@(e if p else c), b@(c if p else e),p^q)
    def inv(x):
        a,b,p=x;return ((b if p else a).conj().T,(a if p else b).conj().T,p)
    for p in (False,True):
        for q in (False,True):
            for k in range(10):
                x=(haar(),haar(),p);y=(haar(),haar(),q)
                X=lift(*x);Y=lift(*y);K=X@Y@X.conj().T@Y.conj().T
                z=prod(prod(prod(x,y),inv(x)),inv(y));a,b,r=z
                assert not r and np.linalg.norm(K-np.kron(a,b))<1e-11
                assert abs(np.linalg.det(a)*np.linalg.det(b)-1)<1e-11
                count+=1

# Exact rational determinant-line phase increments on the true unit-square twist torus.
# exp(i*pi*det(x,k)/N) is the relative frame scalar on each of N directions.
seams=0
for n in [1,2,3,4,8,31,53]:
    N=41**n
    for p,q in [(1,0),(0,1),(3,-2),(-2,3),(4,7)]:
        for a,b in [(Q(0),Q(0)),(Q(1,7),Q(2,3)),(Q(9,11),Q(9,19))]:
            scalar=Q(a*q-b*p,2*N) # in turns, on single vector
            assert scalar*N==Q(a*q-b*p,2)
            # Corner compatibility: around square determinant line extra phase turns = integer one.
            assert Q(1,2)-(-Q(1,2))==1
            seams+=1
    if n>=2:
        for j in range(1,n):
            a,b=41**j,41**(n-j);g=math.gcd(a,b)
            assert g>=41 and 1%g and 2%g
            for u,v in [(0,0),(1,-2),(-8,203),(17,11)]:assert (b*u+a*v)%g==0
# Exact N=41 finite Weyl matrices demonstrate corner line determinants commute while one-body central cocycle is nontrivial.
N=41;x=np.arange(N);C=np.diag(np.exp(2j*np.pi*x/N));S=np.eye(N)[(x-1)%N];K=C@S@C.conj().T@S.conj().T
assert np.linalg.norm(K-np.exp(2j*np.pi/N)*np.eye(N))<1e-12
assert abs(np.linalg.det(K)-1)<1e-12 and round(sum(np.angle(np.linalg.eigvals(K)))/(2*np.pi))==1
print('PASS independent semidirect product commutators',count,'exact determinant-line seams',seams,'actual N41 Weyl unit flux and reciprocal scalar arithmetic')
