if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
rng=Random(111)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def scale(a,r):return r*a[0],r*a[1]
def sub(a,b):return plus(a,scale(b,-1))
def suma(v):return (sum(x[0] for x in v),sum(x[1] for x in v))
def normsq(a):return a[0]**2+a[1]**2
def r():return F(rng.randrange(-9,10),rng.randrange(1,9))
count=0
for k in range(1300):
    n=rng.randrange(0,12)
    q=[r() for _ in range(n)]; x=[r() for _ in range(n)]
    z=[(r(),r()) for _ in range(n)]
    if k%3==0 and n>1:z[1]=z[0] # repeated arbitrary phase/spectral entries
    assert sum((qi-qj)**2*xi*xj for qi,xi in zip(q,x) for qj,xj in zip(q,x))==2*sum(qi**2*xi for qi,xi in zip(q,x))*sum(x)-2*sum(qi*xi for qi,xi in zip(q,x))**2
    assert n*sum(qi**2 for qi in q)-sum(q)**2>=0
    p=suma(z); a=suma([scale(zi,qi) for qi,zi in zip(q,z)]); b=suma([scale(zi,qi**2) for qi,zi in zip(q,z)])
    assert 2*normsq(a)-2*mul(b,conj(p))[0]==-sum((q[i]-q[j])**2 * mul(z[i],conj(z[j]))[0] for i in range(n) for j in range(n))
    beta=r(); w=[r() for _ in range(n)]
    a=[mul(zi,conj(p)) for zi in z]
    assert 2*sum(wi*ai[1] for wi,ai in zip(w,a))**2==sum(wi*wj*sub(mul(ai,conj(aj)),mul(ai,aj))[0] for wi,ai in zip(w,a) for wj,aj in zip(w,a))
    for zi in z:
        assert mul(mul((0,beta),zi),conj(p))[0]==-beta*mul(zi,conj(p))[1]
    count+=1
print(f'{count} exact rational complex and real pair-contrast cases PASS, including empty sets, repeated entries, signed weights')
