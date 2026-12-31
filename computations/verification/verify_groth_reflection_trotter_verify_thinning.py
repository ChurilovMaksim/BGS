if not __debug__:
    raise RuntimeError('Assertions required')
from fractions import Fraction as Q
from itertools import product
import math, json
nfac = 0
ngen = 0
ntail = 0
for B in [Q(1, 3), Q(1), Q(3), Q(10)]:
    for s in [Q(1, 10), Q(1, 2), Q(9, 10), Q(-2), Q(-1, 5)]:
        C2 = B * B * (1 - s)
        for x in [Q(0), Q(1, 9), Q(3), Q(20)]:
            h = B * B / (B * B + x * x)
            if not (C2 + x * x) / (B * B + x * x) == 1 - s * h:
                raise RuntimeError('original finite predicate failed at line 12')
            nfac += 1
    hs = [B * B / (B * B + x * x) for x in [Q(0), Q(0), Q(1), Q(2), Q(5), Q(7)]]
    for z in [Q(0), Q(1, 4), Q(3, 5), Q(1), Q(5, 2)]:
        total = Q(0)
        for bits in product([0, 1], repeat=len(hs)):
            prob = Q(1)
            for bit, h in zip(bits, hs):
                prob *= h if bit else 1 - h
            total += prob * z ** sum(bits)
            ngen += 1
        if not total == math.prod((1 - h + z * h for h in hs)):
            raise RuntimeError('original finite predicate failed at line 22')
for L in [Q(1), Q(10), Q(99)]:
    for e in [Q(1, 20), Q(1, 10), Q(1, 5)]:
        B = e * L
        for k in [Q(1, 2), Q(1), Q(3), Q(100)]:
            x = k * L
            hB = B * B / (B * B + x * x)
            hL = L * L / (L * L + x * x)
            if not (x * x >= L * L / 4 and hB <= 5 * e * e * hL and (hB <= 4 * e * e)):
                raise RuntimeError('original finite predicate failed at line 28')
            ntail += 1
print(json.dumps({'scope': 'exact rational thinning-factor, finite Bernoulli PGF incl repeated labels, void-tail envelope algebra only', 'factor_cases': nfac, 'enumerated_Bernoulli_configs': ngen, 'tail_cases': ntail}, indent=2))
