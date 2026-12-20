#!/usr/bin/env python3
"""Exact finite controls for the two pairing-forest inequalities.

No floating-point weights and no assertion-dependent checks. These tests are
not the growing-order Weingarten moment proof.
"""
from itertools import permutations
import json


def components(n, edges):
    parent = list(range(n))
    def root(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for a, b in edges:
        parent[root(a)] = root(b)
    return len({root(a) for a in range(n)})


def arcs(p):
    return tuple(enumerate(p))


def replay(k):
    q = 2*k
    pair_a = tuple((2*i, 2*i+1) for i in range(k))
    pair_b = tuple((2*i, (2*i+q-1) % q) for i in range(k))
    cached = []
    for p in permutations(range(q)):
        if any(a == b for a,b in enumerate(p)):
            continue
        e = arcs(p)
        inv = tuple(p.index(j) for j in range(q))
        cached.append((p, e, inv, components(q, e),
                       components(q, e+pair_a), components(q, e+pair_b)))
    maxima = {}
    counts = 0
    for _, se, sinv, cs, _, sb in cached:
        for p, pe, _, cp, sa, _ in cached:
            length = q-components(q, arcs(tuple(sinv[j] for j in p)))
            t = components(q,se+pe)
            r = cs+cp-sa-sb
            s = sa+sb
            if t > r+1 or length < cs+cp-2*t or s-length > min(k+1,r+2):
                raise SystemExit(f'failed genus/forest inequality at k={k}')
            if not (0 <= 2*k-r <= 2*k):
                raise SystemExit(f'failed degree bound at k={k}')
            for eta in (0, 14, 24, 30, 49):
                # eta is in hundredths, and all powers are scaled by 100.
                actual = 100*(-2*k-length+s)+2*eta*(2*k-r)
                bound = 100*(1-k)+2*eta*(k+1)
                if actual > bound:
                    raise SystemExit(f'failed aperture exponent at k={k}, eta={eta}')
                maxima[str(eta)] = max(maxima.get(str(eta),actual),actual)
            counts += 1
    return {'k':k,'derangement_pairs':counts,'max_exponent_times_100':maxima}


if __name__ == '__main__':
    data = [replay(k) for k in (1,2,3)]
    if [x['derangement_pairs'] for x in data] != [1,81,70225]:
        raise SystemExit('unexpected enumeration count')
    print(json.dumps({'status':'PASS','rows':data},separators=(',',':'),sort_keys=True))
