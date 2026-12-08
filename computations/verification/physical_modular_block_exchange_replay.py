"""Finite permutation and wire-contraction checks for long block exchange.

Tests exact integer clocks and a finite independent wire replay, not signed
amplitudes of the physical kick, the asymptotic, or the BGS pair law.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from itertools import product
from random import Random


def offsets(order, lengths, start):
    result = {}
    for block in order:
        result[block] = start
        start += lengths[block]
    return result


def event_map(lengths, ordering, in_start, out_start, prefix=0):
    m = prefix + sum(lengths)
    a = offsets(range(len(lengths)), lengths, in_start)
    b = offsets(ordering, lengths, out_start)
    mapping = list(range(m))
    for g, length in enumerate(lengths):
        for i in range(length):
            mapping[(a[g] + i) % m] = (b[g] + i) % m
    assert len(set(mapping)) == m
    return tuple(mapping)


def inverse(p):
    ans = [0] * len(p)
    for i, j in enumerate(p):
        ans[j] = i
    return tuple(ans)


def check_one(mapping, stride, prefix):
    m = len(mapping)
    shifts = tuple((f - i) % m for i, f in enumerate(mapping))
    breaks = tuple(i for i, q in enumerate(shifts) if q != shifts[i - 1])
    if prefix:
        assert all(mapping[i] == i for i in range(prefix))
        assert all((i - prefix) % stride == 0 for i in breaks)
        assert 200 * max(Counter(shifts[prefix:]).values()) <= 103 * (m - prefix)
    else:
        assert all(i % stride == 0 and stride <= i <= m - stride for i in breaks)
        assert 32 * max(Counter(shifts).values()) <= 17 * m


def clock_replay():
    rng = Random(20261208)
    individual = pair = 0
    stride = 4
    for k in (4, 8, 12, 16, 20, 24, 28, 32):
        beta = [x + a for x in range(0, k, 4) for a in (0, 3, 2, 1)]
        assert set(beta) == set(range(k))
        for rem in range(4):
            for protected in (False, True):
                selected = set()
                for _ in range(8):
                    if protected:
                        lengths = [128 + stride * rng.choice((-1, 0, 1)) for _ in range(k)]
                        # Comparison pool uses a common m, so normalize the last
                        # length and use a common protected prefix for each k.
                        lengths[-1] += 128 * k - sum(lengths)
                        if not (120 <= lengths[-1] <= 136):
                            continue
                        prefix = 100 * 128 * k
                        q = event_map(lengths, beta, prefix, prefix, prefix)
                        roots = (q, inverse(q))
                    else:
                        m = 128 * k + rem
                        lengths = [128 + stride * rng.choice((0, 1)) for _ in range(k - 1)]
                        lengths += [m - sum(lengths)]
                        if lengths[-1] < 112:
                            continue
                        # Both circular descriptions place the remainder last.
                        last = beta.index(k - 1)
                        beta_cut = beta[last + 1:] + beta[:last + 1]
                        q = event_map(lengths, beta_cut, 4, 8)
                        prefix = 0
                        roots = (q, inverse(q))
                    for f in roots:
                        check_one(f, stride, prefix)
                        for g in selected:
                            if f != g:
                                assert sum(x != y for x, y in zip(f, g, strict=True)) >= stride
                                pair += 1
                        selected.add(f)
                        individual += 1
    return individual, pair


def wire_replay():
    count = 0
    for n in (2, 3):
        for k in (4, 8, 12):
            order = tuple(x + a for x in range(0, k, 4) for a in (0, 3, 2, 1))
            s = tuple((j + 1) % k for j in range(k))
            t = {order[j]: order[(j + 1) % k] for j in range(k)}
            survivors = sum(
                all(w[s[j]] == w[t[j]] for j in range(k))
                for w in product(range(n), repeat=k)
            )
            assert survivors == n ** (k // 2)
            count += n**k
    return count


if __name__ == "__main__":
    individual, pair = clock_replay()
    print(f"PASS: {individual} clock maps, {pair} distinct-map overlays, "
          f"{wire_replay()} exact wire assignments.")
