"""Independent exact finite symmetric-character controls, not a limit proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import factorial, prod
from random import Random
import json
from pathlib import Path
import sys

@lru_cache(None)
def partitions(n, top=None):
    if n==0:return ((),)
    if top is None:top=n
    return tuple((a,)+p for a in range(min(n,top),1-1,-1) for p in partitions(n-a,a))

def z(lam):
    return prod(k**m*factorial(m) for k,m in Counter(lam).items())

def mulpa(a,b):
    out=defaultdict(F)
    for i,x in a.items():
        for j,y in b.items():out[tuple(sorted(i+j,reverse=True))]+=x*y
    return dict(out)

def hall_poly(test, factors):
    f={tuple(sorted(test,reverse=True)):F(1)}
    for h in factors:f=mulpa(f,{lam:F(1,z(lam)) for lam in partitions(h)})
    return f

def hall_pair(a,b):
    return sum(v*b.get(lam,F(0))*z(lam) for lam,v in a.items())

@lru_cache(None)
def weak_compositions(m,n):
    if n==1:return ((m,),)
    return tuple((a,)+b for a in range(m+1) for b in weak_compositions(m-a,n-1))

def mulx(a,b):
    out=defaultdict(int)
    for i,x in a.items():
        for j,y in b.items():out[tuple(u+v for u,v in zip(i,j))]+=x*y
    return {i:x for i,x in out.items() if x}

@lru_cache(None)
def alternant(n):
    ans={}
    for perm in permutations(range(n)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        ans[perm]=sign
    return ans

@lru_cache(None)
def alt_poly(n,test,factors):
    f={(0,)*n:1}
    for h in factors:f=mulx(f,{x:1 for x in weak_compositions(h,n)})
    for q in test:f=mulx(f,{tuple(q if i==j else 0 for i in range(n)):1 for j in range(n)})
    return mulx(f,alternant(n))

def haar_pair(n,test1,fs1,test2,fs2):
    a=alt_poly(n,test1,fs1);b=alt_poly(n,test2,fs2)
    return F(sum(v*b.get(p,0) for p,v in a.items()),factorial(n))


def random_character_controls():
    rng=Random(20261229);count=0;undersized_diff=0;nonzero=0
    for l,d in ((1,1),(1,2),(2,0),(2,1),(2,2),(3,0),(3,1)):
        n=l+d
        for _ in range(25):
            t1=rng.choice(partitions(rng.randrange(d+1))); t2=rng.choice(partitions(rng.randrange(d+1)))
            # Exact coefficients of independent multi-pole Taylor degrees.
            fs1=tuple(rng.randrange(4) for _ in range(l)); total=sum(t1)+sum(fs1)-sum(t2)
            if total<0:continue
            fs2=rng.choice(weak_compositions(total,l))
            a=hall_poly(t1,fs1);b=hall_poly(t2,fs2)
            want=hall_pair(a,b);got=haar_pair(n,t1,fs1,t2,fs2)
            assert got==want
            if got:nonzero+=1
            if n>1 and haar_pair(n-1,t1,fs1,t2,fs2)!=want:undersized_diff+=1
            count+=1
    assert nonzero and undersized_diff
    # Deterministic sharp break: product h_1 h_1, N=1 vs stable.
    assert hall_pair(hall_poly((),(1,1)),hall_poly((),(1,1)))==2
    assert haar_pair(1,(),(1,1),(),(1,1))==1
    return {'stable_mixed_hall_vs_vandermonde_controls':count,'nonzero_pairs':nonzero,'actual_undersized_failures':undersized_diff+1}

# Gaussian rational arithmetic on C (re,im), avoiding floating poles.
def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def gm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a):return (a[0],-a[1])
def norm(a):return a[0]*a[0]+a[1]*a[1]
one=(F(1),F(0));zero=(F(0),F(0))
def D(ws):
    out=one
    for a in ws:
        for b in ws:
            p=gm(a,gc(b));out=gm(out,(1-p[0],-p[1]))
    assert out[1]==0 and out[0]>0
    return out[0]

def exact_normalizers():
    vals=[(F(0),F(0)),(F(1,3),F(1,4)),(F(1,3),-F(1,4)),(F(99,100),F(0)),(-F(8,10),F(1,8))]
    count=0
    for l in (1,2,3,4):
        for ws in product(vals, repeat=l):
            exact=D(ws)
            diag=prod(1-norm(a) for a in ws)
            cross=F(1)
            for i,a in enumerate(ws):
                for b in ws[i+1:]:
                    p=gm(a,gc(b));cross*=norm((1-p[0],-p[1]))
            assert exact==diag*cross
            assert D(ws+ws)==exact**4
            if all(a==ws[0] for a in ws):assert exact==(1-norm(ws[0]))**(l*l)
            count+=1
    return {'exact_gaussian_rational_normalizer_controls':count}


def main():
    result={'mixed_character':random_character_controls(),'pole_normalizers':exact_normalizers(),'status':'PASS (finite controls only)'}
    text=json.dumps(result,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(text)
    else:print(text,end='')
if __name__=='__main__':main()
