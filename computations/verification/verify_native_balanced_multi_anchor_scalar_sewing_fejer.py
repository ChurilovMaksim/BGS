if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial
import random

def cycles(p):
    seen=set(); out=[]
    for i in range(len(p)):
        if i not in seen:
            c=[]; j=i
            while j not in seen:
                seen.add(j); c.append(j); j=p[j]
            out.append(c)
    return out

def inv(p):
    return tuple(p.index(i) for i in range(len(p)))

def fullcycles(k):
    return (p for p in permutations(range(k)) if len(cycles(p))==1)

def compose(p,q):
    return tuple(p[j] for j in q)

def hook(q,k,l):
    h=[F(1)]+[F(0)]*k
    e=h[:]
    for v in q:
        for j in range(1,k+1):
            h[j]+=v*h[j-1]
        for j in range(k,0,-1):
            e[j]+=v*e[j-1]
    return sum((-1)**i*h[k-l+i]*e[l-i] for i in range(l+1))

rng=random.Random(2749)
hook_checks=0
for k in range(1,8):
    sigma=tuple((i+1)%k for i in range(k))
    picycles=[cycles(compose(inv(sigma),tau)) for tau in fullcycles(k)]
    for n in range(1,6):
        for rep in range(3):
            q=[F(rng.randrange(1,7),rng.randrange(1,8)) for _ in range(n)]
            p=[sum(v**j for v in q) for j in range(k+1)]
            lhs=0
            for cyc in picycles:
                t=F(1)
                for c in cyc:t*=p[len(c)]
                lhs+=t
            rhs=factorial(k-1)*sum(hook(q,k,l)/comb(k-1,l) for l in range(k))
            assert lhs==rhs
            assert rhs>0
            assert all(hook(q,k,l)==0 for l in range(n,k))
            hook_checks+=1

# Exact Gaussian-integer phases; independent index constraints vs cycles.
def gp(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def phase(n):return [(1,0),(0,1),(-1,0),(0,-1)][n%4]
sew_checks=0
for k in range(1,5):
    sigma=tuple((i+1)%k for i in range(k))
    for tau in fullcycles(k):
        for n in range(1,4):
            for rep in range(4):
                z=[rng.randrange(4) for _ in range(n)]
                g=[rng.randrange(5) for _ in range(k)]
                h=[rng.randrange(5) for _ in range(k)]
                lhs=(0,0)
                for a in product(range(n),repeat=k):
                    b=tuple(a[sigma[i]] for i in range(k))
                    if all(b[i]==a[tau[i]] for i in range(k)):
                        lhs=ga(lhs,phase(sum(z[b[i]]*(g[i]-h[i]) for i in range(k))))
                rhs=(1,0)
                for c in cycles(compose(inv(sigma),tau)):
                    v=(0,0)
                    for j in range(n):v=ga(v,phase(z[j]*sum(g[i]-h[i] for i in c)))
                    rhs=gp(rhs,v)
                assert lhs==rhs
                sew_checks+=1

fejer_checks=0
for n in range(1,9):
    for L in range(1,20):
        z=[rng.randrange(4) for _ in range(n)]
        def tr2(d):
            p=(0,0)
            for j in z:p=ga(p,phase(j*d))
            return sum(c*c for c in p)
        lhs=sum(tr2(s-t) for s,t in product(range(L),repeat=2))
        rhs=sum((L-abs(d))*tr2(d) for d in range(1-L,L))
        kernel=0
        for j,l in product(z,repeat=2):
            v=(0,0)
            for t in range(L):v=ga(v,phase((j-l)*t))
            kernel+=sum(c*c for c in v)
        assert lhs==rhs==kernel>=n*L*L
        assert lhs-L*n*n>=n*L*L-L*n*n
        fejer_checks+=1
# Exact scalar finite convolution underlying Abel coefficient formula.
abel_checks=0
for r in range(1,10):
    for d in range(-12,13):
        for m in range(0,40):
            lhs=max(0,m-2*r+1-abs(d))
            rhs=sum(1 for j in range(max(0,m-2*r-abs(d)+1)))
            assert lhs==rhs
            abel_checks+=1
print(f"PASS {hook_checks} hook calendar sums; {sew_checks} sewn Gaussian constraints; {fejer_checks} Fejer sums; {abel_checks} Abel coefficient counts")
