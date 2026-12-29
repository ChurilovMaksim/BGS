if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
import json
from random import Random

I = [[F(1), F(0)], [F(0), F(1)]]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def T(A): return list(map(list, zip(*A)))
def mm(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def dot(A,B): return tr(mm(A,B))
def kron(A,B): return [[x*y for x in ra for y in rb] for ra in A for rb in B]
def norm2(A): return sum(x*x for row in A for x in row)
def scale(d,A): return [[x*d for x in row] for row in A]
def plus(A,B): return [[x+y for x,y in zip(a,b)]for a,b in zip(A,B)]

def check_entropy(rho, rs, E, G, a, b):
    p=[dot(rho,e) for e in E]; q=[dot(rho,g) for g in G]
    assert sum(p)==sum(q)==sum(rs)==1 and min(p+q+rs)>=0
    C=max(a[i]*b[j]*dot(x,y) for i,x in enumerate(E) for j,y in enumerate(G))
    D=lcm(*(x.denominator for x in p+q+rs)); assert C>0
    # Exactly exponentiated entropy inequality. Zero mass contributes no factor.
    lhs=C**D*prod(x**int(x*D) for x in rs if x)
    rhs=prod((x*w)**int(x*D) for x,w in zip(p+q,a+b) if x)
    assert lhs>=rhs
    return lhs==rhs

def basis(c,s): return [[F(c),-F(s)],[F(s),F(c)]]
def state(O,r): return mm(mm(O,[[r,0],[0,1-r]]),T(O))
def effects(O,t):
    e=state(O,t); f=plus(I,scale(-1,e)); return [e,f]
def run():
    R=Random(17017); O=[basis(1,0),basis(F(3,5),F(4,5)),basis(0,1),basis(F(4,5),F(-3,5))];
    counts={'weighted_commuting':0,'weighted_noncommuting':0,'exact_equalities':0,'two_leg_entropy':0,'word_trace_and_tensor':0,'one_outcome_op_cap_counterexamples':0}
    for i,j,r,t,aidx in product(range(4),range(4),[F(0),F(1,2),F(1,3),F(1)],[F(1),F(1,2),F(1,3)],range(2)):
        Y=O[(i+j)%4]; rho=state(Y,r); E=effects(O[i],t); G=effects(O[j],1)
        wa=([F(1),F(1)] if not aidx else [F(2,3),F(3,2)]); wb=([F(1),F(1)] if not aidx else [F(5),F(2)])
        comm=mm(E[0],G[0])==mm(G[0],E[0]); counts['weighted_commuting' if comm else 'weighted_noncommuting']+=1
        counts['exact_equalities']+=check_entropy(rho,[r,1-r],E,G,wa,wb)
    for r,t in product([F(1,3),F(1,2),F(1)],repeat=2):
        rho=kron(state(O[0],r),state(O[0],t)); rs=[x*y for x in (r,1-r) for y in (t,1-t)]
        E=[kron(x,y) for x in effects(O[0],1) for y in effects(O[1],1)]; G=[kron(x,y) for x in effects(O[1],1) for y in effects(O[0],1)]
        check_entropy(rho,rs,E,G,[F(1),F(2),F(1,2),F(3)],[F(1),F(3),F(1,3),F(5)]); counts['two_leg_entropy']+=1
    for _ in range(500):
        A,B,C,D=([ [F(R.randint(-4,4),R.randint(1,3)) for _ in range(2)] for _ in range(2)] for __ in range(4));
        assert dot(mm(T(A),A),mm(T(B),B))==norm2(mm(A,T(B)))
        assert norm2(kron(A,B))==norm2(A)*norm2(B)
        assert mm(kron(A,C),kron(B,D))==kron(mm(A,B),mm(C,D))
        assert norm2(A)==sum(sum(x*x for x in col) for col in zip(*A))<=len(A)*max(sum(x*x for x in col) for col in zip(*A)); counts['word_trace_and_tensor']+=1
    for d in range(2,32):
        # E=F=I, rho=Id/d; C=d gives equality; C=1 gives false 1>=d.
        assert F(d)**d*F(1,d)**d==1 and F(1,d)**d<1; counts['one_outcome_op_cap_counterexamples']+=1
    return counts
if __name__=='__main__': print(json.dumps(run(),sort_keys=True, indent=2))
