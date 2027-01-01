if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product,combinations
from pathlib import Path
import math,hashlib
p=Path(__file__).resolve().parents[2]/"mathematics/fixed-map/native_polynomial_rank_simple_compact_normalizer_escape.md"
sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha=="18caf4cefca3cea7bd267e7144d03eb62dc6931da0341b14d5fdaea6b06e19a7"
def weight(a):
    s=[0]*(len(a)+1)
    for i in range(len(a)-1,-1,-1):s[i]=s[i+1]+a[i]
    return s
def dim(w):
    v=math.prod(Q(w[i]-w[j]+j-i,j-i) for i in range(len(w)) for j in range(i+1,len(w)) if w[i]!=w[j])
    assert v.denominator==1
    return v
counts=[0,0,0]
for d in (7,9,13,16,24):
    for j in range(1,d):
        a=[0]*(d-1);a[j-1]=1;assert dim(weight(a))==math.comb(d,j);counts[0]+=1
    for tup in product(range(3),repeat=4):
        a=[0]*(d-1)
        for i,k in zip((0,1,d-3,d-2),tup):a[i]=k
        w=weight(a);v=dim(w);c=w[d//2];total=sum(abs(x-c) for x in w)
        assert total==tup[0]+2*tup[1]+2*tup[2]+tup[3]
        assert dim([-x for x in reversed(w)])==v
        for j in (0,d-2,d//2):
            b=a.copy();b[j]+=1;assert dim(weight(b))>=v
        counts[1]+=1
for d in range(4,31):
    flip=[-1]*(d-(d%2))+([1] if d%2 else [])
    assert len(flip)==d and math.prod(flip)==1
    # Positive-root class: first nonzero coordinate always +1.
    for i,j in combinations(range(d),2):
        for s in (-1,1):
            assert flip[i]==-1
            r=[0]*d;r[i]=1;r[j]=s
            assert next(z for z in [a*b for a,b in zip(r,flip)] if z)!=1
            counts[2]+=1
    spin=[(1,)*d,(1,)*(d-1)+(-1,)]
    for w in spin:
        assert tuple(-x*y for x,y in zip(w,flip))==(w if d%2==0 else spin[1-spin.index(w)])
print(f"{sha} exact elementary controls={counts}; PASS scoped")
