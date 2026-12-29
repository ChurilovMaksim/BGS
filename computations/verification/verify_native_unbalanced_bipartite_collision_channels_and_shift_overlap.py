if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json,random
import numpy as np

def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def prod(xs,n=2):
    out=eye(n)
    for X in xs:out=mm(X,out)
    return out
rng=random.Random(310)

# Exact edge-label schedules for both full and partial strips, plus exact chronological matrix sewing.
def check(r,d):
    k,b=divmod(r,d);nx=k+(b>0);ny=k+1+(b>0)
    # a,b labels at each observed x date; y receives a at j and b at j+d.
    labs=[(rng.randrange(3),rng.randrange(3)) for _ in range(r)]
    # Canonical mark for an unordered incident-label multiset (product symbol).
    mats={t:tuple(tuple(F(rng.randint(-3,3),7) for _ in range(2)) for _ in range(2))
          for t in [()]+[(a,) for a in range(3)]+list(itertools.combinations_with_replacement(range(3),2))}
    xdirect=[tuple(sorted(a)) for a in labs]
    ydirect=[tuple(sorted(([labs[t][0]] if t<r else [])+([labs[t-d][1]] if d<=t<r+d else []))) for t in range(r+d)]
    xs=[[] for _ in range(nx)];ys=[[] for _ in range(ny)]
    for t in range(d):
        x_at=[[] for _ in range(nx)]; y_at=[[] for _ in range(ny)]
        active=k+(t<b)
        for i in range(active):
            j=i*d+t
            a,c=labs[j]
            x_at[i].extend((a,c));y_at[i].append(a);y_at[i+1].append(c)
        for i in range(active):xs[i].append(tuple(sorted(x_at[i])))
        for i in range(active+1):ys[i].append(tuple(sorted(y_at[i])))
    assert list(itertools.chain.from_iterable(xs))==xdirect
    assert list(itertools.chain.from_iterable(ys))==ydirect
    xwords=[prod([mats[a] for a in seq]) for seq in xs]
    ywords=[prod([mats[a] for a in seq]) for seq in ys]
    def sew(ws):
        # Trace cyclically contracts endpoint indices from strip i into i+1.
        return sum(prod_scalar(ws[i][idx[(i+1)%len(ws)]][idx[i]] for i in range(len(ws)))
                   for idx in itertools.product(range(2),repeat=len(ws)))
    assert sew(xwords)==tr(prod([mats[a] for a in xdirect]))
    assert sew(ywords)==tr(prod([mats[a] for a in ydirect]))

def prod_scalar(xs):
    ans=F(1)
    for x in xs:ans*=x
    return ans
stripcases=0
for r in range(2,18):
    for d in range(1,r+1):
        if r//d>8:continue
        check(r,d);stripcases+=1

# Cross-frame reshuffle norm and rank identity (1 vs 2 and 2 vs 3 tiny dimensions).
gen=np.random.default_rng(20261230);frames=0
for k,l in [(1,2),(2,1),(2,3),(3,2)]:
    dx=2**k;dy=2**l
    for _ in range(50):
        xs=gen.normal(size=(8,dx,dx))+1j*gen.normal(size=(8,dx,dx))
        ys=gen.normal(size=(8,dy,dy))+1j*gen.normal(size=(8,dy,dy))
        VX=xs.reshape(8,dx*dx).T;VY=ys.reshape(8,dy*dy).T
        M=VX@VY.conj().T
        T=sum(np.kron(x,y.conj()) for x,y in zip(xs,ys))
        resh=M.reshape(dx,dx,dy,dy).transpose(0,2,1,3).reshape(dx*dy,dx*dy)
        assert np.allclose(T,resh) and abs(np.linalg.norm(T)-np.linalg.norm(M))<1e-8
        rank=np.linalg.matrix_rank(M)
        assert rank<=min(dx*dx,dy*dy)
        assert np.linalg.norm(T,2)<=min(dx,dy)*np.linalg.norm(VX,2)*np.linalg.norm(VY,2)+1e-8
        frames+=1

print(json.dumps({'status':'PASS','exact_strip_calendar_sewings':stripcases,'cross_frame_reshuffles':frames},sort_keys=True))
