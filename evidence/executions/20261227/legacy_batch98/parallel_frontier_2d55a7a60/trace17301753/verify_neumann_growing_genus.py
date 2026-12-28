"""Finite audit guards only. No native mixing, asymptotic or Nissim proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from functools import lru_cache
from fractions import Fraction as F
from itertools import permutations
import math
import random
import numpy as np
from sympy import Matrix

rng = random.Random(23827)

def mul(p, q):
    return tuple(p[j] for j in q)

def inv(p):
    return tuple(p.index(j) for j in range(len(p)))

def plen(p):
    unseen = set(range(len(p)))
    cycles = 0
    while unseen:
        j = next(iter(unseen))
        while j in unseen:
            unseen.remove(j)
            j = p[j]
        cycles += 1
    return len(p) - cycles

@lru_cache(None)
def pathcount(p, k):
    """Nissim Def 2.1 paths with k solid steps; dashed removes fixed last."""
    r = len(p)
    if k < 0:
        return 0
    if r == 0:
        return int(k == 0)
    ans = pathcount(p[:-1], k) if p[-1] == r-1 else 0
    if k:
        for i in range(r-1):
            t = list(range(r)); t[i], t[-1] = t[-1], t[i]
            ans += pathcount(mul(tuple(t), p), k-1)
    return ans

def catalan(k):
    return math.comb(2*k, k)//(k+1)

def catalan_product(p):
    unseen = set(range(len(p)))
    out = 1
    while unseen:
        j = next(iter(unseen))
        c = 0
        while j in unseen:
            unseen.remove(j)
            j = p[j]
            c += 1
        out *= catalan(c-1)
    return out

wg_guards = 0
for r in (1, 2, 3, 4):
    ps = list(permutations(range(r)))
    paths = {p: [pathcount(p, plen(p)+2*g) for g in range(10)] for p in ps}
    assert all(v[0] == catalan_product(p) for p, v in paths.items())
    for N in (max(r, 3), 11, 100000):
        G = Matrix([[N**(r-plen(mul(inv(p),q))) for q in ps] for p in ps])
        W = G.inv()
        x = F(17_000_000*r**3,N*N)
        for i,p in enumerate(ps):
            w = F(W[0,i])*((-1)**plen(p))*N**(r+plen(p))
            s=F(0)
            for g,c in enumerate(paths[p]):
                s += F(c,N**(2*g))
                assert s <= w
                if x < 1:
                    assert w-s <= paths[p][0]*x**(g+1)/(1-x)
                wg_guards += 1
            assert paths[p][1] <= paths[p][0]*17_000_000*r**3
print('exact rational Weingarten tail checks:',wg_guards)

orbit_checks = 0
for l in (1,2,3,4,5):
    for _ in range(12):
        dims = [rng.randrange(1,5) for _ in range(l)]
        offsets = [0]
        for d in dims:
            offsets.append(offsets[-1]+d)
        A = Matrix.zeros(sum(dims))
        for j in range(l):
            i=(j+1)%l
            for a in range(offsets[i],offsets[i+1]):
                for b in range(offsets[j],offsets[j+1]):
                    A[a,b] = rng.randrange(-3,4)
        B=Matrix.eye(sum(dims))
        for m in range(1,2*l+2):
            B=A*B
            traces = [sum(B[j,j] for j in range(offsets[s],offsets[s+1])) for s in range(l)]
            if m%l:
                assert traces == [0]*l
            else:
                assert len(set(traces)) == 1
            orbit_checks += 1
print('exact unequal cyclic sector trace checks:',orbit_checks)
A=Matrix([[0,1],[0,0]]); C=A.T
assert A.trace()==0 and (C*A).trace()==1
print('noncommuting-insertion counterexample verified')

R=np.array([[3,4],[2,3]],dtype=np.int64)
fourier_checks=0; maxerr=0.
for m in (1,2,3,4):
    D=np.linalg.matrix_power(R,m)-np.eye(2,dtype=np.int64)
    a,b,c,d=map(int,D.flatten())
    det=a*d-b*c
    ds=abs(det)
    adj=np.array([[d,-b],[-c,a]],dtype=np.int64)*int(np.sign(det))
    # Enumerate kernel points as exact adjugate-generated residues.
    pts={(0,0)}; stack=[(0,0)]
    while stack:
        p=stack.pop()
        for g in adj.T:
            new=tuple((np.array(p)+g)%ds)
            if new not in pts:
                pts.add(new); stack.append(new)
    assert len(pts)==ds
    Q=np.array(list(pts),dtype=float)/ds
    for N in (3,7,41):
        for h in ([0,0],[1,2],[N-1,1]):
            h=np.array(h)
            x0=adj@h/(ds*N)
            for trial in range(12):
                if trial%3:
                    k=np.array([rng.randrange(-3,4),rng.randrange(-3,4)])
                    n=-D.T@k
                else:
                    n=np.array([rng.randrange(-20,21),rng.randrange(-20,21)])
                # (I−T^m)k = n iff the denominator divides adj(D^T)n.
                anum = -adj.T@n
                expected=np.exp(-2j*np.pi*(anum//ds)@h/N) if np.all(anum%ds==0) else 0.
                actual=np.mean(np.exp(2j*np.pi*((Q+x0)@n)))
                err=abs(actual-expected); maxerr=max(maxerr,err)
                assert err<2e-10
                fourier_checks+=1
print('actual torus affine Fourier trace-sign checks:',fourier_checks,'max error:',maxerr)

# Recheck conservative approximate Schur algebra and finite tail kernel by exact rationals.
assert 2*10**5*8*F(1,10**12)+30000*F(1,10**7)+2*10**6*64*F(1,10**24)<F(1,10)
assert 8*F(1,10**7)+32*F(1,10**7)**2 < 20*F(1,10**7)
for _ in range(1000):
    aa,bb=F(rng.randrange(0,100)), F(rng.randrange(0,10))
    assert 4*aa*aa+10*bb*bb-(aa+bb)**2-(aa+2*bb)**2 == (aa-bb)**2+(aa-2*bb)**2
print('Schur guard and doublet exact identity checks: 1002')

