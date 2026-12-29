"""Finite witness only; no simulation certifies the all-base, all-level estimate.
Run in normal CPython. Ranks/transport masses exact except in the SVD experiment.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:
    raise SystemExit("ERROR: checker requires normal Python")
import itertools as I, math, random, json
from fractions import Fraction as F
import numpy as np
rng=random.Random(82731); nrng=np.random.default_rng(20261229); cnt={}
def inc(k,n=1):cnt[k]=cnt.get(k,0)+n
def table(B):
    nr,nc=len(B),len(B[0]);r=[sum(x) for x in B];s=list(map(sum,zip(*B)))
    N=sum(r); assert all(r+s)
    ds=sum(b*(2-F(b,r[i])-F(b,s[j])) for i,row in enumerate(B) for j,b in enumerate(row))
    M=[(i,j,b) for i,row in enumerate(B) for j,b in enumerate(row) if 2*b>max(r[i],s[j])]
    assert len({i for i,j,b in M})==len({j for i,j,b in M})==len(M)
    assert N-sum(b for i,j,b in M)<=2*ds
    assert sum(abs(r[i]-s[j]) for i,j,b in M)<=4*ds
    assert all(min(r[i],s[j])*2>max(r[i],s[j]) for i,j,b in M)
    dr=F(1)-sum(F(b*b,N*r[i]) for i,row in enumerate(B) for b in row)
    dc=F(1)-sum(F(b*b,N*s[j]) for row in B for j,b in enumerate(row))
    assert 0<=dr<=1 and 0<=dc<=1 and dr+dc==ds/N
    return r,s,N,M,ds
# Enumerate all positive-marginal small rectangular overlap tables, each physically
# realizable by a permutation unitary on a basis allocated according to the cells.
for shape,vals in [((2,2),range(5)),((2,3),range(4)),((3,2),range(3)),((3,3),range(3))]:
    nr,nc=shape
    for v in I.product(vals,repeat=nr*nc):
        B=[v[i*nc:(i+1)*nc] for i in range(nr)]
        if min(map(sum,B)) and min(map(sum,zip(*B))):table(B);inc('exact_rectangular_tables')
# Positive rational, non-permutation unitaries via rational Householder reflections.
for N in range(3,19):
    for _ in range(5):
        h=[rng.randrange(1,7) for _ in range(N)];L=sum(z*z for z in h)
        U=[[F(int(i==j))-F(2*h[i]*h[j],L) for j in range(N)] for i in range(N)]
        assert all(sum(U[k][i]*U[k][j] for k in range(N))==int(i==j) for i in range(N) for j in range(N))
        def labels():
            k=rng.randrange(1,N+1);v=list(range(k))+rng.choices(range(k),k=N-k);rng.shuffle(v);return v
        a,b=labels(),labels()
        B=[[F(0) for _ in range(max(b)+1)] for _ in range(max(a)+1)]
        for i,j in I.product(range(N), repeat=2):B[a[i]][b[j]]+=U[j][i]**2
        table(B);inc('exact_rational_quantum_tables')
def splitlog(R,S,t,o): return math.floor((math.log(R)-o)/t)!=math.floor((math.log(S)-o)/t)
# Common rank-bin shift stress: exact by partitioning offsets at all finitely many
# rank discontinuities; only elementary logs, interval lengths, SVD below are float.
def binsweep(B,t):
    r,s,N,M,ds=table(B); edges=sorted({0.0,t,*[math.log(x)%t for x in r+s]});integral=0.0
    for lo,hi in zip(edges,edges[1:]):
        if hi-lo<1e-14:continue
        o=(hi+lo)/2; key=lambda n:math.floor((math.log(n)-o)/t)
        ks={key(n) for n in r+s};R={k:math.floor(math.exp(o+(k+1)*t)+1e-12) for k in ks}
        keep=[(i,j,b) for i,j,b in M if key(r[i])==key(s[j])];missing=N-sum(b for i,j,b in keep)
        assert all(n<=R[key(n)]<=math.exp(t)*n+1e-9 for n in r+s)
        dim=sum(R[k]*max(sum(key(x)==k for x in r),sum(key(x)==k for x in s)) for k in ks)
        assert dim<=math.exp(t)*(N+missing)+1e-8
        integral+=missing*(hi-lo)/t;inc('log_bin_cells')
    assert integral<=float(2*ds+4*ds/t)+1e-8;inc('log_bin_tables')
for _ in range(250):
    m=rng.randrange(2,7);B=[[rng.randrange(5) for j in range(m)] for i in range(m)]
    for i in range(m):B[i][i]+=rng.randrange(3,230)
    binsweep(B,rng.choice([.017,.063,.17,.33]))
# Positive ratios: true same-bin polar completions with padded target/source, and
# deliberately misaligned rank charts. Direct SVD optimizer vs Hilbert-Schmidt error.
def haar(n):
    z=nrng.normal(size=(n,n))+1j*nrng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*(np.diag(r)/np.abs(np.diag(r))).conj()
def polar_test(rs,ss):
    n=sum(rs); assert n==sum(ss);t=.39
    for _ in range(4):
        # Paired charts can be intentionally close or unrelated.
        U=haar(n) if _%2 else np.eye(n,dtype=complex)
        def phys(ranks):
            v=I.accumulate([0]+ranks); v=list(v); return [list(range(v[i],v[i+1])) for i in range(len(ranks))]
        p,q=phys(rs),phys(ss)
        B=np.array([[np.linalg.norm(U[np.ix_(B,A)])**2 for B in q] for A in p])
        o=rng.uniform(.001,t-.001);key=lambda n:math.floor((math.log(n)-o)/t)
        K=sorted({key(n) for n in rs+ss})
        R={k:math.floor(math.exp(o+(k+1)*t)+1e-12) for k in K}
        def ext(P):
            m=n;out=[]
            for k in K:
                blocks=[A for A in P if key(len(A))==k];maxct=max(sum(key(z)==k for z in rs),sum(key(z)==k for z in ss))
                for A in blocks+[[] for i in range(maxct-len(blocks))]:
                    out.append((k,A+list(range(m,m+R[k]-len(A)))));m+=R[k]-len(A)
            return m,out
        dim,ep=ext(p);dim2,eq=ext(q); assert dim==dim2
        Up=np.eye(dim,dtype=complex);Up[:n,:n]=U;T=np.zeros_like(Up);sm=0
        pairs=[(i,j,B[i,j]) for i in range(len(rs)) for j in range(len(ss)) if 2*B[i,j]>max(rs[i],ss[j])+1e-10 and key(rs[i])==key(ss[j])]
        for k in K:
            A=[z[1] for z in ep if z[0]==k];D=[z[1] for z in eq if z[0]==k]
            chosen=[(next(x for x in A if p[i][0] in x),next(x for x in D if q[j][0] in x)) for i,j,b in pairs if key(rs[i])==k]
            remA=[x for x in A if all(x!=a for a,d in chosen)];remD=[x for x in D if all(x!=d for a,d in chosen)]
            for a,d in chosen+list(zip(remA,remD)):
                m=Up[np.ix_(d,a)];X,sv,Y=np.linalg.svd(m);T[np.ix_(d,a)]=X@Y;sm+=np.sum(sv)
        assert np.linalg.norm(T.conj().T@T-np.eye(dim))<1e-10
        dt=np.linalg.norm(T-Up)**2;assert abs(dt-(2*dim-2*sm))<1e-9
        assert dt<=2*(dim-sum(b for i,j,b in pairs))+1e-9;inc('numeric_polar_completions')
for x,y in [([5,6],[6,5]),([7,3,2],[4,4,4]),([3,5,7],[6,9]),([17,19,21],[16,20,21]),([31,1],[32])]:
    polar_test(x,y)
# Ordered-pair weighted Hamming anti-commuting-cost identity for internal SIGNED
# coordinate isometries (even on concordant destinations there may be nonzero cost).
for _ in range(550):
    ranks=[1,1,1,2,2,3,3,3,3];N=sum(ranks);blocks=[];q=0
    for r in ranks:blocks.append(list(range(q,q+r)));q+=r
    def router():
        p=list(range(len(ranks)))
        for r in set(ranks):
            ix=[i for i,z in enumerate(ranks) if z==r];y=ix.copy();rng.shuffle(y)
            for i,j in zip(ix,y):p[i]=j
        U=np.zeros((N,N),dtype=np.int64)
        for i,j in enumerate(p):
            y=blocks[j].copy();rng.shuffle(y)
            for a,b in zip(blocks[i],y):U[b,a]=rng.choice([-1,1])
        return p,U
    p,U=router();q,V=router();bad=sum(r for i,r in enumerate(ranks) if p[q[i]]!=q[p[i]])
    assert np.sum((U@V-V@U)**2)>=2*bad
    # Replacing a permutation on some columns and reallocating changed columns
    # incurs *exact* weighted cost if unchanged isometries are preserved.
    T=U.copy()
    for i in range(len(ranks)):
        if p[i]!=q[i]:T[:,blocks[i]]=V[:,blocks[i]]
    assert np.array_equal(T.T@T,np.eye(N,dtype=np.int64)) and np.sum((T-U)**2)==2*sum(r for i,r in enumerate(ranks) if p[i]!=q[i])
    inc('weighted_commutators_and_lifts')
for n in [3,5,11,101,1009,1681,68921]:
    for k in [F(0),F(1,3),F(1)]:
        B=[[n-2+k,1-k],[1-k,k]];*_,ds=table(B);assert ds/(2*n)<=1-F((n-2)**2,n*(n-1));inc('giant_negative')
    r,s,N,M,ds=table([[1] for i in range(n if n<2000 else 31)])
    assert sum(F(b*b,N*r[i]) for i,row in enumerate([[1] for i in range(len(r))]) for b in row)==1
    assert ds>0;inc('one_sided_negative')
for m in [2,3,10,101,10001]:
    B=[[m,0],[1,m]];r,s,N,M,ds=table(B);assert r!=s and len(M)==2 and all(r[i]!=s[j] for i,j,_ in M)
    assert ds/N<=F(3,m);inc('nearby_unequal_negative')
print(json.dumps({'status':'PASS','coverage':cnt,'boundary':'finite checks only; physical asymptotic and external stability are not certified by computation'},sort_keys=True))
