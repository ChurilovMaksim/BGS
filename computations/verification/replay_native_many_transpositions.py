"""Independent finite guards for the disjoint transposition count and entropy."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
from collections import Counter


def matchings(xs):
    if not xs:
        yield ()
    else:
        for i in range(1, len(xs)):
            for others in matchings(xs[1:i] + xs[i+1:]):
                yield ((xs[0], xs[i]),) + others


def one_cycle(p):
    n = len(p)
    order = []
    x = 0
    while not order or x != 0:
        order.append(x)
        x = p[(x+1) % n]
        assert len(order) <= n
    return tuple(order) if len(order) == n else ()


def chi_k(s,k):
    return sum((-1)**j * comb(s,j) * comb(s-1,k-j)
               for j in range(max(0,k+1-s),min(k,s)+1))


def count(s):
    return 0 if s % 2 else factorial(2*s) // (2**s * factorial(s+1))



def main():
    counts = {}
    valid = {}
    stats = Counter()
    for s in range(1, 8):
        n = 2*s
        valid[s] = []
        total = 0
        for pairs in matchings(tuple(range(n))):
            p = [-1]*n
            for i,j in pairs:
                p[i], p[j] = j, i
            o = one_cycle(p)
            if o:
                valid[s].append((tuple(p),o))
            total += 1
        assert total == factorial(n) // (2**s*factorial(s))
        assert len(valid[s]) == count(s)
        counts[s] = len(valid[s])
        stats["matchings"] += total

    for s in range(1, 65):
        beta = sum(F(chi_k(s,k), 2*s*comb(2*s-1,k)) for k in range(2*s))
        assert beta == (F(0) if s%2 else F(1,s+1))
        assert beta*factorial(2*s)/(2**s*factorial(s)) == count(s)
        stats["Beta identities"] += 1

    for s in (2,4,6):
        n = 2*s
        for m in range(n,20):
            data = Counter()
            for cuts in combinations(range(m),n):
                smallest = min((cuts[(j+1)%n]-cuts[j])%m for j in range(n))
                for L in range(1,smallest+1):
                    data[L] += 1
                stats["cyclic cutsets"] += 1
            for L in range(1,m//n+1):
                C = comb(m-n*L+n-1,n-1)
                assert m*C == n*data[L]
                lhs = F(m*m*count(s)*C,n)
                P = F(1)
                for j in range(1,n):
                    P *= F(m-n*L+j,m)
                assert lhs == m*P*F(m*m,2)**s/factorial(s+1)
                assert 0 < P <= 1 and 1-P <= F(n*n*L,m)
                # Ignoring the midpoint orientation overcounts even periodic gaps.
                assert m*m*count(s)*C == n*lhs and n*lhs != lhs
                stats["packing factors"] += 1

    # Test recovery from only the rooted target offset path: no labeled cuts retained.
    for s in (2,4,6):
        n = 2*s
        patterns = list(product((20,21),repeat=n)) if s < 6 else [
            tuple(20+(i*(i+1)*k+k)%5 for i in range(n)) for k in range(5)]
        for gaps in patterns:
            m = sum(gaps)
            a = [0]
            for gap in gaps[:-1]:
                a.append(a[-1]+gap)
            mids = [(a[i]+gaps[i]//2)%m for i in range(n)]
            assert len(set(mids+ a)) == 2*n
            for p,order in valid[s]:
                target = 0
                offsets = []
                for i in order:
                    offsets += [(a[i]-target)%m] * gaps[i]
                    target += gaps[i]
                assert target == m
                switches = [t for t in range(m) if offsets[t-1] != offsets[t]]
                assert len(switches) == n
                jumps = { (t+offsets[t-1])%m : (t+offsets[t])%m for t in switches }
                assert sorted(jumps)==a and all(jumps[a[i]]==a[p[i]] for i in range(n))
                # The root if chosen by an independent midpoint permutation
                # is uniform over the n cyclic starts. Test every possible winner.
                for j in range(n):
                    canonical = tuple((p[(j+i)%n]-j)%n for i in range(n))
                    assert one_cycle(canonical)
                    assert a[j] != a[(j+1)%n] and mids[j] != mids[(j+1)%n]
                    stats["rotated midpoint labels"] += 1
                stats["reconstructed switches"] += n
                stats["rooted schedules"] += 1

    # Non-independent toy Markov code: relative factors multiply over a growing
    # number of words, and suppressing this count would fail already here.
    stationary = (F(2,3), F(1,3))
    for s in (2,4,8,16,32,64):
        k = 4*s
        for d in (3,7,13,31):
            a = F(1,2**d)
            for word in ((1,)*k, tuple(i%2 for i in range(k)), tuple((i*i+i//7)%2 for i in range(k))):
                cyclic = F(1)
                prod = F(1)
                for i,j in zip(word,word[1:]+word[:1]):
                    cyclic *= stationary[j]+a*(int(i==j)-stationary[j])
                    prod *= stationary[j]
                ratio = cyclic/prod
                assert (1-a)**k <= ratio <= (1+2*a)**k
                if all(word):
                    assert ratio == (1+2*a)**k and ratio > 1+2*a
                    stats["missing block count rejected"] += 1
                stats["toy cyclic atom ratios"] += 1

    print("M_s =",counts)
    print(dict(stats))


if __name__ == '__main__':
    main()
