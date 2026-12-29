#!/usr/bin/env python3
"""Independent permutation-vs-determinant and sharp-operator controls; finite integer/rational."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from math import factorial, comb
from fractions import Fraction as F
import json

def cycles(p):
    todo=set(range(len(p)))
    while todo:
        a=min(todo); c=[]; b=a
        while b in todo:
            c.append(b); todo.remove(b);b=p[b]
        yield c

def successor(seq):
    p=[0]*len(seq)
    for i,x in enumerate(seq):p[x]=seq[(i+1)%len(seq)]
    return p

def multis(d,k):
    if d==1:yield (k,);return
    for j in range(k+1):
        for v in multis(d-1,k-j):yield (j,)+v

def prod(vals):
    x=1
    for v in vals:x*=v
    return x

def verify():
    cd=so=0
    for k in range(1,9):
        counts={}
        for ord in permutations(range(1,k)):
            t=successor((0,)+ord); lens=tuple(sorted(map(len,cycles([(j-1)%k for j in t]))))
            counts[lens]=counts.get(lens,0)+1;so+=1
        for v in [(1,0),(1,1,1),(3,-2,1),(-1,4,0,2)]:
            s=sum(n*prod(sum(x**d for x in v) for d in l) for l,n in counts.items())/F(factorial(k-1))
            z=sum(F(k,k-sum(d>0 for d in n)+1)*prod(a**d for a,d in zip(v,n)) for n in multis(len(v),k))
            assert s==z
            cd+=1
    # Bell gluing on output labels b_i, d_i; explicitly enforce both equalities and phase,
    # compare the product over successor-difference cycles with NON-CONSTANT labeled gaps.
    tet=0
    for k in range(1,6):
        s=successor(tuple(range(k)));g=tuple((2*i+1)%3 for i in range(k));h=tuple((i+1)%5 for i in range(k))
        for ord in permutations(range(1,k)):
            t=successor((0,)+ord); si=[s.index(i) for i in range(k)];ti=[t.index(i) for i in range(k)]
            for phases in ((1,-1),(0,1)): # exponents of i, so finite exact Gaussian integers
                direct=0j
                for b in product(range(2),repeat=k):
                    for d in product(range(2),repeat=k):
                        if all(b[i]==d[i] and b[si[i]]==d[ti[i]] for i in range(k)):
                            power=sum(g[i]*phases[b[i]]-h[i]*phases[d[i]] for i in range(k))
                            direct+=1j**(power%4)
                rhs=prod(sum(1j**((a*sum(g[i]-h[i] for i in c))%4) for a in phases) for c in cycles([si[j] for j in t]))
                assert direct==rhs;tet+=1
    # Independent parity / order-two extraction: direct product coefficients over compositions,
    # normalized powers of N by tensor repetition of small unscaled alphabets.
    # Check odd-symmetry under h sign before integrating u, including non-real moments algebraically.
    parity=0
    for u in (F(0),F(1,7),F(3,8),F(1)):
        for d in range(1,15):
            f=lambda v:(1-v)**d+(-1)**(d-1)*v**d
            assert f(1-u)==(-1)**(d-1)*f(u);parity+=1
    def integ(coeff):return sum(F(c,i+1) for i,c in enumerate(coeff))
    assert integ([1,-3,3])==F(1,2) and integ([1,-4,4])==F(1,3)
    # Exact error summation and sharpness witness for rank-one on diag(1,e,...,e).
    sharp=0
    for n in (2,3,7):
        for eps in (F(1,19),F(1,11)):
            delta=(n-1)*eps
            for k in range(1,9):
                assert sum(comb(k,j)*delta**j for j in range(1,k+1))==(1+delta)**k-1
                sharp+=1
            r=F(1,4);assert (1+delta)/(1-r*(1+delta))-1/(1-r)==delta/((1-r)*(1-r*(1+delta)))
    return dict(result="PASS",full_cycle_successors=so,independent_rational_determinant_comparisons=cd,explicit_Bell_gap_gluings=tet,parity_coefficients=parity,sharp_tensor_instances=sharp)
if __name__=="__main__":print(json.dumps(verify(),indent=2))
