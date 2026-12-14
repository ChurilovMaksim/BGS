"""Enumerate the anchored rank-three incidence budgets and integer margins.

Exact finite controls: all ordered non-singleton profiles on four through
six active dates. Inactive dates do not change the endpoint incidences.
No contour estimate, phase cancellation or spectral law is tested here.
"""
from collections import Counter


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def partitions(n, word=(0,)):
    if len(word) == n:
        yield word
        return
    for label in range(max(word)+2):
        yield from partitions(n, word+(label,))


def main():
    stats = Counter()
    for n in range(4, 7):
        for p in partitions(n):
            mult = Counter(p)
            if n-len(mult) != 3 or min(mult.values()) < 2:
                continue
            sizes = tuple(sorted(mult.values(), reverse=True))
            if p[0] != p[-1]:
                status = 'distinct'
                for end in (p[0], p[-1]):
                    check(48*(2*mult[end]-1)-102 >= 42, p)
            elif mult[p[0]] > 2:
                status = 'repeated'
                check(48*(2*mult[p[0]]-2)-152 >= 40, p)
            else:
                status = 'pair'
                check(48*(2*mult[p[0]]-2) < 152, p)
            stats[sizes,status] += 1
    check(stats == {((4,), 'repeated'): 1, ((3,2), 'distinct'): 6,
                    ((3,2), 'repeated'): 3, ((3,2), 'pair'): 1,
                    ((2,2,2), 'distinct'): 12, ((2,2,2), 'pair'): 3}, stats)
    print("anchored rank-three profiles:", sum(stats.values()),
          "pair-only exceptions:", sum(v for (_,t),v in stats.items() if t == 'pair'))


if __name__ == '__main__':
    main()
