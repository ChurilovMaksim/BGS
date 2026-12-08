#!/usr/bin/env python3
"""Exact arithmetic checks of a phase-blind finite Weyl-fibre thinning."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from random import Random


def vadd(v,w,n):
    return ((v[0]+w[0])%n,(v[1]+w[1])%n)


def cat(v,n):
    a,b=v
    return ((3*a+4*b)%n,(2*a+3*b)%n)


def sigma(v,w,n):
    return (v[1]*w[0]-v[0]*w[1])%n


def net_brute(words,n):
    """Expand left-to-right chronological factors W_w M."""
    v=(0,0)
    phase=0
    for j,w in enumerate(words):
        for _ in range(j):
            w=cat(w,n)
        phase=(phase+pow(2,-1,n)*sigma(v,w,n))%n
        v=vadd(v,w,n)
    return phase,v


def conjugation_replay():
    rng=Random(62026)
    count=phase_sensitive_before=0
    for n in (3,5,7,9,15):
        labels=tuple(product(range(n),repeat=2))
        for _ in range(400):
            H=rng.randrange(2,7)
            word=tuple(rng.choice(labels) for _ in range(H))
            xi=rng.choice(labels)
            phase,v=net_brute(word,n)
            transformed=xi
            for _ in range(H):
                transformed=cat(transformed,n)
            # Directly apply each W M conjugation from right to left.
            direct=xi
            total=0
            for w in reversed(word):
                direct=cat(direct,n)
                total=(total+sigma(w,direct,n))%n
            assert direct==transformed and total==sigma(v,transformed,n)
            # Nontrivial central word phases were encountered, but vanish in Ad.
            phase_sensitive_before+=bool(phase)
            count+=1
    assert phase_sensitive_before
    return count,phase_sensitive_before


def thinning_replay(n,H,seed):
    labels=tuple(product(range(n),repeat=2))
    weights={v:9+((j*7+seed*3)%5) for j,v in enumerate(labels)}
    Z=sum(weights.values())
    denom=Z**H
    maxword=max(weights.values())**H
    fibre={v:0 for v in labels}
    kept={v:0 for v in labels}
    stopped=set()
    overshoots=0
    wordcount=0
    # Compare exact floor-free prefixes; the target mass is 9/(10 n^2).
    # All word weights below are integers over common denominator denom.
    rhs=9*denom
    cutoff=10*n*n
    for word in product(labels,repeat=H):
        _,v=net_brute(word,n)
        mass=1
        for w in word:
            mass*=weights[w]
        fibre[v]+=mass
        wordcount+=1
        if v not in stopped:
            if cutoff*(kept[v]+mass)<=rhs:
                kept[v]+=mass
            else:
                stopped.add(v)
                assert 0<=rhs-cutoff*kept[v]<cutoff*mass<=cutoff*maxword
                overshoots+=1
    assert len(stopped)==n*n and overshoots==n*n
    assert sum(fibre.values())==denom
    # Independent convolution with permuted factors: no word enumeration.
    prev={(0,0):1}
    weighted=weights
    for _ in range(H):
        cur={v:0 for v in labels}
        for v,a in prev.items():
            for w,b in weighted.items():
                cur[vadd(v,w,n)]+=a*b
        prev=cur
        weighted={cat(v,n):a for v,a in weighted.items()}
    assert fibre==prev
    assert all(100*n*n*m>=99*denom for m in fibre.values())
    kept_total=sum(kept.values())
    deficit=9*denom-10*kept_total
    assert 0<=deficit<10*n*n*maxword
    # Exact numerator comparison for ||kept-normalized - unary uniform||_1.
    l1=sum(abs(n*n*m-kept_total) for m in kept.values())
    assert 10*l1<=2*n*n*deficit
    assert kept_total and deficit
    return wordcount,overshoots


def cyclotomic_norm2(poly):
    a,b,c=poly
    return a*a+b*b+c*c-a*b-b*c-c*a


def holder_replay():
    """Exact squared-modulus Hölder envelope on the qutrit Weyl alphabet."""
    checks=0
    n=3
    labels=tuple(product(range(n),repeat=2))
    for seed in range(1,35):
        p={v:1+((v[0]+4*v[1]+seed*3)**2+5*seed*v[0])%11 for v in labels}
        Z=sum(p.values())
        xi=labels[1:]
        norm={}
        for u in xi:
            entries=[0,0,0]
            for w,weight in p.items():
                entries[sigma(w,u,n)]+=weight
            norm[u]=cyclotomic_norm2(entries)
        q=max(norm.values())
        assert 0<q<Z*Z
        for H in range(2,15):
            for H0 in range(1,H+1):
                lhs=0
                for u in xi:
                    a=1
                    for _ in range(H):
                        a*=norm[u]
                        u=cat(u,n)
                    lhs+=a
                rhs=q**(H-H0)*sum(a**H0 for a in norm.values())
                assert lhs<=rhs
                checks+=1
    return checks


if __name__=="__main__":
    cases=[thinning_replay(n,H,seed)
           for n,H in ((3,3),(3,4),(5,3),(7,3))
           for seed in (1,2,4)]
    words,overshoots=map(sum,zip(*cases))
    conjugations,sensitive=conjugation_replay()
    holder=holder_replay()
    print(f"PASS: {words} weighted block words, {overshoots} exact "
          f"prefix overshoots, {conjugations} Weyl conjugations "
          f"({sensitive} nontrivial word phases), {holder} cyclotomic Hölder bounds.")
