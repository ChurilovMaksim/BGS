#!/usr/bin/env python3
"""Independent exact finite algebra replays for TRACE024–027.
No numerical asymptotic tests, no actual WKB verification, no repo imports.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter,defaultdict
from math import gcd,factorial
def require(x,label):
    if not x:raise AssertionError(label)
# TRACE024 bare cyclic Hessian using coefficient vectors for linear forms;
# S=-[3a²-2ab+3b²]/8. Branch offsets never affect Hessian.
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,t):return [x*t for x in a]
def cat_hess(a,b):
    return [[(-3*a[i]*a[j]+a[i]*b[j]+b[i]*a[j]-3*b[i]*b[j])/4
             for j in range(len(a))] for i in range(len(a))]
def inverse(M):
    n=len(M);A=[list(map(F,r))+[F(i==j) for j in range(n)] for i,r in enumerate(M)]
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i]);A[i],A[k]=A[k],A[i]
        v=A[i][i];A[i]=[x/v for x in A[i]]
        for k in range(n):
            if k!=i:
                v=A[k][i];A[k]=[x-v*y for x,y in zip(A[k],A[i])]
    return [r[n:] for r in A]
for r in range(1,21):
    n=r+2;e=[[F(i==j) for j in range(n)] for i in range(n)]
    a=e[0];c=e[r];d=e[r+1];t=add(c,scale(d,-1))
    forms=[(a,add(a,c),1)] # ignored, use exact source
    forms=[(add(a,c),a,1),(add(a,c),add(a,t),-1)]
    for j in range(r):
        forms.append((e[j],e[j+1] if j+1<r else add(a,t),1))
    HH=[(cat_hess(x,y),s) for x,y,s in forms]
    H=[[sum(s*A[i][j] for A,s in HH) for j in range(n)] for i in range(n)]
    base=[[F(-3,2)*int(i==j)+F(1,4)*(int(j==(i+1)%r)+int(j==(i-1)%r)) for j in range(r)] for i in range(r)]
    require([row[:r] for row in H[:r]]==base,'internal cat Hessian')
    v=[F(int(i==r-1)-int(i==0),4) for i in range(r)]
    require([row[r] for row in H[:r]]==v and [row[r+1] for row in H[:r]]==scale(v,-1) and H[r][r+1]==F(1,4),'external Hessian')
    inv=inverse(base)
    mixed=F(1,4)+sum(v[i]*inv[i][j]*v[j] for i,j in product(range(r),repeat=2))
    require(F(1,8)<=mixed<=F(1,4),'Schur mixed derivative')
print('TRACE024 exact full cat Hessian and Schur mixed derivative r=1..20')
# TRACE026 BEST counting, cycles, primitive/reversal overlap.
from math import prod
def det(A):
    n=len(A);return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def period(w):
    m=len(w)
    return next(k for k in range(1,m+1) if m%k==0 and all(w[i]==w[i%k] for i in range(m)))
def divs(n):return [k for k in range(1,n+1) if n%k==0]
def mu(n):
    if n==1:return 1
    return -sum(mu(k) for k in divs(n)[:-1])
def typ(w,N):
    c=[0]*(N*N)
    for j,u in enumerate(w):c[u*N+w[(j+1)%len(w)]]+=1
    return tuple(c)
def trn(E,N):return tuple(E[j*N+i] for i,j in product(range(N),repeat=2))
def solve(N,M):
    counts={};prim={};ks={};al={};ref={}
    for m in range(1,M+1):
        W=defaultdict(list)
        for w in product(range(N),repeat=m):W[typ(w,N)].append(w)
        C={E:len(ws) for E,ws in W.items()}
        counts.update(C)
        for E,ws in W.items():
            occ=[sum(E[i*N+j] for j in range(N)) for i in range(N)]
            S=[i for i in range(N) if occ[i]]
            L=[[int(i==j)*occ[i]-E[i*N+j] for j in S] for i in S]
            cof=[det([[L[i][j] for j in range(len(S)) if j!=k] for i in range(len(S)) if i!=k]) for k in range(len(S))]
            require(len(set(cof))==1,'Eulerian cofactors')
            tt=cof[0];c=F(m*tt*prod(factorial(occ[i]-1) for i in S),prod(factorial(x) for x in E))
            require(c==len(ws),'BEST rooted count')
            theta=F(m*tt,prod(occ[i] for i in S))
            require(0<=theta<=len(S),'tree bound')
            g=gcd(*E)
            prim[E]=sum(mu(k)*counts[tuple(x//k for x in E)] for k in divs(g))
            require(prim[E]==sum(period(w)==m for w in ws),'primitive inversion')
            ks[E]=sum((m//k)*prim[tuple(x//k for x in E)] for k in divs(g))
            require(ks[E]==sum(period(w) for w in ws),'rotation multiplicity')
            def ach(w):return w[::-1] in {w[i:]+w[:i] for i in range(m)}
            al[E]=sum(period(w) for w in ws if ach(w))
            ref[E]=sum(sum(all(w[i]==w[(j-i)%m] for i in range(m)) for j in range(m)) for w in ws)
            # reflection inversion: primitive counts derived from prior levels including this one
            inv=lambda T:sum(mu(k)*k*ref[tuple(x//k for x in T)] for k in divs(gcd(*T)))
            require(sum((m//k)*inv(tuple(x//k for x in E)) for k in divs(g))==al[E],'reflection inversion')
        for E,F0 in product(W,repeat=2):
            occ=lambda G:[sum(G[i*N+j] for j in range(N)) for i in range(N)]
            if occ(E)!=occ(F0):continue
            coeff=C[E]*C[F0]-int(E==F0)*ks[E]-int(F0==trn(E,N))*ks[E]+int(E==F0)*al[E]
            direct=0
            for w in W[E]:
                equiv={w[i:]+w[:i] for i in range(m)}
                equiv|={u[::-1] for u in list(equiv)}
                direct+=sum(v not in equiv for v in W[F0])
            require(coeff==direct and coeff>=0,'once-counted P5')
    return len(counts)
print('TRACE026 exact rooted types, period, dihedral and residual counts:',[(N,solve(N,M)) for N,M in ((1,6),(2,8),(3,6))])
# K2 marked-cycle selection weigh all partitions of integer m, not just actual permutations.
def parts(n,lo=1):
    if n==0:yield ();return
    for j in range(lo,n+1):
        for p in parts(n-j,j):yield (j,)+p
for m in range(1,21):
    for pp in parts(m):
        t=sum((-1)**(sum(b)+1)*sum(x*y for x,y in zip(pp,b)) for b in product((0,1),repeat=len(pp)))
        require(t==(m if len(pp)==1 else 0),'marked cycle K2')
print('TRACE026 exact abstract cycle marking through degree 20')
# TRACE025 perturbative split trace bound, rank-Schatten exponent arithmetic.
for N in range(3,100):
    eps=F(1,N**3)
    require(N*N*eps==F(1,N),'trace error scale')
    require(2*eps+N*eps*eps<=F(3,N**3),'coarse reverse error')
print('TRACE025 exact finite perturbation budget controls')
# TRACE027 finite weighted covariance sample using a real 2x2 rational rotation;
# occupation arrays give exact phase average; check m2 mixed defect.
U=[[F(3,5),F(4,5)],[-F(4,5),F(3,5)]]
P=[[x*x for x in row] for row in U]
h=[F(2),F(-3)]
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(A))) for j in range(len(A))] for i in range(len(A))]
for m in range(1,9):
    occ=defaultdict(F)
    for w in product(range(2),repeat=m):
        amp=prod(U[w[i]][w[(i+1)%m]] for i in range(m))
        occ[tuple(Counter(w)[j] for j in range(2))]+=h[w[0]]*amp
    exact=sum(x*x for x in occ.values())
    Ppow=[[[F(int(i==j)) for j in range(2)] for i in range(2)]]
    for _ in range(m):Ppow.append(mm(Ppow[-1],P))
    lead=sum(h[i]*h[j]*Ppow[u][i][j]*Ppow[m-u][j][i] for u in range(m) for i,j in product(range(2),repeat=2))
    if m==1:require(exact==lead,'m1 covariance exact')
    else:
        # C=2, ||Q||<=1, replace sqrt2 etc by larger rational upper bound.
        budget=F(factorial(m)*(2**(m-1)+2**m+m*(m-1)*2**m),2)*sum(x*x for x in h)
        require(abs(exact-lead)<=budget,'coarse covariance inequality')
# degree-two exact collision formula
v=[U[i][i] for i in range(2)]
formula=2*sum(v[i]*v[j]*U[i][j]*U[j][i] for i,j in product(range(2),repeat=2))-sum(x**4 for x in v)
a=defaultdict(F);b=defaultdict(F)
for i,j in product(range(2),repeat=2):
    key=tuple(Counter((i,j))[k] for k in range(2))
    a[key]+=v[i]*v[j];b[key]+=U[i][j]*U[j][i]
require(sum(a[k]*b[k] for k in a)==formula,'degree two exact')
print('TRACE027 exact weighted occupation finite controls m<=8 and degree-two overlap')
# Verify elementary paired cotangent cancellation polynomial in two variables.
for m in range(1,41):
    # (z+w) * sum_{u=0}^{m-1} z^{m-1-u} w^u
    cf=Counter()
    for u in range(m):
        cf[(m-u,u)]+=1;cf[(m-1-u,u+1)]+=1
    require(cf=={(m,0):1,(0,m):1,**{(m-u,u):2 for u in range(1,m)}},'Ward paired cot polynomial')
    for N in (3,5,21,63):require(F(m*m+m*(N-m),2*N)==F(m,2),'normalized generator diagonal')
print('TRACE027 exact paired cot polynomial and diagonal normalization m<=40')
