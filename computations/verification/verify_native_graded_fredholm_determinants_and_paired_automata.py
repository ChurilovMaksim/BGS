if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json,random

def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def prod(A):
    out=eye(len(A[0]))
    for X in A:out=mm(X,out)
    return out
def kron(A,B):
    return tuple(tuple(A[i][j]*B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))) for i in range(len(A)) for k in range(len(B)))
def add(A,B):return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def scale(c,A):return tuple(tuple(c*x for x in row) for row in A)
def det(A):
    if not A:return F(1)
    return sum((-1)**j*A[0][j]*det(tuple(tuple(row[k] for k in range(len(A)) if k!=j) for row in A[1:])) for j in range(len(A)))

rng=random.Random(2315); checked=0; detcases=0
for _ in range(20):
    n=2; S=2; L=2
    X=[tuple(tuple(F(rng.randint(-2,2),7) for _ in range(n)) for _ in range(n)) for _ in range(L)]
    Y=[tuple(tuple(F(rng.randint(-2,2),7) for _ in range(n)) for _ in range(n)) for _ in range(L)]
    c={(i,j,a,b):F(rng.randint(-2,2),3) for i in range(S) for j in range(S) for a in range(L) for b in range(L)}
    Z=scale(0,eye(n*n))
    blocks={}
    for i in range(S):
        for j in range(S):
            W=Z
            for a in range(L):
                for b in range(L):W=add(W,scale(c[i,j,a,b],kron(X[a],Y[b])))
            blocks[i,j]=W
    big=tuple(tuple(blocks[i,j][u][v] for j in range(S) for v in range(n*n)) for i in range(S) for u in range(n*n))
    M=eye(S*n*n)
    for m in range(1,4):
        M=mm(big,M); expected=F(0)
        for states in itertools.product(range(S),repeat=m):
            for labels in itertools.product(tuple(itertools.product(range(L),repeat=2)),repeat=m):
                weight=F(1)
                for t,(a,b) in enumerate(labels):
                    weight*=c[states[(t+1)%m],states[t],a,b]
                expected+=weight*tr(prod([X[a] for a,b in labels]))*tr(prod([Y[b] for a,b in labels]))
        assert tr(M)==expected
        checked+=1

# Finite determinant coefficients via exact principal minors and Newton expansion.
for n in range(1,6):
    for _ in range(20):
        A=tuple(tuple(F(rng.randint(-3,3),11) for _ in range(n)) for _ in range(n))
        coeff=[F(1)]
        for k in range(1,n+1):
            coeff.append((-1)**k*sum(det(tuple(tuple(A[i][j] for j in J) for i in J)) for J in itertools.combinations(range(n),k)))
        tracepowers=[];P=eye(n)
        for m in range(1,n+1):P=mm(A,P);tracepowers.append(tr(P))
        rec=[F(1)]
        for m in range(1,n+1):rec.append(-sum(tracepowers[k-1]*rec[m-k] for k in range(1,m+1))/m)
        assert coeff==rec
        detcases+=1
print(json.dumps({'status':'PASS','paired_closed_state_path_expansions':checked,'finite_fredholm_newton_cases':detcases},sort_keys=True))
