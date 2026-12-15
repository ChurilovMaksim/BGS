"""Exact finite checks of algebra in the dimension-window pressure estimate.

No nonlinear root phase, pressure, trace norm, or asymptotic is certified.
Pure integer operations; all cases and bounds are explicit below.
"""
from collections import Counter
from itertools import product

cnt = Counter()


def check(ok, key):
    if not ok:
        raise ArithmeticError(key)
    cnt[key] += 1


def cat(w):
    x, y = w
    return 3*x-4*y, -2*x+3*y


def symp(a, b):
    return a[0]*b[1]-a[1]*b[0]


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def deck(a, x, d):
    return a[0]*a[1]*d-symp(a, x)


v = list(product(range(-2, 3), repeat=2))
for k in range(1, 13):
    for a, b in product(v, repeat=2):
        check((k*(deck(cat(a), cat(b), 7)-deck(a, b, 7))) % 14 == 0, 'deck_L')
        x = (2, 3)
        check((k*(deck(a, add(x, (7*b[0], 7*b[1])), 7)
                  + deck(b, x, 7)-deck(add(a, b), x, 7))) % 14 == 0, 'deck_add')
        j = 3

        def weyl(a, j):
            return a[0]*(2*j+a[1])

        check((weyl(a, j)+weyl(b, j+a[1])-weyl(add(a, b), j)+symp(a, b))
              % (2*k) == 0, 'Weyl')
    for d, j, b in product(v, range(k), range(k)):
        a = (b+d[0]) % k
        check((2*j*a+d[1]*(2*a-d[0])-d[0]*(2*j+d[1])-2*(j+d[1])*b)
              % (2*k) == 0, 'Zak')

A, C = 1, 0
B, E = 0, 1
for m in range(1, 6):
    A, C = cat((A, C))
    B, E = cat((B, E))
    a, b, c, d = A-1, B, C, E-1
    n = abs(a*d-b*c)
    queue = [(0, 0)]
    roots = set(queue)
    for x, y in queue:
        for i, j in [(d, -c), (-b, a)]:
            p = ((x+i) % n, (y+j) % n)
            if p not in roots:
                roots.add(p)
                queue.append(p)
    check(len(roots) == n, 'root_counts')
    for x, y in queue:
        u = (a*x+b*y)//n
        t = (c*x+d*y)//n
        check(u*n == a*x+b*y and t*n == c*x+d*y, 'bare_winding')
        lhs = n*(n*u*t+u*y-t*x)
        rhs = (x+n*u)*(y+n*t)-x*y-2*t*x*n
        check(lhs == rhs, 'bare_action')
        r, w = x+n, y-2*n
        U, T = u+a-2*b, t+c-2*d
        check((n*U*T+U*w-T*r-(n*u*t+u*y-t*x)) % (2*n) == 0, 'bare_lift')
        for k in range(1, 13):
            check((k*lhs-k*rhs) % (2*n*n) == 0, 'bare_levels')

for a, b, c, d in product(range(4), repeat=4):
    if a+b+c+d == 0:
        continue
    z = (a-c)**2+(b-d)**2
    P = [(a+b+c+d)**2, z, (a-b+c-d)**2, z]
    for K in range(1, 13):

        def block(h):
            return sum((2*K-abs(l))*P[(l+h) % 4] for l in range(1-2*K, 2*K))

        u = block(0)
        for h in range(8):
            v0 = block(h)
            check(K*sum(P[(h+l) % 4] for l in range(K)) <= v0 <= u, 'Fejer_block')
for H in range(1, 129):
    check(6*sum((H-abs(j))*j*j for j in range(1-H, H)) == H*H*(H*H-1), 'Fejer_second')
    for a, b in [(11, 10), (3, 2), (2, 1), (3, 1), (13, 4), (4, 1), (7, 1)]:
        check(sum((H-j)*a**j*b**(H-j) for j in range(1, H))*(a-b)**2
              <= b*a**(H+1), 'endpoint')
print(sorted(cnt.items()), sum(cnt.values()))
