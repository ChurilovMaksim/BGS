"""Independent exact finite check of the regular dictionary Gram identity.

The examples check bookkeeping with integer complex amplitudes, not native
spectral estimates, overlap truncation error, or the large-N theorem.
"""
from itertools import product, combinations
from collections import defaultdict

def check(A, m, L, R):
    words = []
    for w in product(range(A), repeat=m):
        short = [tuple((w[(i + j) % m] for j in range(L - 1))) for i in range(m)]
        if len(set(short)) < m:
            continue
        canon = min((w[i:] + w[:i] for i in range(m)))
        score = sum(((i + 1) * v for i, v in enumerate(canon)))
        a, b = (score % 13 - 6, score * score % 17 - 8)
        deck = {tuple((w[(i + j) % m] for j in range(L))): (i, w[(i - 1) % m]) for i in range(m)}
        words.append((canon, a, b, deck))
    intervals = [frozenset(((i + j) % m for j in range(L))) for i in range(m)]

    def good(starts):
        return all((len(intervals[i] & intervals[j]) < R for i, j in combinations(starts, 2)))
    gram = defaultdict(lambda: [0, 0])
    for _, a, b, deck in words:
        for k in range(1, m + 1):
            for features in combinations(sorted(deck), k):
                if not good([deck[t][0] for t in features]):
                    continue
                for flag in range(1 << k):
                    tags = tuple((deck[t][1] if flag >> j & 1 else -1 for j, t in enumerate(features)))
                    entry = gram[features, tags]
                    entry[0] += a
                    entry[1] += b
    norms = defaultdict(int)
    for (features, tags), (a, b) in gram.items():
        norms[len(features)] += (-1) ** sum((t != -1 for t in tags)) * (a * a + b * b)
    direct = defaultdict(int)
    for _, a, b, D in words:
        for _, c, d, E in words:
            common = sorted((t for t in D.keys() & E.keys() if D[t][1] != E[t][1]))
            for k in range(1, len(common) + 1):
                count = sum((good([D[t][0] for t in features]) and good([E[t][0] for t in features]) for features in combinations(common, k)))
                direct[k] += count * (a * c + b * d)
    if not all((norms[k] == direct[k] for k in set(norms) | set(direct))):
        raise AssertionError('exact Gram check at source line 58')
    if R > L:
        complement = sum((a * c + b * d for _, a, b, D in words for _, c, d, E in words if not D.keys() & E.keys()))
        rotations = sum((a * c + b * d for V, a, b, _ in words for W, c, d, _ in words if V == W))
        full = sum((row[1] for row in words)) ** 2 + sum((row[2] for row in words)) ** 2
        if not full - rotations - sum(((-1) ** (k + 1) * v for k, v in norms.items())) == complement:
            raise AssertionError('exact Gram check at source line 66')
    if (A, m, L, R) == (3, 5, 3, 2):
        if not norms[2] == -750:
            raise AssertionError('exact Gram check at source line 68')
    print('PASS', (A, m, L, R), 'regular roots', len(words), 'features', len(gram), 'signed guard norms by order', dict(norms))
if __name__ == '__main__':
    for params in ((2, 5, 4, 1), (2, 5, 4, 4), (2, 5, 4, 5), (3, 5, 3, 1), (3, 5, 3, 2), (3, 5, 3, 4), (3, 6, 3, 2)):
        check(*params)
