"""Finite signed one-copy boundary, open excursions, and short-seam controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
from fractions import Fraction as F
from collections import defaultdict
from math import comb
import random
import numpy as np


def inv(p): return tuple(p.index(a) for a in range(len(p)))
def commutes(p):
    r=len(p)
    return all(p[(a+1)%r]==(p[a]+1)%r for a in range(r))
def rotate(p):
    r=len(p);return tuple((p[(a-1)%r]+1)%r for a in range(r))
def ncycles(p):
    seen=set();c=0
    for a in range(len(p)):
        if a not in seen:
            c+=1;b=a
            while b not in seen:seen.add(b);b=p[b]
    return c

permutation_cases=0
for r in range(2,9):
    der=[p for p in permutations(range(r)) if all(p[a]!=a for a in range(r))]
    assert sum(commutes(p) for p in der)==r-1
    for p in der:
        assert commutes(p)==(len({(p[a]-a)%r for a in range(r)})==1)
        q=rotate(p);ip=inv(p)
        c=ncycles(tuple(ip[q[a]] for a in range(r)))
        assert (c==r)==commutes(p)
        if not commutes(p):assert c<=r-1
        permutation_cases+=1

# Exact rational one-body orthogonal seams, with nontrivial powers.
def matmul(a,b):
    n=len(a);return [[sum((a[i][k]*b[k][j] for k in range(n)),F(0)) for j in range(n)] for i in range(n)]
def transpose(a):return list(map(list,zip(*a)))
def identity(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def house(v):
    n=len(v);s=sum(x*x for x in v)
    return [[F(i==j)-F(2*v[i]*v[j],s) for j in range(n)] for i in range(n)]
def power(u,h):
    if h<0:return power(transpose(u),-h)
    z=identity(len(u))
    for _ in range(h):z=matmul(z,u)
    return z

def prod(xs):
    t=F(1)
    for x in xs:t*=x
    return t

raw_checks=0
for n in (2,3):
    u=matmul(house(list(range(1,n+1))),house([2 if j==0 else -j for j in range(n)]))
    assert matmul(u,transpose(u))==identity(n)
    for r in range(2,5):
        der=[p for p in permutations(range(r)) if all(p[a]!=a for a in range(r))]
        for p in der:
            ip=inv(p);xs=list(product(range(n),repeat=r))
            for b in (tuple(range(r)),tuple(0 for _ in range(r)),tuple(a%2 for a in range(r))):
                us=[power(u,h+1) for h in b]
                observed=F(0)
                for x in xs:
                    for y in xs:
                        # output shifted by R: outgoing seam a arrives at a+1
                        observed+=prod(us[a][y[(a+1)%r]][x[a]]*us[a][y[ip[(a+1)%r]]][x[ip[a]]] for a in range(r))
                observed/=n**r
                if commutes(p):
                    predicted=prod(sum(power(u,b[a]-b[p[a]])[i][i] for i in range(n))/n for a in range(r))
                    assert observed==predicted
                    if all(b[a]==b[p[a]] for a in range(r)):assert observed==1
                else: assert abs(observed)<=F(1,n)
                raw_checks+=1

# Exact coefficientwise open boundary path budget. Use finite rational
# per-date variables as independent bits, arbitrary signed boundary matrix.
def add(a,b):
    z=defaultdict(F,a)
    for k,v in b.items():z[k]+=v
    return {k:v for k,v in z.items() if v}
def mul(a,b):
    z=defaultdict(F)
    for k,v in a.items():
        for l,w in b.items():
            assert not k&l
            z[k|l]+=v*w
    return {k:v for k,v in z.items() if v}
def norm(a):return sum(map(abs,a.values()),F(0))
def pmul(a,b):return [[add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]

rng=random.Random(20261227);open_cases=binary_cases=0
for _ in range(70):
    d=rng.randrange(2,10);N=rng.randrange(20,100)
    lam=1-F(1,N);q0={0:1-F(1,N),1:F(1,N)}
    K=[[{0:F(rng.randrange(-3,4),5),1:F(rng.randrange(-1,2),10)} for j in range(2)] for i in range(2)]
    A=[]
    for t in range(1,d):
        k=1<<t; q={0:lam*(1-F(1,N)),k:lam/N}
        err={0:F(1,N*N),k:-F(1,N*N)}
        a=add(q,err);b={0:F(1,2*N),k:-F(1,2*N)}
        c={0:F(-1,2*N*N),k:F(1,2*N*N)};D={0:F(1,2),k:F(1,10)}
        A.append([[a,c],[b,D]])
    B=[[{0:F(1)},{}],[{},{0:F(1)}]]
    for At in A:B=pmul(At,B)
    B=pmul(K,B);direct=add(B[0][0],B[1][1]);paths={};partial_norm=F(0);mixed_norm=F(0)
    aa=max(norm(a[0][0]) for a in A); bb=max(norm(a[1][0]) for a in A);cc=max(norm(a[0][1]) for a in A);rho=max(norm(a[1][1]) for a in A)
    Kn=max(norm(K[i][j]) for i in range(2) for j in range(2))
    for bits in product(range(2),repeat=d):
        z={0:F(1)}
        for t,at in enumerate(A):z=mul(at[bits[t+1]][bits[t]],z)
        z=mul(K[bits[0]][bits[-1]],z)
        paths=add(paths,z);binary_cases+=1
        if len(set(bits))==2:
            if bits[0] or bits[-1]:partial_norm+=norm(z)
            else:mixed_norm+=norm(z)
    assert paths==direct
    geom=F(1)/(1-rho); complete=(1+bb*cc*geom)**(d-1)
    budget=Kn*max(aa,F(1))**d
    assert mixed_norm<=budget*(complete-1)
    assert partial_norm<=budget*complete*((bb+cc)*geom+bb*cc*geom*geom)
    open_cases+=1

# Synthetic complex static S from the exact Schur construction; compare powers,
# rank bounds, and the actual two-column chronological boundary orientation.
rank_cases=chrono_cases=0;worst=0.
for n in (3,4,5):
    rng=np.random.default_rng(20261227+n)
    u=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    Q=np.kron(u,u.conj()); labels=[(a,b) for a in range(n) for b in range(n) if a!=b];lookup={x:i for i,x in enumerate(labels)};L=len(labels)
    ext=[a*n+b for a,b in labels]
    diag=np.zeros((n*n,n))
    for a in range(n):diag[a*n+a,a]=1
    Z=np.column_stack([np.eye(n)[:,a]-np.eye(n)[:,-1] for a in range(n-1)])
    cen=diag@np.linalg.qr(Z)[0]
    aa=cen.T@Q@cen;bb=cen.T@Q[:,ext];cc=Q[ext,:]@cen;D=Q[np.ix_(ext,ext)]
    S=D+cc@np.linalg.solve(np.eye(n-1)-aa,bb)
    full=diag@diag.T+np.zeros_like(Q)
    full[np.ix_(ext,ext)]=S
    assert np.linalg.norm(full.conj().T@full-np.eye(n*n))<1e-10
    for h in range(1,8):
        rank=np.linalg.matrix_rank(np.linalg.matrix_power(full,h)-np.linalg.matrix_power(Q,h),tol=1e-9)
        delta=np.linalg.matrix_power(S,h)-np.linalg.matrix_power(Q,h)[np.ix_(ext,ext)]
        assert rank<=2*h*(n-1)
        assert np.linalg.norm(delta,2)<=2+1e-10
        assert np.linalg.norm(delta,'fro')**2/L<=8*h/n+1e-10
        rank_cases+=1
    for r in (2,3,4):
        if n>3 and r==4:continue
        pp=[tuple((a+1)%r for a in range(r))]
        if r==4:pp.append((1,0,3,2))
        for p in pp:
            ip=inv(p);xx=[x for x in product(range(n),repeat=r) if all(x[a]!=x[ip[a]] for a in range(r))]
            if not xx:continue
            code=np.array([[lookup[(x[a],x[ip[a]])] for a in range(r)]for x in xx]);size=len(xx)
            T=np.ones((size,size),complex)
            for a in range(r):T*=S[np.ix_(code[:,a],code[:,a])]
            bs=tuple(a%2 for a in range(r));K=np.ones_like(T)
            for a in range(r):K*=np.linalg.matrix_power(S,bs[a]+1)[np.ix_(code[:,(a+1)%r],code[:,a])]
            # Exact direct seam-factor chronological sum, d=2, including two independent date masks.
            f0=np.array([.3+.2j if x[0]==x[-1] else 1 for x in xx]);f1=np.array([-.2j if x[0]==x[1] else 1 for x in xx])
            observed=np.trace(K@np.diag(f1)@T@np.diag(f0))
            direct=0j
            for i,x in enumerate(code):
                for j,y in enumerate(code):
                    w=f0[i]*f1[j]
                    for a in range(r):w*=S[y[a],x[a]]*np.linalg.matrix_power(S,bs[a]+1)[x[(a+1)%r],y[a]]
                    direct+=w
            worst=max(worst,abs(observed-direct));assert abs(observed-direct)<1e-8
            chrono_cases+=1
print('Exact cyclic centralizer/graph cases:',permutation_cases,'rational bare seam contractions:',raw_checks)
print('Exact open boundary Wiener cases:',open_cases,'binary paths:',binary_cases)
print('Synthetic static rank powers:',rank_cases,'chronological boundary checks:',chrono_cases,'max residual:',worst)
print('PASS: finite constituents only; no native asymptotic simulation.')
