if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools, json, math, random

# Exact variable-word crossing identity with noncommuting two-sector matrices.
def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))

def add(A,B): return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
I=((1,0),(0,1)); Z=((0,0),(0,0))
P=((1,0),(0,0)); Q=((0,0),(0,1))

def prod(xs):
    ans=I
    for x in xs: ans=mul(ans,x)
    return ans

def sand(L,X,R): return mul(mul(L,X),R)

def crossing(T):
    # T[0],...,T[s-1] in left-to-right product order (rightmost chronological first).
    s=len(T); W=prod(T)
    inner=lambda a,b:prod([sand(Q,T[i],Q) for i in range(a,b)])
    outer=lambda a,b:sand(P,prod(T[a:b]),P)
    def iq(a,b):
        return sand(Q,inner(a,b),Q)
    qp=Z; pq=Z; qq=iq(0,s)
    for i in range(s):
        qp=add(qp,prod([iq(0,i),sand(Q,T[i],P),outer(i+1,s)]))
        pq=add(pq,prod([outer(0,i),sand(P,T[i],Q),iq(i+1,s)]))
        for j in range(i+1,s):
            qq=add(qq,prod([iq(0,i),sand(Q,T[i],P),outer(i+1,j),sand(P,T[j],Q),iq(j+1,s)]))
    assert qp==sand(Q,W,P) and pq==sand(P,W,Q) and qq==sand(Q,W,Q)

rng=random.Random(20261229); count=0
for s in range(1,13):
    for _ in range(50):
        T=[tuple(tuple(rng.randint(-3,3) for _ in range(2)) for _ in range(2)) for _ in range(s)]
        crossing(T); count+=1

# Strict rational inequalities for graph slopes and geometric convolution.
assert F(299,100)+F(399,100)*F(65,100)>F(11,2)
assert F(2,5)**2*F(11,2)<1
for d in range(1,100):
    for j in range(d):
        assert (F(2,5)**(2*j))*(F(11,2)**j) <= 1

# Exact floor/ceil algebra sufficient for block exponent: for integer r and s>0,
# r-s < s floor(r/s) <= r, including exact divisibility.
floor_count=0
for s in range(1,101):
    for r in range(0,2001):
        assert r-s<s*(r//s)<=r
        floor_count+=1
gamma=.001; c=math.log(5.5)/3-math.log1p(gamma)
assert 0.56<c<0.57 and c<-math.log(.54)
print(json.dumps({'status':'PASS','variable_noncommuting_crossings':count,'block_floor_cases':floor_count,'threshold':c},sort_keys=True))
