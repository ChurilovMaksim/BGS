#!/usr/bin/env python3
"""Independent exact directional Hermitian realification, rank resilience,
two-Dirichlet cyclotomic, and compression controls."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
def req(b,msg):
    if not b: raise RuntimeError(msg)
def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def transpose(a): return list(map(list,zip(*a)))
def inertia(M):
    """Exact symmetric Schur-complement inertia; pivot on nonzero diagonal,
    else invert a 2-by-2 zero-diagonal off-diagonal pivot."""
    M=[list(map(Q,r)) for r in M]; neg=pos=zero=0
    while M:
        n=len(M)
        i=next((i for i in range(n) if M[i][i]),None)
        if i is not None:
            ix=[i]+[j for j in range(n) if j!=i]
            M=[[M[j][k] for k in ix] for j in ix]
            p=M[0][0];pos+=p>0;neg+=p<0
            M=[[M[j][k]-M[j][0]*M[0][k]/p for k in range(1,n)] for j in range(1,n)]
        else:
            ij=next(((i,j) for i in range(n) for j in range(i+1,n) if M[i][j]),None)
            if ij is None: zero+=n;break
            i,j=ij;ix=[i,j]+[k for k in range(n) if k not in ij]
            M=[[M[j][k] for k in ix] for j in ix]
            p=M[0][1];pos+=1;neg+=1
            M=[[M[j][k]-(M[j][0]*M[1][k]+M[j][1]*M[0][k])/p for k in range(2,n)] for j in range(2,n)]
    return neg,zero,pos

def count(A,z,y):
    # A represented as pair of rational real/imag matrices.
    U,V=A;n=len(U);a,b=z
    R=[[a*U[i][j]+b*V[i][j] for j in range(n)] for i in range(n)]
    I=[[a*V[i][j]-b*U[i][j] for j in range(n)] for i in range(n)]
    H=[[Q(R[i][j]+R[j][i],2)-(y if i==j else 0) for j in range(n)] for i in range(n)]
    K=[[Q(I[i][j]-I[j][i],2) for j in range(n)] for i in range(n)]
    M=[H[i]+[-v for v in K[i]] for i in range(n)]+[K[i]+H[i] for i in range(n)]
    neg,zero,pos=inertia(M)
    req(neg%2==zero%2==pos%2==0 and neg+zero+pos==2*n,'realified parity')
    return (zero+pos)//2
def zero(n):return [[Q(0)]*n for _ in range(n)]
def addm(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def subm(A,B):return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def cosine_upper(T):
    if T==1:return Q(0)
    # Strictly rational lower pi bound plus alternating cosine Taylor:
    # y≤π/(T+1), cos decreasing, cos y≤1−y²/2+y⁴/24.
    y=Q(3141592653589793,10**15)/(T+1)
    return 1-y*y/2+y**4/24
upper=rank=0
for n in range(2,5):
 for w in product([Q(0),Q(1,2),Q(1)],repeat=n):
    D=[[w[j] if i==(j+1)%n else Q(0) for j in range(n)] for i in range(n)]
    A=(D,zero(n))
    for T in (1,2,3):
        v=[Q(1) for i in range(n)]
        for k in range(T):v=[v[i]*w[(i+k)%n] for i in range(n)]
        for e in (Q(0),Q(1,4)):
            q=sum(a>e for a in v)
            y=cosine_upper(T)+e+e*e+Q(1,1000)
            for phase in ((Q(1),Q(0)),(Q(3,5),Q(4,5))):
                req(count(A,phase,y)<=q,'directional power rank')
                upper+=1
    # Rank-one complex perturbation with arbitrary magnitude: one nonzero column.
    for scale in (Q(-9),Q(1),Q(37)):
        U=zero(n);V=zero(n)
        for i in range(n):U[i][0]=scale*(i+1);V[i][0]=scale*(2-i)
        B=(addm(D,U),V)
        for phase in ((Q(1),Q(0)),(Q(3,5),Q(4,5)),(Q(0),Q(1))):
            for y in (Q(-1,2),Q(0),Q(1,2),Q(1)):
                req(abs(count(A,phase,y)-count(B,phase,y))<=1,'rank-one directional change')
                rank+=1
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def pmul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:c[i+j]+=x*y
    return trim(c)
def pdiv(a,b):
    a=trim(list(a));q=[Q(0)]*max(0,(len(a)-len(b)+1))
    while len(a)>=len(b):
        k=len(a)-len(b);v=a[-1]/b[-1];q[k]=v
        for j,y in enumerate(b):a[k+j]-=v*y
        trim(a)
    return trim(q),a
@lru_cache(None)
def cyclo(n):
    a=[Q(-1)]+[Q(0)]*(n-1)+[Q(1)]
    for d in range(1,n):
        if n%d==0:
            a,r=pdiv(a,cyclo(d));req(not r,'cyclotomic division')
    return a
def add(a,b):
    q=list(a)+[Q(0)]*max(0,len(b)-len(a))
    for i,x in enumerate(b):q[i]+=x
    return trim(q)
def scal(a,s):return trim([x*s for x in a])
def mono(k,n):return [Q(0)]*(k%n)+[Q(1)]
def same(a,b,n):req(not pdiv(add(a,scal(b,-1)),cyclo(n))[1],'exact cyclotomic identity')

sine=0
for T in range(1,31):
    n=2*(T+1)
    def u(j):return add(mono(j,n),scal(mono(-j,n),-1))
    h=scal(add(mono(1,n),mono(-1,n)),Q(1,2))
    B=[];A=[]
    for j in range(1,T+1):
        B=add(B,scal(pmul(u(j),u(j)),Q(-1,4)))
        A=add(A,scal(pmul(u(j),u(j-1)),Q(-1,4)))
    same(u(T+1),[],n)
    same(B,[Q(T+1,2)],n)
    same(A,pmul(h,B),n)
    sine+=3
# Exact scalar projection, arbitrary off-range leakage and perturbation
# annihilating the selected range. Coordinate projection is sufficient
# for independent controls, while Lean quantifies all orthonormal frames.
comp=0
for n in range(2,8):
 for k in range(1,n):
    S=[[Q(i==j and i<k) for j in range(n)] for i in range(n)]
    for w in (Q(-1,2),Q(0),Q(2,3)):
        A=[[w if i==j and i<k else (Q(0) if i<k and j<k else Q((i+1)*(j-2),7)) for j in range(n)] for i in range(n)]
        R=[[Q(0) if j<k else Q(i-j,3) for j in range(n)] for i in range(n)]
        want=[[w*x for x in row] for row in S]
        req(matmul(matmul(S,A),S)==want,'scalar exact')
        req(matmul(matmul(S,addm(A,R)),S)==want,'same compression')
        req(matmul(S,S)==S,'projection')
        comp+=3
# Boundary counterexample: compression of a nilpotent shift does not
# model its powers. Also exact equality at spectral threshold is included.
J=[[Q(0),Q(1)],[Q(0),Q(0)]]
req(count((J,zero(2)),(Q(1),Q(0)),Q(1,2))==1,'inclusive edge')
req(matmul(J,J)==zero(2),'nilpotent square')
req(Q(1,2)**2!=0,'compression cannot model square')
print(f'PASS {upper} exact directional upper inertia counts; {rank} rank perturbation counts; {sine} cyclotomic identities; {comp} projection checks; 3 controls')
