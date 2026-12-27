if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb
from itertools import combinations,product
# all rooted positive-composition counts, exact marginals, cyclic gap multiplicities
cnt=0
for m in range(2,14):
    for k in range(1,m+1):
        hist={}; joint={}; n=0
        for subset in combinations(range(m),k):
            for i in range(k):
                a=(subset[(i+1)%k]-subset[i])%m or m
                b=(subset[(i+2)%k]-subset[(i+1)%k])%m or m
                hist[a]=hist.get(a,0)+1
                joint[a,b]=joint.get((a,b),0)+1
                n+=1
        assert n==k*comb(m,k)==m*comb(m-1,k-1)
        if k>=2:
            for a in range(1,m):
                expected=m*comb(m-a-1,k-2) if m-a-1>=k-2 else 0
                assert hist.get(a,0)==expected
        if k>=3:
            for a,b in joint:
                assert joint[a,b]==m*comb(m-a-b-1,k-3)
                assert F(joint[a,b],n)<=F((k-1)*(k-2),(m-1)*(m-2))
        cnt+=n
print("rooted subsets verified",cnt)
# Fourier frame lag coefficients and central block covering multiplicity
cnt=0
for h in range(2,81):
    for lag in range(1-h,h):
        assert sum(s-r==lag for r,s in product(range(h),repeat=2))==h-abs(lag)
        cnt+=1
print("frame lag identities",cnt)
# Schur log trace and soft deletion exact for explicit permutations, arbitrary projection
cnt=0
for N in range(3,42):
    ell=(N+1)//2
    if N%4!=1: continue
    # identity singleton, N-1 touched cycles, rest untouched (one more orbit here)
    count=(N*N-1)//ell
    assert count==2*(N-1)
    for m in range(1,4*ell+1):
        for eps in (F(0),F(1,7),F(2,3),F(1)):
            # trace difference direct cycles
            direct=1-(1-eps)**m
            for _ in range(N-1):
                if m%ell==0: direct+=ell*(1-(1-eps)**(m//ell))
            formula=1-(1-eps)**m+(N*N-1)*F(1,2)*(1-(1-eps)**(m//ell))*(m%ell==0)
            assert direct==formula
            cnt+=1
print("soft cyclic traces",cnt)
# Exact norm-one multiplication in F_p^2, p=5,13,17,29,37; test orbits and lines
cnt=0
for p in (5,13,17,29,37):
    D=next(d for d in range(2,p) if all(x*x%p!=d for x in range(p)))
    def mul(x,y): return ((x[0]*y[0]+D*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
    ell=(p+1)//2
    def orb(x):
        out=[];v=x
        while v not in out:
            out.append(v);v=mul(v,g)
        return out
    for a,b in product(range(p),repeat=2):
        if (a*a-D*b*b)%p!=1: continue
        g=(a,b)
        if len(orb((1,0)))==ell: break
    seen=set();hits=0
    for x in product(range(p),repeat=2):
        if not any(x) or x in seen: continue
        o=orb(x);assert len(o)==ell
        k=sum(y[1]==0 for y in o);assert k<=1
        hits+=k;seen.update(o);cnt+=1
    assert len(seen)==p*p-1 and hits==p-1
print("norm-one field comparison orbit count",cnt)
# Literal derivative bounds with rational guards
assert 3*49*F(13,100)+3*7*F(14,100)+2*F(16,100)==F(2237,100)
assert 343*F(76,100)*F(1,10)-F(2237,100)>F(36,10)
assert 2401*F(76,100)*F(994,1000)>1810
assert 4*343*F(13,100)*F(1,10)+6*49*F(14,100)+4*7*F(16,100)*F(1,10)+2*F(20,100)<64
print("literal derivative strict rational guards verified")
