"""Independent finite adversarial tests of inverse-exponential entropy regimes.
Exact rational Fejér-square identities plus reproducible stochastic controls.
These do not prove the uniform probabilistic estimates or any BGS assertion.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product
import math
import numpy as np


def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def scale(s,a):return (s*a[0],s*a[1])
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def zq(t):
    t=F(t);return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def rational_fejer():
    z=[zq(0),zq(1),zq(-1),zq(F(1,3)),zq(F(1,3))]
    ncheck=0
    for p0 in product(range(1,4),repeat=len(z)):
        p=[F(i,sum(p0)) for i in p0]
        atoms={x:sum(w for zz,w in zip(z,p) if zz==x) for x in set(z)}
        for r in range(2,8):
            direct=F(0);moments=[]
            for j in range(1,r):
                m=(F(0),F(0))
                for x,w in zip(z,p):
                    power=(F(1),F(0))
                    for _ in range(j):power=mul(power,x)
                    m=add(m,scale(w,power))
                moments.append(m)
            for x,a in zip(z,p):
                for y,b in zip(z,p):
                    q=mul(x,conj(y));power=(F(1),F(0));u=(F(0),F(0))
                    for j in range(r):
                        u=add(u,power);power=mul(power,q)
                    direct+=a*b*norm2(u)/r**2
            via=F(r,r*r)+sum(F(2*(r-j),r*r)*norm2(m) for j,m in enumerate(moments,1))
            assert direct==via
            assert max(atoms.values())**2<=direct<=1
            ncheck+=1
    print(f"PASS {ncheck} exact rational Fejér-square formulas and repeated-node largest-atom bounds.")


def adversarial_weights():
    rng=np.random.default_rng(4132069)
    for n in (256,4096,65536):
        angles=np.exp(2j*np.pi*np.arange(n)/n)
        # Entropy bounded despite arbitrarily many tiny weights.
        p=np.full(n,1/(math.log(n)*(n-1)));p[0]=1-1/math.log(n)
        H=float(-p@np.log(p))
        trials=512 if n<4096 else 128
        den=[];big=[]
        for _ in range(trials):
            e=rng.exponential(size=n);x=p/e;s=x.sum()
            den.append(s);big.append((x/s).max())
        L=16.;K=2.
        bound=(H+math.log(L)+3)/L
        observed=np.mean(np.array(den)>L)
        # The proof threshold is deliberately loose; allow short-control sampling error.
        assert observed<=bound+0.12
        lower=1-bound-math.exp(-K)
        observed_atoms=np.mean(np.array(big)>=math.exp(-H)/(L*K))
        assert observed_atoms+0.12>=lower
        print(f"Bounded-entropy adverse p_max={p.max():.4f}, n={n}, H={H:.3f}: tail {observed:.3f} <= theoretical {bound:.3f}, atom observed {observed_atoms:.3f}, lower {lower:.3f}")
        # A nonvanishing deterministic p_max is compatible with divergent entropy:
        # the individual heavy site's normalized inverse-exponential weight disappears
        # on the diverging normalization scale in probability.
        p=np.full(n,.5/(n-1));p[0]=.5
        H=float(-p@np.log(p))
        a=np.sum(-p*np.log(p)*angles)/H
        ms=[];heavy=[]
        for _ in range(trials):
            e=rng.exponential(size=n);x=p/e
            ms.append(np.dot(x,angles)/x.sum());heavy.append(x[0]/x.sum())
        err=np.mean(np.abs(np.array(ms)-a)**2)
        print(f"Divergent entropy with p_max=1/2, n={n}, H={H:.3f}: empirical mean square {err:.4f}, median heavy normalized weight {np.median(heavy):.4f}")
    # Repeated locations do not force diffuse limits under high entropy.
    p=np.full(64,1/64);e=rng.exponential(size=len(p))
    assert abs(np.sum((p/e)/sum(p/e))-1)<1e-14
    print("Counterexample checks: high entropy alone permits an atomic limit, fixed shape/diffuse reference with zero variance is not excluded.")


if __name__=="__main__":
    rational_fejer()
    adversarial_weights()
    print("Scope: finite controls of stated identities/extreme regimes, not empirical certification of asymptotic separation.")
