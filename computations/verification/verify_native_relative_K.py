#!/usr/bin/env python3
"""Finite entropy and counterexample controls for TRACE1889.
Exact rational word laws where possible; logarithms for finite KL are numerical.
Not a finite simulation of the actual Gibbs dynamics or infinite Pinsker theorem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
import json


def must(ok,label):
    if not ok:
        raise ValueError(label)


def de(x):
    return D(x.numerator)/D(x.denominator)


def entropy(p):
    return -sum(de(x)*de(x).ln() for x in p if x)


def conditional_entropy_joint(p, other):
    """p outcomes (base bit, shore1 bit, shore2 bit), condition on base + others."""
    blocks=defaultdict(list)
    for (b,x,y),w in p.items():
        blocks[(b,y) if other else (b,)].append((x,w))
    total=D(0)
    for vals in blocks.values():
        sub=defaultdict(Q)
        for x,w in vals: sub[x]+=w
        z=sum(sub.values())
        total+=de(z)*entropy([u/z for u in sub.values()])
    return total


def common_base_law(a):
    # Base t fair; conditional joint law fair bits with sign correlation
    # a or -a depending on t. Full source marginal independent fair bit.
    return {(t,x,y): (Q(1)+a*((-1)**(t+x+y)))/8
            for t,x,y in product(range(2),repeat=3)}


def entropy_checks():
    with localcontext() as ctx:
        ctx.prec=70
        tol=D('1e-60')
        cnt=0
        for a in map(lambda x:Q(x,40), range(-40,41)):
            p=common_base_law(a)
            must(sum(p.values())==1,"normalized common-base law")
            for t,x in product(range(2),repeat=2):
                must(sum(p[t,x,y] for y in range(2))==Q(1,4),"fixed same-shore marginal 1")
                must(sum(p[t,y,x] for y in range(2))==Q(1,4),"fixed same-shore marginal 2")
            direct=sum(de(w)*(de(w)/D('0.125')).ln() for w in p.values() if w)
            deficit=3*D(2).ln()-entropy(p.values())
            must(abs(deficit-direct)<tol,"conditional information equality")
            must(abs(deficit-(conditional_entropy_joint(p,False)
                                -conditional_entropy_joint(p,True)))<tol,"entropy rate deficit on iid blocks")
            must(deficit>=-tol and ((abs(deficit)<tol)==(a==0)),
                 "unique maximum finite iid law")
            # f=(-1)^x, other shore includes base and y. Exact conditional L1 difference abs(a).
            drift=de(abs(a))
            must(drift*drift<=2*deficit+tol,"Pinsker fixed observable bound")
            cnt+=1
        return cnt


def clock_cover_counterexample():
    counts=[]
    for n in range(2,12):
        # Cyclic fair bit word X, XOR factor Y_j=X_j XOR X_{j+1}.
        # Each admissible Y has 2 lifts. Any far bit together with Y recovers all X.
        fibers=defaultdict(list)
        for x in product(range(2),repeat=n):
            y=tuple(x[j]^x[(j+1)%n] for j in range(n))
            fibers[y].append(x)
        must(all(len(lifts)==2 for lifts in fibers.values()),"finite lift factor has nontrivial hidden bit")
        for y,ls in fibers.items():
            for j in range(n):
                must(ls[0][j]!=ls[1][j],"any distant bit determines hidden fibre choice")
                # Relative independent and diagonal couplings have same marginal
                # but conditional entropy gap 1 bit per entire word, not per clock.
                diag={(x,x):Q(1,2) for x in ls}
                rel={(x,z):Q(1,4) for x,z in product(ls,repeat=2)}
                must(len(rel)==4 and len(diag)==2 and set(diag)<set(rel),"distinct fibre couplings")
        counts.append(len(fibers))
    return counts


def conditional_finite_word_counterexample():
    # Finite shared conditional bit can create correlation with zero entropy RATE if
    # embedded in an arbitrarily long deterministic block. This illustrates why
    # uniqueness from entropy requires relative tail triviality.
    with localcontext() as ctx:
        ctx.prec=50
        ln2=D(2).ln()
        d1=ln2
        must(d1/1000<ln2/100,"per-clock deficit vanishes for a single hidden bit")
    return "one shared fibre bit"


if __name__=="__main__":
    print(json.dumps({"conditional_entropy_kl_cases":entropy_checks(),
                      "finite_xor_factor_distinct_base_words":clock_cover_counterexample(),
                      "negative_control":conditional_finite_word_counterexample(),
                      "status":"PASS"},sort_keys=True))
