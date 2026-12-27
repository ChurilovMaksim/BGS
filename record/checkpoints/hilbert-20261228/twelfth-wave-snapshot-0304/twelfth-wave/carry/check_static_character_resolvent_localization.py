#!/usr/bin/env python3
"""Exact rational Jacobi and log coefficients, character/orbit counts and
simultaneous relink + window inclusion-exclusion. No native mean evaluation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from math import gcd,prod


def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def zero(n,m=None):return [[F(0)]*(m if m is not None else n) for _ in range(n)]
def tr(A):return [list(x) for x in zip(*A)] if A else []
def add(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def sm(c,A):return [[c*x for x in row] for row in A]
def sub(A,B):return add(A,sm(-1,B))
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def kron(A,B):return [[A[i][j]*B[k][l] for j,l in product(range(len(A)),range(len(B)))] for i,k in product(range(len(A)),range(len(B)))]
def trace(A):return sum(A[i][i] for i in range(len(A)))
def minor(A,I):return [[A[i][j] for j in I] for i in I]
def powmat(A,n):
    z=eye(len(A))
    for _ in range(n):z=mm(z,A)
    return z

def det(A):
    A=[row[:] for row in A];n=len(A);out=F(1)
    for j in range(n):
        p=next((k for k in range(j,n) if A[k][j]),None)
        if p is None:return F(0)
        if p!=j:A[p],A[j]=A[j],A[p];out=-out
        v=A[j][j];out*=v
        for k in range(j+1,n):
            c=A[k][j]/v
            if c:
                for l in range(j,n):A[k][l]-=c*A[j][l]
    return out

def inv(A):
    n=len(A);B=[r[:]+e for r,e in zip(A,eye(n))]
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j]);B[k],B[j]=B[j],B[k]
        v=B[j][j];B[j]=[x/v for x in B[j]]
        for k in range(n):
            if k!=j:
                h=B[k][j]
                if h:B[k]=[x-h*y for x,y in zip(B[k],B[j])]
    return [r[n:] for r in B]


def character(A,swap,eps):
    reps=[i for i in range(len(A)) if i<swap[i] or (i==swap[i] and eps==1)]
    C=[[A[i][j]+(eps*A[i][swap[j]] if j!=swap[j] else 0) for j in reps] for i in reps]
    return reps,C


def jacobi():
    # Four rational exterior-label fixtures; their endpoint disjointness
    # gives an actual free swap orbit on E. Not a native spectral estimate.
    labels=((0,1),(1,0),(2,3),(3,2));n=4
    S=[[F((-1)**((i&j).bit_count()),2) for j in range(n)] for i in range(n)]
    V=kron(S,S);tuples=list(product(range(n),repeat=2));idx={x:i for i,x in enumerate(tuples)}
    swap=[idx[(j,i)] for i,j in tuples];E={k for k,(i,j) in enumerate(tuples) if len(set(labels[i]+labels[j]))==4};Fset=set(range(n*n))-E
    assert mm(V,tr(V))==eye(n*n) and all(V[swap[i]][swap[j]]==V[i][j] for i,j in product(range(n*n),repeat=2))
    count=logs=0;weighted=[F(0)]*7
    for eps in (1,-1):
        reps,W=character(V,swap,eps);ee=[j for j,i in enumerate(reps) if i in E];ff=[j for j,i in enumerate(reps) if i in Fset]
        A=minor(W,ee);q=len(ff);I=eye(len(W))
        WE=eye(len(W));H=[eye(q)]
        for k in range(1,7):WE=mm(WE,W);H.append(minor(WE,ff))
        for z in (F(1,5),F(-1,4),F(2,7)):
            G=sub(I,sm(z,W));Hval=minor(inv(G),ff)
            assert det(sub(eye(len(A)),sm(z,A)))==det(G)*det(Hval);count+=1
        # Formal inverse coefficient recurrence K(z) H(z)=I.
        K=[eye(q)]
        for d in range(1,7):
            Z=zero(q)
            for i in range(1,d+1):Z=add(Z,mm(K[d-i],H[i]))
            K.append(sm(-1,Z))
            mlog=sum(i*trace(mm(K[d-i],H[i])) for i in range(1,d+1))
            assert trace(powmat(A,d))==trace(powmat(W,d))-mlog
            weighted[d]+=eps*trace(powmat(A,d));logs+=1
    for d in range(1,7):
        A=minor(V,sorted(E));coords=sorted(E);B=powmat(A,d);lookup={x:j for j,x in enumerate(coords)}
        folded=sum(B[lookup[swap[x]]][j] for j,x in enumerate(coords))
        assert folded==weighted[d]
    # Exact accretivity identity for rational real z and unitary V.
    z=F(1,3);G=inv(sub(eye(n*n),sm(z,V)))
    assert add(G,tr(G))==add(eye(n*n),sm(1-z*z,mm(tr(G),G)))
    print(f"Character Jacobi: {count} exact rational determinants, {logs} signed log-coefficient identities, 6 cyclic trace checks, exact resolvent real-part identity.")


def orbit_counts():
    c=0
    for N,r in ((4,2),(5,2),(6,2),(6,3),(7,3)):
        R=list((i,j) for i in range(N) for j in range(N) if i!=j);D=len(R);tuples=tuple(product(R,repeat=r));E=[];Fset=[]
        for x in tuples:
            (E if len({v for p in x for v in p})==2*r else Fset).append(x)
        assert len(E)==prod(range(N-2*r+1,N+1))
        f=len(Fset)
        for k in range(1,r):
            assert sum(x[k:]+x[:k]==x for x in Fset)==D**gcd(r,k);c+=1
            assert all(x[k:]+x[:k]!=x for x in E)
        seen=set();ranks=[0]*r
        for x in Fset:
            if x in seen:continue
            orb={x[k:]+x[:k] for k in range(r)};seen.update(orb);l=len(orb)
            for j in range(r):
                if j*l%r==0:ranks[j]+=1
        assert sum(ranks)==f
        assert all(ranks[j]==ranks[-j%r] for j in range(r))
        if r==2:assert ranks[0]-ranks[1]==D
        if r==3:assert ranks[0]-ranks[1]==D
    print(f"Replica cyclic rank: {c} exact fixed-tuple counts, regular/short orbit character ranks across 5 physical-coordinate fixtures.")


def partition(x):
    d={}
    for i,a in enumerate(x):d.setdefault(a,[]).append(i)
    return tuple(tuple(v) for v in d.values())
def bad_edge(x,y):
    a,b=partition(x),partition(y)
    return any(len(C)>1 and len(D)>1 and C!=D and set(C)&set(D) for C in a for D in b) or any(len(C)>=3 and C in b for C in a)
def poly_add(A,B):
    n=len((A or B)[0]);out=[]
    for i in range(max(len(A),len(B))):out.append(add(A[i] if i<len(A) else zero(n),B[i] if i<len(B) else zero(n)))
    return out

def poly_sm(c,A):return [sm(c,X) for X in A]
def poly_mul(A,B):
    n=len(A[0]);out=[zero(n) for _ in range(len(A)+len(B)-1)]
    for i,X in enumerate(A):
        for j,Y in enumerate(B):out[i+j]=add(out[i+j],mm(X,Y))
    return out

def poly_pow(A,n):
    X=[eye(len(A[0]))]
    for _ in range(n):X=poly_mul(A,X)
    return X


def grid():
    # Distinct plus/minus endpoint ties exist; V finite rational tensor of S.
    S=[[F(3,5),F(-4,5),F(0)],[F(12,25),F(9,25),F(-4,5)],[F(16,25),F(12,25),F(3,5)]]
    assert mm(S,tr(S))==eye(3)
    lab=((0,1),(0,2),(2,1));coords=[a+b for a,b in product(lab,repeat=2)];N=len(coords);V=kron(S,S)
    B=[[V[i][j] if bad_edge(coords[j],coords[i]) else 0 for j in range(N)] for i in range(N)];C=sub(V,B);T=[C,B]
    c=0
    for L,n in ((2,2),(2,3),(2,4),(3,3),(3,4)):
        # two possible same-sign pairs across two replicas
        ps=((0,2),(1,3));Y=[zero(N)]
        for bits in (1,2,3):
            use=[ps[j] for j in range(2) if bits>>j&1]
            Q=[[F(int(i==j and all(coords[i][a]==coords[i][b] for a,b in use))) for j in range(N)] for i in range(N)]
            term=poly_pow([mm(Q,X) for X in T],L)
            Y=poly_add(Y,poly_sm(1 if bits in (1,2) else -1,term))
        Z=poly_add(poly_pow(T,L),poly_sm(-1,Y));d,h=divmod(n,L)
        Z_n=poly_mul(poly_pow(T,h),poly_pow(Z,d)) # h=tail, d=full windows
        direct=[zero(N) for _ in range(n+1)]
        for path in product(range(N),repeat=n+1):
            bad=False
            for start in range(0,d*L,L):
                if any(all(coords[path[t]][a]==coords[path[t]][b] for t in range(start+1,start+L+1)) for a,b in ps):bad=True;break
            if bad:continue
            k=sum(bad_edge(coords[path[j-1]],coords[path[j]]) for j in range(1,n+1))
            z=prod(V[path[j]][path[j-1]] for j in range(1,n+1));direct[k][path[-1]][path[0]]+=z
        assert Z_n==direct;c+=n+1
    print(f"Simultaneous grid/bit localization: {c} exact rational coefficient matrix comparisons; incoming window edges and hidden relink counts included.")

if __name__=='__main__':jacobi();orbit_counts();grid()
