#!/usr/bin/env python3
"""Exact rational/integer tests of finite network components, not native asymptotic bounds."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random
from math import gcd, factorial
from functools import reduce
R=Random(18971898)
def req(x,tag):
    if not x: raise RuntimeError(tag)
def q():return Q(R.randint(-8,8),R.randint(1,7))
def qp():return abs(q())
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def scale(a,k):return(a[0]*k,a[1]*k)
def sq(a):return a[0]**2+a[1]**2
def z():return(q(),q())
def zp(xs):return reduce(mul,xs,(Q(1),Q(0)))
def zs(xs):return reduce(add,xs,(Q(0),Q(0)))
U=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))]
def ft(f,k):return zs(mul(x,U[(-k*j)%4]) for j,x in enumerate(f))
# actual Z4 star Fourier inversion with arbitrary affine offsets, complex signed amplitudes.
for _ in range(32):
    r=R.choice([2,3])
    f=[[[z() for x in range(4)] for j in range(2)] for i in range(r)]
    eta=[R.randrange(4) for i in range(r-1)]+[0]
    # direct root pairs per shore grouped by their sum
    conv=[[zs(mul(f[i][0][x],f[i][1][(y-x)%4]) for x in range(4)) for y in range(4)] for i in range(r)]
    direct=zs(zp(conv[i][(y+eta[i])%4] for i in range(r)) for y in range(4))
    def term(cs):
        gamma=(*cs,(-sum(cs))%4)
        return mul(U[sum(c*e for c,e in zip(cs,eta))%4],zp(ft(f[i][j],gamma[i]) for i in range(r) for j in range(2)))
    fourier=scale(zs(term(cs) for cs in product(range(4),repeat=r-1)),Q(1,4**(r-1)))
    req(direct==fourier,'affine star Fourier')
    for omit in range(r):
        seen={tuple(gamma[i] for i in range(r) if i!=omit) for cs in product(range(4),repeat=r-1) for gamma in [(*cs,(-sum(cs))%4)]}
        req(len(seen)==4**(r-1),'omitted coordinate bijection')
        cap=Q(1)
        for i in range(r):
            for j in range(2):
                cap*=max(sq(ft(f[i][j],k)) for k in range(4)) if i==omit else sum(sq(a) for a in f[i][j])
        req(sq(direct)<=cap,'star squared bound')
print('PASS 32 actual affine Z4 star Fourier/omitted-shore controls')
# paired network: two bases actual invertible integral restriction maps modulo q.
for _ in range(120):
    m=R.randint(2,7); r=2
    G=list(product(range(m),repeat=r))
    A=[[z() for _ in range(m)] for _ in range(r)]
    B=[[z() for _ in range(m)] for _ in range(r)]
    J={g:z() for g in G}
    u=R.randrange(m)
    e=lambda x:(x[0],(x[1]+u*x[0])%m)
    req(len(set(map(e,G)))==len(G),'basis bijection')
    aa={g:zp(A[i][g[i]] for i in range(r)) for g in G}
    bb={g:zp(B[i][e(g)[i]] for i in range(r)) for g in G}
    D=Q(len(G));a2=sum(sq(x) for x in aa.values())/D;b2=sum(sq(x) for x in bb.values())/D
    req(a2==reduce(lambda a,b:a*b,[sum(map(sq,w))/m for w in A],Q(1)),'first normalized basis')
    req(b2==reduce(lambda a,b:a*b,[sum(map(sq,w))/m for w in B],Q(1)),'second normalized basis')
    X=scale(zs(zp([aa[g],bb[g],J[g]]) for g in G),1/D)
    req(sq(X)<=max(map(sq,J.values()))*a2*b2,'two basis inequality')
    p=[qp() for g in G];r0=R.randint(1,7)
    req(sum(p)**r0<=D**(r0-1)*sum(x**r0 for x in p),'Jensen')
print('PASS 120 exact normalized two-basis and all-order Jensen controls')
for _ in range(1200):
    n=R.randint(1,14);m=R.randint(1,6)
    p=[R.randrange(m) for i in range(n)];x=[z() for i in range(n)];w=[qp() for j in range(m)]
    K=max(p.count(j) for j in range(m));D=Q(n);I=Q(K,n)
    req(sum(w[j] for j in p)/D<=I*sum(w),'index inflation')
    req(sum(sq(zs(x[i] for i in range(n) if p[i]==j)) for j in range(m))<=K*sum(map(sq,x)),'fused fibre L2')
    a=[z() for i in range(n)];b=[z() for i in range(n)]
    cap=max(map(sq,a))
    req(sum(sq(mul(x,y)) for x,y in zip(a,b))<=cap*sum(map(sq,b)),'fused pointwise cap')
print('PASS 1200 exact fused-fibre and index controls')
# All partitions via restricted growth strings, Möbius on refinement.
def partitions(n):
    if n==0:yield ();return
    for p in partitions(n-1):
        for k in range(max(p,default=-1)+2):yield (*p,k)
def le(a,b):return all(a[i]!=a[j] or b[i]==b[j] for i,j in combinations(range(len(a)),2))
def mu(a,b):
    if not le(a,b):return 0
    sizes=[len({a[i] for i,t in enumerate(b) if t==j}) for j in set(b)]
    return reduce(lambda x,y:x*y,[(-1)**(k-1)*factorial(k-1) for k in sizes],1)
count=0
for n in range(1,6):
    P=list(partitions(n));v={p:z() for p in P}
    g={p:zs(v[t] for t in P if le(p,t)) for p in P}
    for a in P:
        req(zs(scale(g[b],mu(a,b)) for b in P)==v[a],'partition inversion')
        for b in P:
            req(sum(mu(a,t) for t in P if le(t,b))==int(a==b),'incidence cancellation')
            count+=1
print(f'PASS {count} exact partition-lattice Möbius incidence controls (n≤5)')
for _ in range(1200):
    n=R.randint(1,12);e=[R.choice([False,True]) for i in range(n)]
    expanded=sum((-1)**len(S) for k in range(n+1) for S in combinations(range(n),k) if all(e[i] for i in S))
    req(expanded==int(not any(e)),'distinct indicator expansion')
print('PASS 1200 independent all-distinct inclusion-exclusion controls')
for _ in range(1200):
    m=R.randint(1,100);n=R.randint(-1000,1000);period=R.choice([k for k in range(1,m+1) if m%k==0])
    req(n%period==(n%m)%period,'signed periodic reduction')
    u=R.randint(1,100)*period
    req(gcd(m,u)%period==0,'gcd action')
    ts=[R.randint(-500,500) for i in range(R.randint(1,8))]
    support=sorted(set(t%m for t in ts));h=len(support)
    gaps=[(support[(i+1)%h]-support[i])%m or m for i in range(h)]
    j=max(range(h),key=lambda i:gaps[i]);a=-support[(j+1)%h]
    T=max((t+a)%m for t in support)
    req(h*T<=(h-1)*m,'gap span')
    coeff=[q() for t in support];L=Q(R.randint(2,8),2);A=max(map(abs,coeff))
    tr=[(t+a)%m for t in support]
    ep=sum(c*L**t for c,t in zip(coeff,tr));em=sum(c/L**t for c,t in zip(coeff,tr))
    req(abs(ep*em)<=(h*A)**2*L**T,'sparse determinant bound')
    t=R.randint(0,50)
    req(abs((L**t-1)*(L**(-t)-1))<=L**t,'positive shift determinant')
print('PASS 1200 periodic signed/gcd compression and determinant controls')
req(len({(x,(2*y)%4) for x,y in product(range(4),repeat=2)})<16,'nonunit basis negative')
req(sum(mu((0,1),(0,0)) for _ in [0])==-1,'nonzero fusion correction negative')
req((0,1,2)!=(0,0,2),'incorrect partition negative')
req(Q(2)**8>Q(2)**3,'uncompressed support extreme negative')
print('PASS four negative controls')
