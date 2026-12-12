"""Exact finite checks for the assignment entropy and dyadic Hall argument.
This does not test the physical asymptotic or signed cancellation.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from random import Random

def cyc(pi):
    rem = set(range(len(pi)))
    while rem:
        x = min(rem)
        C = []
        while x in rem:
            C.append(x)
            rem.remove(x)
            x = pi[x]
        assert x == C[0]
        yield C

def port(sig):
    m = len(sig)
    pi = [None] * m
    for i, a in enumerate(sig):
        pi[(a + 1) % m] = sig[(i + 1) % m]
    return tuple(pi)

def reconstruct(m, kept):
    e = dict(kept)
    starts = set(e) - set(e.values())
    pi = list(range(m))
    for x in starts:
        y = x
        while y in e:
            pi[y] = e[y]
            y = e[y]
        pi[y] = x
    return tuple(pi)

def permutations_test(M):
    stir = [[1]]
    for n in range(1, M + 2):
        stir.append([0] + [stir[-1][j-1] + (n-1)*(stir[-1][j] if j<n else 0)
                           for j in range(1, n+1)])
    total = distinct = 0
    table = []
    for m in range(1, M + 1):
        pool = Counter()
        ec = Counter()
        for sig in permutations(range(m)):
            pi = port(sig)
            pool[pi] += 1
            cycles = list(cyc(pi))
            excess = m - len(cycles)
            breaks = sum(sig[(i+1) % m] != (a+1) % m for i,a in enumerate(sig))
            assert breaks == sum(i != j for i,j in enumerate(pi))
            assert excess % 2 == 0 and excess <= breaks <= 2*excess
            ec[excess] += 1
            kept = {(x, y) for C in cycles for x,y in zip(C,C[1:])}
            assert len(kept) == excess and reconstruct(m, kept) == pi
            inv = [None] * m
            for i, x in enumerate(sig):
                inv[x] = i
            pi_inv = port(inv)
            assert all(pi[sig[pi_inv[i]]] == sig[i] for i in range(m))
        assert set(pool.values()) == {m} and len(pool) == factorial(m-1)
        for e in range(m):
            assert ec[e] * (m+1) == (0 if e%2 else 2*stir[m+1][m-e])
        total += sum(ec.values())
        distinct += len(pool)
        table.append((m, sorted(ec.items())))
    return total, distinct, table

def exact_integer_matching(p, q, allowed):
    # Residual-network integral max flow, aggregated by cell.
    s, t = 'source', 'sink'
    r = defaultdict(lambda: defaultdict(int))
    def add(u,v,c):
        r[u][v] += c
        r[v][u] += 0
    for x in p:
        add(s, (0,x), p[x])
        add((1,x), t, q[x])
    for x,y in allowed:
        add((0,x),(1,y),sum(p.values()))
    flow = 0
    while True:
        prev = {s: None}
        todo = deque([s])
        while todo and t not in prev:
            u = todo.popleft()
            for v, c in r[u].items():
                if c > 0 and v not in prev:
                    prev[v] = u
                    todo.append(v)
        if t not in prev:
            break
        v, amt = t, sum(p.values())
        while v != s:
            u = prev[v]
            amt = min(amt, r[u][v])
            v = u
        v = t
        while v != s:
            u = prev[v]
            r[u][v] -= amt
            r[v][u] += amt
            v = u
        flow += amt
    assert flow == sum(p.values()) == sum(q.values())
    return flow

def dyadic_hall(m, rng):
    # m is the edge size of the finest m-by-m grid, not the physical clock.
    assert m>1 and m & (m-1) == 0
    cells = [(x,y) for x in range(m) for y in range(m)]
    p0 = {x:rng.randrange(7) for x in cells}
    vals = list(p0.values())
    rng.shuffle(vals)
    q0 = dict(zip(cells, vals))
    d = {x:p0[x]-q0[x] for x in cells}
    assert sum(d.values()) == 0
    # Compute M in (21) as the exact maximum over all dyadic squares.
    sums = {}
    M = F(0)
    b = 1
    while b <= m:
        for i in range(0,m,b):
            for j in range(0,m,b):
                a = sum(d[x,y] for x in range(i,i+b) for y in range(j,j+b))
                sums[i,j,b] = a
                M = max(M,F(abs(a)*m,2*b))
        b *= 2
    edges = defaultdict(F)
    levels = 0
    b = 2
    while b <= m:
        levels += 1
        h = b//2
        for i in range(0,m,b):
            for j in range(0,m,b):
                def field(x,y):
                    return F(sums[(x//h)*h, (y//h)*h,h],h*h) - F(sums[i,j,b], b*b)
                rows = {y:sum(field(x,y) for x in range(i,i+b))/b for y in range(j,j+b)}
                assert sum(rows.values())==0
                for y in range(j,j+b):
                    z = F(0)
                    for x in range(i,i+b):
                        z += field(x,y)-rows[y]
                        assert abs(z) <= 12*M/m
                        if x+1 == i+b:
                            assert not z
                        else:
                            edges[(x,y),(x+1,y)] += z
                for x in range(i,i+b):
                    z = F(0)
                    for y in range(j,j+b):
                        z += rows[y]
                        assert abs(z) <= 12*M/m
                        if y+1 == j+b:
                            assert not z
                        else:
                            edges[(x,y),(x,y+1)] += z
        b *= 2
    out, inc = defaultdict(F), defaultdict(F)
    allowed = {(x,x) for x in cells}
    for (x,y), z in edges.items():
        assert abs(z) <= 12*M*levels/m
        if z < 0:
            x,y,z = y,x,-z
        out[x] += z
        inc[y] += z
        if z:
            allowed.add((x,y))
    assert all(out[x]-inc[x]==d[x] for x in cells)
    reserve = 1 + int(max(max(out.values()),max(inc.values())))
    p = {x:p0[x]+reserve for x in cells}
    q = {x:q0[x]+reserve for x in cells}
    assert all(p[x]-out[x] == q[x]-inc[x] >= 0 for x in cells)
    # Removal of identical matched histogram from both sides leaves the very
    # same integer discrepancy on every dyadic ancestor.
    matched = {x:rng.randrange(20) for x in cells}
    assert all((p[x]+matched[x])-(q[x]+matched[x])==d[x] for x in cells)
    total = exact_integer_matching(p,q,allowed)
    return total, len(edges), sum(z.denominator>1 for z in edges.values())

if __name__ == "__main__":
    total, distinct, table = permutations_test(8)
    print("assignments:", total, "admissible ports:", distinct)
    print("clock and excess counts:", table)
    gen = Random(20261212)
    cases = [dyadic_hall(m,gen) for m in (2,4,8) for _ in range(64)]
    print("grids:",len(cases),"matched dates, edge tests, fractional edges:",
          tuple(map(sum,zip(*cases))))
