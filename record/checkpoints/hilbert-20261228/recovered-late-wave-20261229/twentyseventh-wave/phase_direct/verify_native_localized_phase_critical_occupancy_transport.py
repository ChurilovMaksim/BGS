"""Exact compression/covariance, local bin exponent and factorial controls.
Finite constituents, not evidence for bounded literal tower occupancy.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
from math import ceil,prod
rng=Random(20431)

def trans(a):return list(zip(*a))
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in trans(b)] for row in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def reflector(v):
    s=sum(x*x for x in v);return [[F(i==j)-F(2*v[i]*v[j],s) for j in range(len(v))] for i in range(len(v))]
def nd(n,i,j):return min((i-j)%n,(j-i)%n)
# Pairwise independent but jointly dependent signs. Directly square the
# compressed matrices for exact rational orthogonal projections.
cov=comp=0
for n in (3,4,5,7):
    nstates=2**n.bit_length()
    signs=[[1-2*((a & (i+1)).bit_count()%2) for i in range(n)] for a in range(nstates)]
    for i in range(n):
        for j in range(n):
            assert sum(v[i]*v[j] for v in signs)==nstates*(i==j);cov+=1
    assert all(v[0]*v[1]*v[2]==1 for v in signs) # genuinely not jointly independent
    for rank in range(1,n+1):
        v=[rng.randrange(1,6) for _ in range(n)];w=[rng.randrange(1,6) for _ in range(n)]
        Q=mm(reflector(v),reflector(w));assert mm(trans(Q),Q)==eye(n)
        Fm=[row[:rank] for row in Q];P=mm(Fm,trans(Fm));assert mm(P,P)==P
        diag=[P[i][i] for i in range(n)]
        total=F(0)
        for z in signs:
            Pz=[[P[i][j]*z[j] for j in range(n)] for i in range(n)]
            direct=mm(Pz,P)
            total+=sum(x*x for row in direct for x in row)
        assert total/nstates==sum(q*q for q in diag)<=max(diag)*rank
        comp+=1
# Exact cyclic mixed-rank Holder/Young budget, including multiple
# occupancies concentrated on a few adjoining bins (no higher moment input).
bins=0
for n in (7,11,19,23):
    for k in (2,3,4,6):
        for trial in range(32):
            a=[rng.randrange(0,5) for _ in range(n)]
            a[trial%n]+=2+trial**2
            K=1+trial%3;r=trial%3
            width=min(2*K+1,n);near=min(2*r+1,n)
            R=[sum(a[l] for l in range(n) if nd(n,j,l)<=K) for j in range(n)]
            m=[sum(a[l] for l in range(n) if nd(n,j,l)<=r) for j in range(n)]
            nscore=sum(x*y**(k-1) for x,y in zip(a,m))
            rscore=sum(x*y**(k-1) for x,y in zip(R,m))
            # Cauchy controls the squared mixed sqrt(a*R) score by their
            # product, avoiding any rounding of square roots.
            bound=near**(k-1)*sum(x**k for x in a)
            assert nscore<=bound and rscore<=width*bound
            assert nscore*rscore<=width*bound*bound
            bins+=1
# Exact circular integration at every actual count breakpoint. Check a
# common-origin absolute difference, not just the signed difference of means.
def count(x,t,L,N):return sum((a-t)%N<L for a in x)
def falling(v,k):return prod(v-i for i in range(k)) if k<=v else 0
count_checks=0
for N in (7,13,19):
    for trial in range(16):
        x=[F(rng.randrange(0,16*N),16) for _ in range(N)]
        if trial%3==0:x[:N//2]=[F(1,3)]*(N//2)
        d=[F(rng.randrange(-17,18),13) for _ in x]
        y=[(u+v)%N for u,v in zip(x,d)];bins0=[int(u) for u in x]
        n=[bins0.count(j) for j in range(N)]
        z=[sum((abs(t) for i,t in enumerate(d) if bins0[i]==j),F(0)) for j in range(N)]
        L=F(2);M=max(abs(t) for t in d);r=ceil(L+2*M+2)
        m=[sum(n[l] for l in range(N) if nd(N,l,j)<=r) for j in range(N)]
        br=sorted({F(0),F(N)}|{(u-a)%N for u in x+y for a in (F(0),L)})
        cached=[(b-a,count(x,(a+b)/2,L,N),count(y,(a+b)/2,L,N)) for a,b in zip(br,br[1:])]
        for k in (2,3,4):
            moment=sum(nj**k for nj in n)
            ordinary=sum(h*cx**k for h,cx,cy in cached)
            assert moment<=ordinary<=3**k*moment
            bound=2*k*sum(zj*mj**(k-1) for zj,mj in zip(z,m))
            for fn in (lambda c:c**k,lambda c:falling(c,k)):
                err=sum(h*abs(fn(cx)-fn(cy)) for h,cx,cy in cached)
                assert err<=bound
            count_checks+=1
# Counterexample to replacing the covariance second moment in equation (4)
# by coordinate-wise second moment bounds. A common sign fixes every
# compressed singular value, even for an exactly flat rank-one projector.
for n in (3,5,11):
    P=[[F(1,n) for j in range(n)] for i in range(n)]
    rank=1;h=P[0][0]
    assert sum(x*x for row in P for x in row)==1>h*rank
print("exact Walsh orthogonality / rank-sensitive compressed covariance:",cov,comp)
print("exact clustered cyclic mixed-rank bin estimates:",bins)
print("exact ordinary/factorial common-origin and reverse critical-moment controls:",count_checks)
print("PASS: localized second moment, critical bin sums, and covariance guard; no native occupancy value.")
