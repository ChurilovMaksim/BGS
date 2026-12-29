if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product, combinations
import json
import random

def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def tr(a): return sum(a[i][i] for i in range(len(a)))
def tp(a): return tuple(zip(*a))
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def sc(k,a): return tuple(tuple(k*x for x in r) for r in a)
I=((F(1),F(0)),(F(0),F(1)))
Z=sc(0,I)
def word(M,w):
    out=I
    for i in w: out=mm(M[i],out)
    return out
def gram(M,s):
    A=I
    for _ in range(s):
        A=sum_mat(mm(tp(m),mm(A,m)) for m in M)
    return A
def sum_mat(xs):
    a=Z
    for x in xs: a=add(a,x)
    return a
def q(a,v): return sum(v[i]*a[i][j]*v[j] for i,j in product(range(2),repeat=2))
def psd(a):
    assert a==tp(a)
    return a[0][0]>=0 and a[1][1]>=0 and a[0][0]*a[1][1]>=a[0][1]**2

rng=random.Random(741230)
counts={'word_gram':0,'column_submultiplicative':0,'trace_pair':0,'omitted_date':0,'defect_calendars':0,'graph_error_l1':0}
for _ in range(12):
    # Positive diagonal partition marks and noncommuting rational unitary.
    a=F(rng.randrange(1,9),10); b=F(rng.randrange(1,9),10)
    B=[((a,0),(0,b)),((1-a,0),(0,1-b))]
    U=((F(3,5),F(-4,5)),(F(4,5),F(3,5)))
    M=[mm(v,U) for v in B]
    assert psd(add(I,sc(-1,gram(M,1))))
    for s in range(5):
        W=list(product(range(2), repeat=s))
        K=[word(M,w) for w in W]
        G=sum_mat(mm(tp(k),k) for k in K)
        assert G==gram(M,s)
        assert psd(add(I,sc(-1,G)))
        counts['word_gram']+=1
        for t in range(4):
            Gt=gram(M,t)
            # If A≤I and later family has column bound one then full family ≤ earlier.
            assert psd(add(G,sc(-1,gram(M,s+t))))
            counts['column_submultiplicative']+=1
        D=((F(2,7),F(1,7)),(F(3,7),F(4,7)))
        a_vec=[tr(mm(D,k)) for k in K]
        b_vec=[tr(mm(U,k)) for k in K]
        assert sum(x*y for x,y in zip(a_vec,b_vec))**2<=sum(x*x for x in a_vec)*sum(y*y for y in b_vec)
        counts['trace_pair']+=1
        T=[add(M[0],sc(F(1,100),I)),add(M[1],sc(F(-1,100),I))]
        for w in W:
            expansion=Z
            for mask in product((0,1),repeat=s):
                z=I
                for j,i in enumerate(w):
                    fac=add(T[i],sc(-1,M[i])) if mask[j] else M[i]
                    z=mm(fac,z)
                expansion=add(expansion,z)
            assert expansion==word(T,w)
            counts['defect_calendars']+=1
for s in range(1,9):
    probs=[tuple(F(z,10) for z in [a,10-a]) for a in range(1,s+1)]
    for k in range(min(s,3)+1):
        for omitted in combinations(range(s),k):
            lhs=sum((__import__('math').prod(probs[j][w[j]]**2 for j in range(s) if j not in omitted) for w in product(range(2),repeat=s)),F(0))
            rhs=2**k*__import__('math').prod(sum(v*v for v in probs[j]) for j in range(s) if j not in omitted)
            assert lhs==rhs
            counts['omitted_date']+=1
    errors=[F(-2,3),F(1,3)]
    def mark(w,x): return __import__('math').prod(probs[j][(w[j]+x)%2] for j in range(s))
    assert sum(abs(sum(errors[x]*mark(w,x) for x in range(2))) for w in product(range(2),repeat=s))<=sum(map(abs,errors))
    counts['graph_error_l1']+=1
print(json.dumps(counts,sort_keys=True))
