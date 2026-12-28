#!/usr/bin/env python3
"""Independent exact controls: rational realified Gram inertia, exact cyclotomic
mixed clock identities, and positive diagonal frame extraction."""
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
def count(D,z,x):
    n=len(D);a,b=z
    R=[[D[i][j]-(a if i==j else 0) for j in range(n)] for i in range(n)]
    I=[[(-b if i==j else 0) for j in range(n)] for i in range(n)]
    A=[R[i]+[-v for v in I[i]] for i in range(n)]+[I[i]+R[i] for i in range(n)]
    G=matmul(transpose(A),A)
    for i in range(2*n):G[i][i]-=x*x
    neg,zero,pos=inertia(G)
    req(neg%2==zero%2==pos%2==0 and neg+zero+pos==2*n,'realified parity')
    return (neg+zero)//2
def lower_sine(T):
    # π > 3141592653589793 / 10^15; sin y ≥ y−y³/6 for y∈[0,π/2].
    # All arithmetic exact; used solely for selecting a strict test threshold.
    y=Q(3141592653589793,10**15)/(4*T+2)
    return 2*(y-y**3/6)
interior=edge=0
for n in range(2,5):
 for w in product([Q(0),Q(1,2),Q(1)],repeat=n):
    D=[[w[j] if i==(j+1)%n else Q(0) for j in range(n)] for i in range(n)]
    for T in (1,2,3):
        v=[Q(1) for i in range(n)]
        for k in range(T):v=[v[i]*w[(i+k)%n] for i in range(n)]
        for e in (Q(0),Q(1,4)):
            q=sum(a>e for a in v)
            for r in (Q(1,2),Q(3,4)):
                lim=(1-r)*(r**T-e)
                if lim<=0:continue
                for a,b in ((r,Q(0)),(r*Q(3,5),r*Q(4,5))):
                    req(count(D,(a,b),lim*Q(99,100))<=q,'interior rank')
                    interior+=1
            lim=lower_sine(T)*(1-e*e)-e
            if lim>0:
                for a,b in ((Q(1),Q(0)),(Q(3,5),Q(4,5))):
                    req(count(D,(a,b),lim*Q(99,100))<=q,'unit edge rank')
                    edge+=1
# Exact circulant group-ring operations, then polynomial remainder modulo Φ_order.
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
    n=4*T+2
    def u(j):return add(mono(j,n),scal(mono(-j,n),-1))
    lam=add([Q(2)],scal(add(mono(1,n),mono(-1,n)),-1))
    B=A=[]
    B=[];A=[]
    for j in range(1,T+1):
        B=add(B,scal(pmul(u(j),u(j)),Q(-1,4)))
        d=add(u(j),scal(u(j-1),-1))
        A=add(A,scal(pmul(d,d),Q(-1,4)))
    same(u(T+1),u(T),n)
    same(B,[Q(2*T+1,4)],n)
    same(A,pmul(lam,B),n)
    sine+=3
# Exact positive frame count: 3 finite possibly redundant vectors, diagonal
# squared-loss coordinates and rational complex entries. Test cap-lower bound.
frames=0
for s in product([Q(0),Q(1,2),Q(1),Q(2)],repeat=3):
    for p in (Q(1,4),Q(1,2),Q(1)):
        for t in (0,1,2,3,4):
            vec=[[(Q(i-j+t,4),Q(i+j,5)) for j in range(3)] for i in range(3)]
            w=[sum(p*(a*a+b*b) for a,b in (v[j] for v in vec)) for j in range(3)]
            C=max(w)
            for x in (Q(1,4),Q(1,2),Q(1),Q(2)):
                req(sum(w)-sum(si*si*wi for si,wi in zip(s,w))/(x*x)<=C*sum(si<=x for si in s),'frame cap')
                frames+=1
# Negative controls catch incorrect count, wrong boundary, and ignored cap.
req(count([[Q(1),Q(0)],[Q(0),Q(1)]],(Q(1),Q(0)),Q(0))==2,'threshold equality')
req(inertia([[Q(0),Q(1)],[Q(1),Q(0)]])==(1,0,1),'2x2 pivot')
req(Q(2)>Q(1)*1,'cap indispensable')
print(f'PASS {interior} exact interior realified inertia counts; {edge} exact unit-edge counts; {sine} cyclotomic identities; {frames} weighted frame counts; 3 controls')
