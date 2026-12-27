if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from random import Random
from math import gcd,isqrt
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)
def inv(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def mv(A,v):return tuple(sum(a*b for a,b in zip(r,v)) for r in A)
def pw(A,n):
    if n<0:return pw(inv(A),-n)
    B=((1,0),(0,1))
    while n:
        if n&1:B=mm(B,A)
        A=mm(A,A);n//=2
    return B
def wedge(v,w):return v[0]*w[1]-v[1]*w[0]
def add(v,w):return tuple(x+y for x,y in zip(v,w))
def neg(v):return tuple(-a for a in v)
A=((3,2),(4,3))
# physical kernel covariance on generators for all odd N: exact ordinary half equal modular because generator images even ab.
count=0
for N in range(3,54,2):
    inv8=pow(8,-1,N)
    def S(x,y):return (3*x*x-2*x*y+3*y*y)*inv8%N
    for x in range(N):
        for y in range(N):
            assert (S(x,y)+y-S(x-4,y)-3*(x-2))%N==0
            assert (S(x,y+1)-S(x-3,y)-2*x+3)%N==0
            count+=2
    assert gcd(4,N)==1
print("exact physical covariance kernel congruences",count)
# Pell moduli arithmetic, P diagonalizer and orbit lengths even with composite N
def pell(K):
    n,f=1,0
    for _ in range(K): n,f=n+2*f,n+f
    return n,f
def modmat(A,n):return tuple(tuple(x%n for x in row) for row in A)
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
count=0
for K in range(3,102,2):
    if not prime(K):continue
    N,F_=pell(K)
    assert N*N-2*F_*F_==-1 and N%2
    s=pow(F_,-1,N);h=(3+2*s)%N
    assert s==2*F_%N and s*s%N==2 and pow(h,K,N)==1
    P=((1,-pow(2*s,-1,N)),(s,pow(2,-1,N)))
    assert modmat(mm(mm(P,((h,0),(0,pow(h,-1,N)))),inv(P)),N)==modmat(A,N)
    for j in range(1,K):
        assert gcd(1-pow(h,j,N),N)==1 and gcd(1+pow(h,j,N),N)==1
        count+=2
    assert (N-1)%(2*K)==0
    if N<20000:
        orbits=set();visited=set()
        for x in range(1,N):
            if x not in visited:
                orb=frozenset(x*pow(h,j,N)%N for j in range(K))
                assert len(orb)==K and not orb.intersection((-z)%N for z in orb)
                visited.update(orb);orbits.add(orb)
        assert len(orbits)==(N-1)//K
print("Pell exact unit and modular orbit controls",count)
# exact support and Gevrey inequalities
assert F(1,2)-5*F(1,16)>F(1,16)
assert F(3008,6561)>F(1,3) and (1-F(17,64))/(1+F(17,64))**2==F(3008,6561)
for j in range(201):assert (j+2)**2*(j+1)**2<=4*9**j
print("exact Cauchy/support/moment scalar inequalities",201)
# actual orbit grouping using an exact provable finite search bound.
# Q_B nonzero integral at integer vector, xi*eta=4b21 Q_B.
def representatives(A,keys):
    keys=set(keys);t=abs(A[0][0]+A[1][1]);B=A if A[0][0]+A[1][1]>0 else tuple(tuple(-x for x in r) for r in A)
    b=B[1][0]
    M=max(2*abs(b)*abs(x)+(abs(t-2*B[0][0])+t)*abs(y) for x,y in keys)
    J=1
    while 2**J<=F(M*M,4*abs(b)):J+=1
    out={}
    while keys:
        v=next(iter(keys)); orb={v}
        for S in (A,inv(A)):
            w=v
            for _ in range(J):
                w=mv(S,w)
                if w in keys:orb.add(w)
        r=min(orb)
        for w in orb:out[w]=r
        keys-=orb
    return out
def ga(a,b):return a[0]+b[0],a[1]+b[1]
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gs(n,a):return n*a[0],n*a[1]
def bracket(A,g,r):
    out=defaultdict(lambda:(0,0))
    # coefficients are exact Gaussian integer pairs
    Ap=pw(A,r)
    for u,cu in g.items():
        for v,cv in g.items():
            w=mv(Ap,v)
            out[add(u,w)]=ga(out[add(u,w)],gs(-wedge(u,w),gm(cu,cv)))
    return {k:v for k,v in out.items() if k!=(0,0) and v!=(0,0)}
rng=Random(97801);count=0
matrices=[((3,2),(4,3)),((2,1),(1,1)),((2,3),(1,2)),((-3,-2),(-4,-3))]
for A in matrices:
    for L in range(1,7):
        for _ in range(15):
            v=(rng.randrange(1,4),rng.randrange(-2,3)); cs=[rng.randrange(-3,4) for _ in range(L+1)]
            g={}
            for j,c in enumerate(cs):
                if c:g[mv(pw(A,j),v)]=(c,0);g[neg(mv(pw(A,j),v))]=(c,0)
            if not g:continue
            hh=bracket(A,g,1)
            if not hh:continue
            rep=representatives(A,hh);sums=defaultdict(lambda:(0,0))
            for k,z in hh.items():sums[rep[k]]=ga(sums[rep[k]],z)
            def corr(r):return sum(cs[j]*cs[j+r] for j in range(len(cs)-r)) if 0<=r<len(cs) else 0
            exact=4*sum(wedge(v,mv(pw(A,r),v))**2*(corr(r-1)-corr(r+1))**2 for r in range(1,L+2))
            assert sum(z[0]**2+z[1]**2 for z in sums.values())==exact
            count+=1
print("independent single-orbit bracket variance cases",count)
# exact sharp Cauchy equality plus strict density bound at finite spans.
count=0
for A in matrices[:3]:
    v=(1,0)
    for M in range(15):
        ds=[wedge(v,mv(pw(A,2*j+1),v)) for j in range(M+1)]
        u=[F(1,d*d) for d in ds];S=sum(u)
        a=[sum(u[j:])/S for j in range(M+1)]+[F(0)]
        assert sum(ds[j]**2*(a[j]-a[j+1])**2 for j in range(M+1))==1/S
        assert 1-2*sum(a[1:])>0
        count+=1
print("sharp autocorrelation equality and positive symbol controls",count)
# Multi-orbit exact covariance: compute direct oriented orbit sums versus formula.
# A negative trace included; real symbol represented via pair of conjugate filters.
count=0
for A in matrices:
    reps=[(1,0),(-1,0),(2,0),(-2,0)]
    fs=[[(1,2),(2,-1)],[(1,-2),(2,1)],[(2,1),(-1,1)],[(2,-1),(-1,-1)]]
    g={}
    for v,c in zip(reps,fs):
        for i,z in enumerate(c):g[mv(pw(A,i),v)]=z
    # high lags 6..8 already safe in these exact finite checks; coefficients fit integer-exact double? use Gaussian integers manually via rounding checks.
    hs=[bracket(A,g,r) for r in range(6,9)]
    rep=representatives(A,set().union(*(set(h) for h in hs)))
    sums=[]
    for hh in hs:
        S=defaultdict(lambda:(0,0))
        for v,z in hh.items():S[rep[v]]=ga(S[rep[v]],z)
        sums.append(S)
    # use exact integer products of Gaussian integer components to avoid >2^53
    def dot(u,v):
        return sum(x[0]*v.get(k,(0,0))[0]+x[1]*v.get(k,(0,0))[1] for k,x in u.items())
    expect=[]
    for r in range(6,9):
        D={}
        for a,va in enumerate(reps):
            for b,vb in enumerate(reps):
                for l in range(r-1,r+2):
                    k=l-r
                    corr=(0,0)
                    for i in range(2):
                        if 0<=i+k<2:corr=ga(corr,gm(fs[a][i],fs[b][i+k]))
                    D[a,b,l]=gs(-wedge(va,mv(pw(A,l),vb)),corr)
        expect.append(D)
    for i in range(3):
        for j in range(3):
            assert dot(sums[i],sums[j])==dot(expect[i],expect[j]);count+=1
print("multi-orbit covariance entries exact",count)
# Exact isolated highest-lag witness: all orbit membership checked by proven finite bound.
count=0
for A in matrices:
    for _ in range(12):
        V=set()
        while len(V)<6:
            w=(rng.randrange(-3,4),rng.randrange(-3,4))
            if w!=(0,0):V.update([w,neg(w)])
        decomps=[]
        for r in range(1,5):
            d=defaultdict(list)
            for u in V:
                for v in V:
                    z=mv(pw(A,r),v);w=add(u,z)
                    if w!=(0,0):d[w].append((u,v,wedge(u,z)))
            decomps.append(d)
            keys=set().union(*(set(d0) for d0 in decomps))
            rep=representatives(A,keys)
            n_members=defaultdict(int)
            for w in keys:n_members[rep[w]]+=1
            assert any(len(vals)==1 and vals[0][2]!=0 and n_members[rep[w]]==1 and all(w not in q for q in decomps[:-1]) for w,vals in d.items())
            count+=1
print("isolated highest-lag exact support witnesses",count)
