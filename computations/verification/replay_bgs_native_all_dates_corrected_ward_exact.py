"""Finite exact combinatorics only; not a replay of the analytic estimate."""
from itertools import product

def need(ok):
    if not ok:
        raise ArithmeticError("cluster identity failure")

count = 0
for m in range(3, 13):
    for bits in product((False, True), repeat=m):
        n = sum(bits)
        if not n:
            continue
        if n == m:
            pool = set(range(1, m))
            sel = set()
            while pool:
                v = min(pool)
                sel.add(v)
                pool -= {(v+j)%m for j in range(-2,3)}
            need(10*len(sel) >= m)
        else:
            cut = bits.index(False)
            off = [int(bits[(cut+t)%m]) for t in range(m)]
            used = set()
            a = 1
            Ltotal = 0
            while a < m:
                if not off[a]:
                    a += 1
                    continue
                b = a
                while b < m and off[b]:
                    b += 1
                edges = set(range(a-1,b))
                need(not edges & used)
                used |= edges
                selected = list(range(a,b,3))
                L = b-a
                need(3*len(selected) >= L)
                need(all(sum(abs(t-i)<=1 for i in selected) <= 1
                         for t in range(a,b)))
                need(L+1 == len(edges))
                Ltotal += L
                a = b
            need(Ltotal == n)
        count += 1
print(f'checked {count} nonempty cyclic masks, lengths 3..12')
