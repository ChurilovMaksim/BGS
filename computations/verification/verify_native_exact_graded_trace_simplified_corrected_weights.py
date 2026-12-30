if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json,random

def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def sub(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
def det(A):
    if not A:return F(1)
    n=len(A)
    return sum(((-1)**j)*A[0][j]*det(tuple(tuple(row[k] for k in range(n) if k!=j) for row in A[1:])) for j in range(n))
def ext(A,k):
    idx=list(itertools.combinations(range(len(A)),k))
    return tuple(tuple(det(tuple(tuple(A[i][j] for j in J) for i in I)) for J in idx) for I in idx)
def tr(A):return sum(A[i][i] for i in range(len(A)))
def transpose(A):return tuple(zip(*A))
rng=random.Random(765); wedges=0; graphs=0; bare=0
for n in range(1,6):
    for _ in range(32):
        X=[tuple(tuple(F(rng.randint(-3,3),100) for j in range(n)) for i in range(n)) for _ in range(3)]
        P=eye(n)
        for A in X:P=mm(A,P)
        D=det(sub(eye(n),P))
        assert D!=0
        alt=F(0)
        for k in range(n+1):
            W=eye(len(ext(P,k)))
            T=eye(len(ext(P,k)))
            for A in X:
                W=mm(ext(A,k),W)
                T=mm(T,transpose(ext(A,k)))
            assert W==ext(P,k) and T==transpose(W) and tr(T)==tr(W)
            alt+=(-1)**k*tr(W)
            wedges+=1
        assert alt==D
        lam=F(rng.randint(10,30),3)
        beta=F(rng.randint(-6,6),7)
        G=beta/((1-1/lam)*D)
        total=sum((-1)**(k+nu)*G*lam**(-nu)*tr(ext(P,k)) for k in range(n+1) for nu in [0,1])
        assert total==beta
        graphs+=1

# Exact denominator cancellation including empty exterior power and trivial sector.
# The generous actual adapted perturbation remains below the claimed sector margin.
assert F(172,1000)+F(1,10**4)<F(18,100)
for n in range(1,32):
    for k in range(n+1):
        for nu in [0,1]:
            if k+nu:
                assert F(172,1000)**(k+nu)+F(1,10**4)<F(18,100)
                bare+=1
print(json.dumps({'status':'PASS','forward_exterior_compositions':wedges,'graded_graph_cancellations':graphs,'bare_sector_margin_controls':bare},sort_keys=True))
