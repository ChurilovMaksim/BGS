"""Finite guards for the uncut triple crossover.

Exact integer and Fraction arithmetic only. No spectral or dynamical
asymptotic is inferred from the finite checks.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial


def partition(k, edges):
    parent = list(range(k))
    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i
    for i,j in edges:
        a,b = root(i), root(j)
        parent[max(a,b)] = min(a,b)
    return tuple(root(i) for i in range(k))


def verify_bridges():
    count = Counter()
    for k in range(3,8):
        N = range(k)
        c = tuple((i+1)%k for i in N)
        for pi in permutations(N):
            if any(pi[i] == i for i in N):
                continue
            if any(partition(k, ((i, pi[c[i]]) for i in N))):
                continue
            count["connected"] += 1
            base = tuple(enumerate(pi))
            cy = partition(k, base)
            # 0: time-long; 1: additionally retained; 2: omitted.
            for mode in product(range(3), repeat=k):
                if 0 not in mode:
                    continue
                count["splittings"] += 1
                E = tuple((i,c[i]) for i in N if mode[i] != 0)
                A = tuple((i,c[i]) for i in N if mode[i] == 2)
                old = partition(k, base+E)
                new = partition(k, base+A)
                ref = partition(k, A)
                # Follow each bridge to the first retained outgoing string.
                order = {}
                for i in N:
                    if mode[i] != 2:
                        j = pi[c[i]]
                        for step in range(k):
                            if mode[j] != 2:
                                break
                            j = pi[c[j]]
                        else:
                            raise AssertionError("closed omitted circuit")
                        assert ref[c[i]] not in order
                        order[ref[c[i]]] = ref[j]
                assert sorted(order) == sorted(set(ref)) == sorted(order.values())
                bridge_cycles = partition(k, A+tuple(order.items()))
                # The minimum number of crosslinks equals sum_i(r_i-1).
                roots = set(bridge_cycles)
                forest = list(A)+list(order.items())
                now = bridge_cycles
                for i,j in base:
                    if now[i] != now[j]:
                        forest.append((i,j))
                        now = partition(k, forest)
                assert now == new
                assert len(forest)-len(A)-len(order) == len(roots)-len(set(new))
                count["crosslinks"] += len(roots)-len(set(new))
                for component in set(old):
                    S = [i for i in N if old[i] == component]
                    B = len(S)
                    t = sum(mode[i] != 0 for i in S)
                    n = B-t
                    p = len({cy[i] for i in S})
                    w = sum(mode[i] == 1 for i in S)
                    a = len({new[i] for i in S})
                    assert 1 <= a <= w+1
                    assert n+w == len({ref[i] for i in S})
                    if t > p:
                        exponent = B-n+w-a-p
                        assert exponent >= 0
                        assert exponent + n+p-2*w+2*a == B-w+a <= B+1
                        count["D8"] += 1
    return dict(count)


def verify_cyclic():
    # Exact G6, equality set, and optimal savings on all grid cycles.
    D = 12
    V = range(0, 2*D//3+1)
    for x,y in product(V, repeat=2):
        f3 = 2*D-2*x-y-3*min(y,max(0,D-x-y))
        assert f3 >= 0
        assert (f3 == 0) == (x+2*y == D or x == y == 2*D//3)
    counts = Counter()
    for k in range(2,8):
        for c in product(range(0,9,2), repeat=k):
            # DP on an open path; either skip or take the cyclic seam.
            gains = [max(0, c[i]-max(0,D-c[i-1]-c[i])) for i in range(k)]
            def solve(left,right):
                u = v = 0
                for j in range(left,right):
                    u, v = v, max(v, u+gains[j])
                return v
            best = max(solve(1,k), gains[0]+solve(2,k-1))
            assert 2*best >= sum(gains)-max(gains)
            assert 2*sum(c)-sum(gains) <= 2*k*D//3
            counts["grid_cycles"] += 1
            if 2*sum(c)-sum(gains) == 2*k*D//3:
                assert len(set(c)) == 1 and c[0] in (D//3, 2*D//3)
                counts["equality_cycles"] += 1
    return dict(counts)


def verify_integrals():
    tests = 0
    for p in range(0,101,2):
        for q in range(41):
            k = 2*p+3*q
            assert q%4 == (-k)%4
            I = sum(Q(comb(q,j)*3**j, 4**q*(p+2*j+1)) for j in range(q+1))
            assert 0 <= 1-(p+1)*I <= Q(3*q,2*(p+3))
            # Odd-shifted Poisson weights, before normalizing.
            for w in [Q(3,7), Q(19,3)]:
                assert w**p / (factorial(p)*(p+1)) == w**(p+1)/factorial(p+1)/w
            tests += 1
    return tests


if __name__ == '__main__':
    print("D3-D8", verify_bridges())
    print("G6", verify_cyclic())
    print("P2", verify_integrals())
