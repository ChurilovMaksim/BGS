"""Exact finite algebra for the commuting comparison, not a physical limit.

Cyclotomic averages below test the first and second harmonic cancellations
on a toy grid. They are not a discretization of the Gaussian tail argument.
"""
from fractions import Fraction as F


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


# In Z[exp(2*pi*i/32)], z^16=-1.  An average over X=j/4,
# j=0,...,31 kills both harmonics at each tested plateau clock t=r/8.
def cyclo(exponents):
    a = [0]*16
    for m in exponents:
        a[m % 16] += 1 if m % 32 < 16 else -1
    return tuple(a)


def second(terms):
    return cyclo(i-j for row in terms for i in row for j in row)


harmonics = 0
for r in range(10, 15):
    for p in range(1, 21):
        for low in (True, False):
            shifts = [(4*j+2 if low else 0)*r for j in range(p)]
            terms = [[sgn*(r*x+h) for h in shifts for sgn in (-1, 1)]
                     for x in range(32)]
            check(cyclo(i for row in terms for i in row) == (0,)*16, "zero mean")
            check(second(terms) == tuple(64*c for c in second([shifts])), "paired power")
            harmonics += 1
        pair = [[p+r*x, 3*p-r*x] for x in range(32)]
        check(second(pair) == (64,)+(0,)*15, "unselected pair")
        harmonics += 1

# Group selection, span and exact determinant conservation. Positions are
# integer multiples of 1/7 in unfolded units; repeated points are allowed.
groups = 0
for n in range(11, 312, 10):
    xs = sorted((j*j+13*j+7) % (7*n) for j in range(n))
    for p in range(1, 12):
        blocks = [xs[i:i+2*p] for i in range(0,n+1-2*p,2*p)]
        check(sum(row[-1]-row[0] for row in blocks) <= 7*n, "span")
        for L in (3, 5, 10, 100):
            eligible = [row for row in blocks if row[-1]-row[0] <= 7*L*p]
            check(len(eligible) >= max(0, ((L-2)*n)//(2*p*L)-1), "selection")
        for row in blocks:
            # Lift to 28*p units per unfolded spacing. Test any common X.
            center = 2*sum(row)
            for low in (True,False):
                moved = [center + sgn*(p*n+(14*p*(2*j+1) if low else 0))
                         for j in range(p) for sgn in (-1,1)]
                check(sum(moved) == 4*p*sum(row), "group mean")
                groups += 1

# J6 signed Fourier orientation and the mean row, in Z[C_32].
gram_rows = 0
for k in range(1, 15):
    angles = [(7*j*j+3*j+11) % 32 for j in range(53)]
    coeff = {l: (l*l+2) % 7 - 3 for l in range(-k,k+1)}
    by_point = []
    for x in angles:
        h = [0]*32
        for l,c in coeff.items():
            h[(-l*x)%32] += c
        by_point.append(h)
    powers = {}
    for d in range(-2*k,2*k+1):
        a = [0]*32
        for x in angles:
            a[(d*x)%32] += 1
        powers[d] = a
    for m in range(-k,k+1):
        left = [sum(h[(r-m*x)%32] for x,h in zip(angles,by_point)) for r in range(32)]
        right = [sum(c*powers[m-l][r] for l,c in coeff.items()) for r in range(32)]
        check(left == right, ("mean/Gram", k, m))
        gram_rows += 1

# Both halves of w integrate to 16/(4*3) each. Interpolating the
# conservative geometric-sum upper bound 2*W0/p suffices here.
W0 = 2*F(16, 4*3)
check(W0 == F(8,3) and 100*3 > 16*10, "band integral and Gaussian exponent")
targets = [F(1,10**e) for e in range(1,9)] + [F(i,3) for i in range(1,101)]
for v in targets:
    p = L = 3
    while True:
        frac = 1-F(2,L)
        lo = (1-frac)*W0 + frac*2*W0/p
        hi = (1-frac)*W0 + frac*p*W0
        if lo < v < hi:
            break
        p *= 2
        L *= 2
    mix = (v-lo)/(hi-lo)
    check(0 < mix < 1 and (1-mix)*lo + mix*hi == v, "mixture")
print(f"PASS harmonics={harmonics} conserved_groups={groups} gram_rows={gram_rows} "
      f"target_guards={len(targets)}")
