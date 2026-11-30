#!/usr/bin/env python3
"""Exact algebra replay for candidate finite-lag light junctions."""
from itertools import product

import verify_aligned_logarithmic_arc as arc_replay

N, U, ONE, ZERO = arc_replay.N, arc_replay.U, arc_replay.ONE, arc_replay.ZERO
add, anchors, conj, gsum = arc_replay.add, arc_replay.anchors, arc_replay.conj, arc_replay.gsum
mul, powers = arc_replay.mul, arc_replay.powers
require_equal, scale, weights = arc_replay.require_equal, arc_replay.scale, arc_replay.weights


def path_word(labels):
    result = ONE
    for a, b in zip(labels, labels[1:]):
        result = mul(result, U[a][b])
    return result


def overlap_direct(p, r, w, z):
    """Old match ends at i=-1, new starts at -p and at r-p."""
    result = ZERO
    for overlap in product(range(N), repeat=p):
        for middle_y in product(range(N), repeat=r):
            xx = (w, *overlap, z)
            yy = (w, *overlap, *middle_y, z)
            if yy[r] == w:
                continue
            if yy[r+1:r+1+p] != overlap:
                continue
            result = add(result, mul(path_word(xx), conj(path_word(yy))))
    return result


def overlap_compressed(p, r, w, z):
    up = powers(U, r+1)
    result = ZERO
    for overlap in product(range(N), repeat=p):
        common = path_word((w, *overlap, z))
        weight = mul(common, conj(common))
        if p >= r:
            if overlap[r-1] == w or any(overlap[j] != overlap[j+r]
                                         for j in range(p-r)):
                continue
            unpaired = path_word((overlap[-1], *overlap[p-r:]))
        else:
            gap = up[r-p+1][overlap[-1]][overlap[0]]
            bad = mul(up[r-p][overlap[-1]][w], U[w][overlap[0]])
            unpaired = mul(add(gap, scale(-1, bad)), path_word(overlap))
        result = add(result, mul(weight, conj(unpaired)))
    return result


def disjoint_direct(a, b, w, z):
    result = ZERO
    for gap_x in product(range(N), repeat=a):
        xx = (w, *gap_x, z)
        for gap_y in product(range(N), repeat=b):
            yy = (w, *gap_y, z)
            if xx[-2] != yy[-2]:
                result = add(result, mul(path_word(xx), conj(path_word(yy))))
    return result


def disjoint_compressed(a, b, w, z):
    up = powers(U, max(a, b)+1)
    total = mul(up[a+1][w][z], conj(up[b+1][w][z]))
    bad = gsum(
        mul(mul(up[a][w][v], conj(up[b][w][v])), mul(U[v][z], conj(U[v][z])))
        for v in range(N)
    )
    return add(total, scale(-1, bad))


def direct_union(m, length, diameter):
    out = ZERO
    words = list(weights(m))
    for x, ax in words:
        for y, ay in words:
            if any(anchors([x[i] == y[(i+d) % m] for i in range(m)], length)
                   for d in range(diameter+1)):
                out = add(out, mul(ax, conj(ay)))
    return out


def possible_starts(m, length):
    sets = []
    for flags in product([False, True], repeat=m):
        sites = [i for i, yes in enumerate(flags) if yes]
        if any((i-j) % m <= length for i in sites for j in sites if i != j):
            continue
        sets.append(sites)
    return sets


def merged_intersection(m, length, selection):
    parents = list(range(2*m))

    def root(i):
        while parents[i] != i:
            i = parents[i]
        return i

    guards = []
    for d, s in selection:
        guards.append(((s-1) % m, m+(s+d-1) % m))
        for j in range(length):
            x, y = root((s+j) % m), root(m+(s+j+d) % m)
            parents[x] = y
    guards = [(root(x), root(y)) for x, y in guards]
    if any(x == y for x, y in guards):
        return ZERO
    classes = {root(i) for i in range(2*m)}
    out = ZERO
    for values in product(range(N), repeat=len(classes)):
        labels = dict(zip(classes, values))
        if any(labels[x] == labels[y] for x, y in guards):
            continue
        x = tuple(labels[root(i)] for i in range(m))
        y = tuple(labels[root(i)] for i in range(m, 2*m))
        out = add(out, mul(path_word(x + x[:1]), conj(path_word(y + y[:1]))))
    return out


def exact_union_ie(m, length, diameter):
    out, count = ZERO, 0
    starts = possible_starts(m, length)
    for choices in product(starts, repeat=diameter+1):
        selected = [(d, s) for d, subset in enumerate(choices) for s in subset]
        if not selected:
            continue
        out = add(out, scale((-1)**(len(selected)+1),
                             merged_intersection(m, length, selected)))
        count += 1
    return out, count


def main():
    n = 0
    for p, r, w, z in product(range(1, 8), range(1, 5), range(N), range(N)):
        require_equal(overlap_direct(p, r, w, z), overlap_compressed(p, r, w, z),
                      f"overlap p={p}, r={r}, w={w}, z={z}")
        n += 1
    for a, b, w in product(range(5), range(5), range(N)):
        row = []
        for z in range(N):
            got = disjoint_compressed(a, b, w, z)
            require_equal(disjoint_direct(a, b, w, z), got,
                          f"disjoint a={a}, b={b}, w={w}, z={z}")
            row.append(got)
            n += 1
        require_equal(gsum(row), ZERO, f"zero row sum a={a}, b={b}, w={w}")
    mchecks = 0
    for m, length, diameter in [(5, 2, 2), (6, 2, 2), (6, 3, 3)]:
        value, checked = exact_union_ie(m, length, diameter)
        require_equal(value, direct_union(m, length, diameter),
                      f"merged exact many-lag union m={m}, L={length}, D={diameter}")
        mchecks += checked
    print(f"PASS: {n} exact finite-lag light junctions; all disjoint row sums zero.")
    print(f"PASS: exact once-counted unions across 3 and 4 shifts, {mchecks} selections.")


if __name__ == "__main__":
    main()
