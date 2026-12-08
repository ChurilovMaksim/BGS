#!/usr/bin/env python3
"""Exact finite replays of the robust switched one-cycle sector (stdlib only)."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import combinations, permutations, product
from math import isqrt
from random import Random


def clock_positions(m, start, h):
    return tuple((start + j) % m for j in range(h))


def make_graph(alpha, beta, bad):
    """Delete bad-block edges; split corresponding vertices into two ports."""
    k = len(alpha)
    left = lambda i: (i, int(i in bad))
    right = lambda i: (i, -int(i in bad))
    nodes = set(map(left, range(k))) | set(map(right, range(k)))
    edges = {left(alpha[i]): (right(beta[i]), i) for i in range(k) if i not in bad}
    targets = {v for v, _ in edges.values()}
    assert len(edges) == len(targets) == k - len(bad)
    if not bad:
        u = left(0)
        seen = set()
        while u not in seen:
            seen.add(u)
            u = edges[u][0]
        assert u == left(0) and seen == nodes
        return [], left, right
    paths, seen = [], set()
    for start in sorted(nodes - targets):
        u, es = start, []
        while True:
            assert u not in seen
            seen.add(u)
            if u not in edges:
                break
            u, i = edges[u]
            es.append(i)
        paths.append((start, u, es))
    assert seen == nodes and len(paths) == 2 * len(bad)
    assert sum(map(len, (es for _, _, es in paths))) == k - len(bad)
    assert len({v for a, b, _ in paths for v in (a, b)}) <= 4 * len(bad)
    return paths, left, right


def match_topologies(k):
    alpha = tuple((i + 1) % k for i in range(k))
    for suffix in permutations(range(1, k)):
        order = (0,) + suffix
        beta = [0] * k
        for a, b in zip(order, order[1:] + order[:1]):
            beta[a] = b
        u, visited = 0, set()
        while u not in visited:
            visited.add(u)
            u = beta[(u - 1) % k]
        if len(visited) == k:
            assert all(i != j for i, j in zip(alpha, beta))
            yield alpha, tuple(beta)


def cut_graph_replay():
    rng = Random(20261208)
    count = 0
    for k in (3, 5, 7, 9):
        choices = list(match_topologies(k))
        if k == 9:
            rng.shuffle(choices)
            choices = choices[:100]
        for alpha, beta in choices:
            for mask in range(1 << k):
                bad = frozenset(i for i in range(k) if mask >> i & 1)
                make_graph(alpha, beta, bad)
                count += 1
    return count


def matching_dictionary_replay():
    """Check bound for overlapping shifted comparisons exactly (integer weights)."""
    weights = (2, 3, 5)
    total = sum(weights)
    n = 0
    for L in range(1, 10):
        for d in range(1, L + 3):
            edges = [(i, i + d) for i in range(L)]
            for mask in range(1 << L):
                parent = list(range(L + d))
                def root(i):
                    while parent[i] != i:
                        i = parent[i]
                    return i
                e = 0
                for bit, (i, j) in enumerate(edges):
                    if (mask >> bit) & 1:
                        a, b = root(i), root(j)
                        assert a != b  # A forest even when substrings overlap.
                        parent[a] = b
                        e += 1
                sizes = {}
                for i in range(L + d):
                    r = root(i)
                    sizes[r] = sizes.get(r, 0) + 1
                # Numerator of exact weighted number of matching label arrays.
                numerator = 1
                for sz in sizes.values():
                    numerator *= sum(w**sz for w in weights)
                assert numerator <= total ** (L + d - e) * max(weights) ** e
                n += 1
    return n


def disjoint_force_replay():
    """Finite circle packing, including endpoints wrapped around source clock zero."""
    rng = Random(95103)
    tests = sets = 0
    for m in range(21, 54):
        for H in range(7, (m - 1) // 3 + 1):
            L = 3 * H // 8
            if L < 3:
                continue
            D = H // 8
            # Consecutive labelled positions make a strict source dictionary.
            words = [tuple(range(j * H, (j + 1) * H)) for j in range(4)]
            dictionary = [w[s:s + L] for w in words for s in range(H - L + 1)]
            for a, b in combinations(dictionary, 2):
                assert sum(x != y for x, y in zip(a, b)) > 2 * D
            for gap in range(1, m):
                a, b = clock_positions(m, 0, H), clock_positions(m, gap, H)
                overlap = set(a) & set(b)
                for w1, w2 in product(words, repeat=2):
                    conflicts = sum(w1[a.index(q)] != w2[b.index(q)] for q in overlap)
                    if len(overlap) >= L:
                        assert conflicts > 2 * D
                    tests += 1
            for _ in range(50):
                starts = list(range(m))
                rng.shuffle(starts)
                windows = []
                for start in starts:
                    coords = set(clock_positions(m, start, H))
                    if all(len(coords & other) < L for other in windows):
                        windows.append(coords)
                    if len(windows) == 5:
                        break
                occupied = set()
                for w, coord in enumerate(windows):
                    others = set.union(set(), *[c for i, c in enumerate(windows) if i != w])
                    exclusive = coord - others
                    assert len(exclusive) >= H - 2 * L
                    # Worst choice of D omitted equalities for the bound.
                    forced = exclusive - set(sorted(exclusive)[:D])
                    assert len(forced) >= H - 2 * L - D
                    assert not occupied & forced
                    occupied |= forced
                sets += 1
    return tests, sets


def gap_density_replay():
    """Exact floor/ceiling certificate for varied clock sizes and wrapped windows."""
    rng = Random(86001)
    tests = 0
    for m in (250099, 500003, 10**6+21, 2000047, 7000021, 10**9+7, 10**12+39):
        k = isqrt(m) // 100
        if k % 2 == 0:
            k -= 1
        H = m // (4 * k)
        D = (3 * H) // 20
        g = (k - 1) // 2
        T = m - k * H
        q, r = divmod(T, g)
        gapmax = 3 * H + q + (r > 0)
        # Any window of length h >= ceil(40m/k) holds at least
        # (h - 2H)/gapmax - 1 complete designated doublets.
        # Ratio decreases at the lower end; compare to 13/1000 exactly.
        h = (40 * m + k - 1) // k
        if h <= m:
            assert 1000 * (D + 1) * (h - 2 * H - gapmax) > 13 * h * gapmax
        # The announced near-equal cyclic gap construction, sampled on the board.
        starts = [0]
        for j in range(g):
            starts.append(starts[-1] + (3 if j == 0 else 2) * H + q + (j < r))
        assert starts[-1] == m
        if g < 6000:
            for _ in range(300):
                if h > m:
                    break
                lo = rng.randrange(m)
                length = rng.randrange(h, m + 1)
                c = sum((x - lo) % m <= length - 2 * H for x in starts[:-1])
                assert 1000 * c * (D + 1) > 13 * length
                tests += 1
    return tests


def finite_field_contractions():
    """Compare two exact networks with independent endpoint elimination."""
    p = 1019
    z, o = (0, 0), (1, 0)
    add = lambda a, b: ((a[0]+b[0]) % p, (a[1]+b[1]) % p)
    mul = lambda a, b: ((a[0]*b[0]-a[1]*b[1]) % p, (a[0]*b[1]+a[1]*b[0]) % p)
    bar = lambda a: (a[0], -a[1] % p)
    I = (o, z, z, o)
    def MM(A, B):
        return tuple(add(mul(A[2*i], B[j]), mul(A[2*i+1], B[2+j]))
                     for i in range(2) for j in range(2))
    def adj(A):
        return (bar(A[0]), bar(A[2]), bar(A[1]), bar(A[3]))
    r5 = lambda a: (a * pow(5, -1, p) % p, 0)
    U = MM((o, z, z, (0, 1)), (r5(3), r5(4), r5(-4), r5(3)))
    assert MM(U, adj(U)) == I
    assert MM(U, tuple(map(bar,U))) != I
    rng = Random(122026)
    cases = nonreal = 0
    scalar = (pow(2, -1, p), 0)
    for k in (3, 5, 7):
        choices = list(match_topologies(k))
        for _ in range(26):
            alpha,beta = rng.choice(choices)
            bad = frozenset(rng.sample(range(k), rng.randrange(0, min(3,k)+1)))
            paths, left, right = make_graph(alpha,beta,bad)
            r, s = [rng.randrange(4) for _ in range(k)], [0]*k
            for _ in range(sum(r)):
                s[rng.randrange(k)] += 1
            powers = {0:I}
            for h in range(1, max(r+s)+1):
                powers[h] = MM(U,powers[h-1])
                powers[-h] = adj(powers[h])
            E = {i:tuple((rng.randrange(p),rng.randrange(p)) for _ in range(16))
                 for i in bad}
            B = [[z] * 16 for _ in range(k)]
            for i in range(k):
                R, S = powers[r[i]], powers[s[i]]
                raw = E.get(i, tuple(scalar if a == b and x == y else z
                                     for a,b,x,y in product(range(2),repeat=4)))
                for a,b,x,y in product(range(2), repeat=4):
                    v = z
                    for a0,b0 in product(range(2),repeat=2):
                        v = add(v,mul(raw[8*a0+4*b0+2*x+y],
                                      mul(R[2*a+a0],bar(S[2*b+b0]))))
                    B[i][8*a+4*b+2*x+y] = v
            # Direct 2k node assignment; no graph reduction in this route.
            naive = z
            for a in range(1 << k):
                for b in range(1 << k):
                    term = o
                    for i in range(k):
                        term = mul(term, B[i][8*(a>>alpha[i]&1)+4*(b>>beta[i]&1)
                                             +2*(a>>i&1)+(b>>i&1)])
                        if term == z:
                            break
                    naive = add(naive,term)
            factor = (pow(scalar[0],k-len(bad),p),0)
            if not bad:
                assert sum(r) == sum(s)
                cut = mul(factor,(2,0))
            else:
                endpoints = sorted({v for a,b,_ in paths for v in (a,b)})
                composed = []
                for a,b,es in paths:
                    M = I
                    for i in es:
                        M = MM(M,powers[r[i]-s[i]])
                    composed.append((a,b,M))
                cut = z
                for state in product(range(2),repeat=len(endpoints)):
                    v = dict(zip(endpoints,state))
                    term = factor
                    for a,b,Q in composed:
                        term = mul(term,Q[2*v[a]+v[b]])
                    for i in sorted(bad):
                        term = mul(term,B[i][8*v[left(alpha[i])]+4*v[right(beta[i])]
                                             +2*v[left(i)]+v[right(i)]])
                    cut = add(cut,term)
            assert cut == naive
            nonreal += cut[1] != 0
            cases += 1
    assert nonreal > 0
    return cases, nonreal


if __name__ == "__main__":
    cuts = cut_graph_replay()
    dictionary = matching_dictionary_replay()
    pairs, windows = disjoint_force_replay()
    density = gap_density_replay()
    cases, nonreal = finite_field_contractions()
    print(f"PASS: {cuts} cut graphs; {dictionary} exact shifted dictionary bounds; "
          f"{pairs} overlap comparisons; {windows} separated window packs; "
          f"{density} density-window tests; {cases} cut contractions ({nonreal} nonreal).")
