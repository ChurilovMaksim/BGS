if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product, combinations
import json
from math import prod

def mm(a,b): return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def sc(k,a): return tuple(tuple(k*x for x in r) for r in a)
def I(n): return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def Z(n): return sc(0,I(n))
def tr(a): return sum(a[i][i] for i in range(len(a)))
def tp(a): return tuple(zip(*a))
def kron(a,b): return tuple(tuple(a[i][j]*b[k][l] for j in range(len(a)) for l in range(len(b))) for i in range(len(a)) for k in range(len(b)))
def sum_mat(xs,n):
    out=Z(n)
    for x in xs: out=add(out,x)
    return out
def word(M,w):
    out=I(len(M[0]))
    for i in w: out=mm(M[i],out)
    return out
def cyclic_match(w,r):
    n=len(w)
    return any(all(w[(j+k)%n] for k in range(r)) for j in range(n))
def compatible(J,n,r):
    return all((b-a)%n>r for a,b in product(J, repeat=2) if a!=b)
counts={'tensor_word':0,'tensor_trace':0,'binary_event':0,'conditional_probability':0,'cyclic_trace_difference':0}
U=((F(3,5),F(-4,5)),(F(4,5),F(3,5)))
P=((F(1,3),0),(0,F(2,7)))
T=[mm(P,U),mm(add(I(2),sc(-1,P)),U)]
D=kron(U,U); M=sum_mat((kron(t,t) for t in T),4); X=add(D,sc(-1,M))
for s in range(1,7):
    K=[word(T,w) for w in product(range(2),repeat=s)]
    assert word([M],[0]*s)==sum_mat((kron(k,k) for k in K),4)
    counts['tensor_word']+=1
    assert tr(word([M],[0]*s))==sum(tr(k)**2 for k in K)
    counts['tensor_trace']+=1
    for r in range(1,s+1):
        for w in product((False,True),repeat=s):
            rhs=all(w)
            starts=[j for j in range(s) if (not w[(j-1)%s]) and all(w[(j+k)%s] for k in range(r))]
            for k in range(1,len(starts)+1):
                for J in combinations(starts,k):
                    assert compatible(J,s,r)
                    rhs+=(-1)**(k+1)
            assert rhs==cyclic_match(w,r)
            counts['binary_event']+=1
        # Direct trace enumeration and safe cyclic run-state history formula.
        hit=0; safe=0
        for w in product(range(2),repeat=s):
            val=tr(word([X,M],w))
            if cyclic_match(w,r): hit+=val
            else: safe+=val
        assert tr(word([D],[0]*s))==hit+safe
        counts['cyclic_trace_difference']+=1
        p=[F(j+1,s+2) for j in range(s)]
        q=[F(s-j,s+2) for j in range(s)]
        prob=lambda bits,ps:prod(ps[j] if b else 1-ps[j] for j,b in enumerate(bits))
        a=list(product((0,1),repeat=s))
        direct=sum(prob(x,p)*prob(y,q)*cyclic_match(tuple(i==j for i,j in zip(x,y)),r) for x in a for y in a)
        z=[p[j]*q[j]+(1-p[j])*(1-q[j]) for j in range(s)]
        collapsed=sum(prob(x,z)*cyclic_match(x,r) for x in a)
        assert direct==collapsed
        counts['conditional_probability']+=1
print(json.dumps(counts,sort_keys=True))
