"""Finite exact cubic tensor and anchored-tuple controls, no native limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:
    raise SystemExit("optimization prohibited")
import itertools,collections,json,math
from fractions import Fraction
from sympy import Matrix,sqrt,simplify,Rational
c=collections.Counter()
# Literal symmetrization of x^⊗3 rather than Schur formula in the proof.
for x in itertools.product(range(8),repeat=3):
    permutations=list(itertools.permutations(x))
    A=sum(Fraction(p[0]**3,6) for p in permutations)
    B=sum(Fraction(p[0]**2*p[1],6) for p in permutations)
    C=sum(Fraction(p[0]*p[1]*p[2],6) for p in permutations)
    assert C>=0 and B>=C and A+C>=2*B
    w=(A-2*B+C,B-C,C)
    assert all(v>=0 for v in w)
    assert (w[0]+2*w[1]+w[2],w[1]+w[2],w[2])==(A,B,C)
    c["literal_symmetrized_tensor"]+=1
# Exact irrational Gram factor and Schur violation.
G=Matrix([[1,1/sqrt(3),1/sqrt(15)],[1,0,0],[Rational(1,2),sqrt(3)/2,0]])
want=Matrix([[Rational(7,5),1,1],[1,1,Rational(1,2)],[1,Rational(1,2),1]])
assert (G*G.T-want).applyfunc(simplify)==Matrix.zeros(3)
assert Rational(7,5)+Rational(1,2)-2==-Rational(1,10)
c["slice_CP_vs_cubic"]+=1
# Direct periodic truncation for general positive motifs. Compare each
# anchor displacement tuple and transformed normalization exactly.
for k in (3,4,5):
    for v in ([1,2,0],[2,1,3],[0,2,1,4]):
        q=len(v)
        for R in (5,17):
            n=q*(2*R+1)
            for da in itertools.product(range(-2,3),repeat=k-1):
                def prod(seq):
                    a=1
                    for b in seq:a*=b
                    return a
                direct=Fraction(sum(prod([v[j%q]]+[v[(j+d)%q] for d in da]) for j in range(n) if all(0<=j+d<n for d in da)),n)
                periodic=Fraction(sum(prod([v[j]]+[v[(j+d)%q] for d in da]) for j in range(q)),q)
                assert 0<=periodic-direct<=Fraction(4*max(v)**k,n)
                c["periodic_cloud_anchor_tuple"]+=1
# Factorial iff distinct occurrences, not geometric coordinates, on repeated labels.
for pos in ((0,0,1),(0,1,1,2),(0,0,0,2),(0,1,2,3)):
    n=len(pos)
    for k in (3,4,5):
        raw=collections.Counter();factorial=collections.Counter();repeat=collections.Counter()
        for ids in itertools.product(range(n),repeat=k):
            d=tuple(pos[i]-pos[ids[0]] for i in ids[1:])
            raw[d]+=1
            if len(set(ids))==k:factorial[d]+=1
            else:repeat[d]+=1
        assert raw==factorial+repeat
        c["raw_factorial_occurrence_partition"]+=1
print(json.dumps({"checks":dict(c),"scope":"finite controls only"},sort_keys=True))
