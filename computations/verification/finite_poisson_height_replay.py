"""Exact rational enclosures for the Poisson height-two comparisons."""
from fractions import Fraction as Q


def check(prop, label):
    if not prop:
        raise ArithmeticError(label)


def atan_bounds(x, terms):
    partial = sum((-1) ** j * x ** (2*j+1) / (2*j+1) for j in range(terms))
    other = partial + (-1)**terms * x ** (2*terms+1) / (2*terms+1)
    return min(partial, other), max(partial, other)


def exponential_bounds(x, terms=90):
    # Partial sum through 'terms' and a geometric majorant for the positive tail.
    check(0 <= x < terms + 2, "exponential enclosure domain")
    term = ans = Q(1)
    for j in range(1, terms + 1):
        term *= x / j
        ans += term
    return ans, ans + term * x / (terms+1) / (1 - x / (terms+2))


pi_lo = Q(314159, 100000)
pi_hi = Q(31416, 10000)
a_lo, a_hi = 8*pi_lo, 8*pi_hi
a,b = atan_bounds(Q(1,5), 10), atan_bounds(Q(1,239), 6)
check(pi_lo < 16*a[0]-4*b[1] < 16*a[1]-4*b[0] < pi_hi, "Machin pi")
e_lo, e_hi = exponential_bounds(Q(1), 12)
check(Q(2718,1000) < e_lo < e_hi < Q(11,4), "e bounds")


def haar_bounds(n):
    exp_a_lo = exponential_bounds(a_lo)[0]
    z_hi = a_hi/(2*n)
    z_lo = a_lo/(2*n)
    # sinh(z)/z <= 1/(1-z^2/6), and sinh(z)/z >= 1+z^2/6.
    if n == 11:
        exp_z_hi = exponential_bounds(z_hi, 28)[1]
        ratio_lower = 2*z_hi/(exp_z_hi-1/exp_z_hi)
    else:
        ratio_lower = 1-z_hi**2/6
    lo = 2/a_hi**2*(1-1/exp_a_lo)*ratio_lower**2
    hi = 2/a_lo**2*(1+z_lo**2/6)**(-2)
    return lo, hi


def bare_tower_upper(k):
    p = 11
    N = p**k
    coeff = 2*(1-Q(1,p*p))
    c = a_lo * Q(12,11)
    # Exact head, followed by a common envelope for all remaining layers.
    # Its full geometric tail exactly absorbs the disjoint constant trace term.
    head_len = min(k,3)
    head = sum(coeff*Q(1,p**(2*d))/(exponential_bounds(c/p**d)[0]-1) for d in range(head_len))
    if k >= 3:
        return head + 2/(a_lo*p**3)
    return head + Q(2,N*N)/(exponential_bounds(a_lo/N)[0]-1)


def transport_upper(h_lower, h_upper, h_sqrt_lower, rms):
    e = Q(2718,1000)
    check(h_sqrt_lower**2 < h_lower, "gap root")
    return rms/(2*e*h_sqrt_lower)*(2+2*h_upper/(3*e))


N = 1999999999999999999999999999999999999999784341
# (N+1)-clock trace-square spectrum: weight 1 off return multiples and N^2 on them.
bare_pin = Q(2,N)/a_lo + 2/(exponential_bounds(a_lo)[0]-1)
check(bare_pin < Q(6,10**6)**2, "pinned bare variance")
pin_transfer = transport_upper(Q(999,1000), Q(1), Q(999,1000), Q(491,10**6))
check((Q(6,10**6)+pin_transfer)**2 < Q(45,10**9), "pinned physical variance")
check(haar_bounds(N)[0] > Q(315,10**5), "pinned Haar")

# Small k use only a very crude direct bound on eigendistance from the fixed kick.
check(Q(3,10)*1331**2 / 10**80 < Q(1,10**72), "direct RMS for k <= 3")
small_transfer = transport_upper(Q(11,12), Q(11,12), Q(957,1000), Q(1,10**72))
check((Q(433,10**4)+small_transfer)**2 < Q(19,10**4), "k=1 physical")
check(bare_tower_upper(1) < Q(433,10**4)**2, "k=1 bare")
check(haar_bounds(11)[0] > Q(2,1000), "k=1 Haar")

check(max(bare_tower_upper(2),bare_tower_upper(3)) < Q(2072,10**6), "all k>=2 bare")
check(haar_bounds(121)[0] > Q(315,10**5), "all k>=2 Haar")
tower_transfer = transport_upper(Q(11,12), Q(11,12), Q(957,1000), Q(1,200))
root = Q(4553,10**5)
check(Q(2072,10**6) < root**2, "bare square root")
check((root+tower_transfer)**2 < Q(228,10**5), "2<=k<=43 physical")

check(Q(27,10)**11 * Q(5,4) > 64000, "Haar clipping tail")
check(Q(315,10**5)-Q(45,10**9)-Q(2,10**5) > Q(312,10**5), "pinned clipped margin")
check(Q(2,1000)-Q(19,10**4)-Q(2,10**5) == Q(8,10**5), "k=1 clipped margin")
check(Q(315,10**5)-Q(228,10**5)-Q(2,10**5) == Q(85,10**5), "2<=k<=43 clipped margin")
print("Exact pinned and tower Poisson variance, transport and clipping guards passed")
