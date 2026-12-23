"""Finite exact bookkeeping for near-match ranks, deck convolution and kinetic norms.

The examples are finite algebra and inequalities, not simulations of the actual
large-N spectrum or certificates of the asymptotic analytic estimates.
"""
from fractions import Fraction as Q
from itertools import product

def need(ok, label):
    if not ok:
        raise ArithmeticError(label)

def rank(m, edges):
    par=list(range(m))
    def root(x):
        while par[x]!=x:
            par[x]=par[par[x]]
            x=par[x]
        return x
    ans=0
    for i,j in edges:
        a,b=root(i),root(j)
        if a!=b:
            par[a]=b;ans+=1
    return ans

ncheck=0
for m in range(3,27):
    for d in range(1,m):
        for L in range(1,m+1):
            # Test arbitrary contiguous witness and several removed sites.
            for start in (0,m//2,m-1):
                es=[((start+i)%m,(start+i+d)%m) for i in range(L)]
                for drop in (set(),{0},{m//2},{0,m-1}):
                    left=[(i,j) for i,j in es if i not in drop and j not in drop]
                    need(len(left)>=L-2*len(drop),'exceptional incidence')
                    need(4*rank(m,left)>=len(left),'nonzero-shift witness rank')
                    ncheck+=1
print('PASS: nonzero-shift witness ranks',ncheck)

# Incoherent affine-deck product with an exact uniform-plus-point distribution.
# This checks the transform/product structure in a finite toy example.
for N in (3,5,7):
    G=list(product(range(N),repeat=2))
    def add(a,b):return ((a[0]+b[0])%N,(a[1]+b[1])%N)
    def S(a):return ((3*a[0]+4*a[1])%N,(2*a[0]+3*a[1])%N)
    eps=Q(2,5); uni=Q(1,N*N)
    p={v:(1-eps)*uni+(eps if v==(0,0) else 0) for v in G}
    d={(0,0):Q(1)}
    for b in range(1,7):
        nd={v:Q(0) for v in G}
        for x,px in p.items():
            for y,py in d.items():
                nd[add(x,S(y))]+=px*py
        d=nd
        need(sum(d.values())==1,'deck probability')
        need(all(d[v]==(1-eps**b)*uni+(eps**b if v==(0,0) else 0) for v in G),'affine convolution')
        need(max(abs(N*N*d[v]-1) for v in G)==(N*N-1)*eps**b,'relative density')
print('PASS: finite affine deck convolution')

# Weighted Young / Holder consequence in the occupancy derivative bound.
for n in ((0,1,4,0,2),(1,1,1,1,1),(10,0,0,0,0),(2,5,0,1,7,3,4)):
    N=len(n); K=[Q(1,1+min(i,N-i)**2) for i in range(N)]
    C=[sum(K[(i-j)%N]*n[j] for j in range(N)) for i in range(N)]
    need(sum(n[i]*C[i]**2 for i in range(N))<=sum(K)**2*sum(x**3 for x in n),'cubic occupancy convolution')
print('PASS: cubic occupancy convolution')

# Gaussian rationals for kinetic derivative of a two-eigenphase unitary.
Z=(Q(0),Q(0)); O=(Q(1),Q(0)); I=(Q(0),Q(1))
def addz(a,b):return (a[0]+b[0],a[1]+b[1])
def mulz(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return (a[0],-a[1])
def sz(xs):
    a=Z
    for b in xs:a=addz(a,b)
    return a
def powz(a,k):
    if k<0:a=cj(a);k=-k
    out=O
    for _ in range(k):out=mulz(out,a)
    return out
def abs2(a):return a[0]**2+a[1]**2
u=((Q(3,5),Q(4,5)),(Q(5,13),Q(-12,13)))
A=((Q(2),Q(0)),(Q(1),Q(3)),(Q(1),Q(-3)),(Q(-1),Q(0)))
def mm(a,b):
    return tuple(sz(mulz(a[2*i+k],b[2*k+j]) for k in range(2)) for i in range(2) for j in range(2))
def diag(a,b):return (a,Z,Z,b)
for m in range(1,15):
    sm=[Z]*4
    for j in range(m):
        q=mm(mm(diag(powz(u[0],j),powz(u[1],j)),A),diag(powz(u[0],-j),powz(u[1],-j)))
        sm=[addz(x,y) for x,y in zip(sm,q)]
    lhs=sum(abs2(x) for x in sm)/Q(8) # normalized HS, with 1/N derivative factor
    rhs=Q(0)
    for i,j in product(range(2),repeat=2):
        c=mulz(u[i],cj(u[j]))
        rhs+=abs2(A[2*i+j])*abs2(sz(powz(c,l) for l in range(m)))/Q(8)
    need(lhs==rhs,'kinetic geometric-sum normalization')
print('PASS: exact kinetic derivative norm')
