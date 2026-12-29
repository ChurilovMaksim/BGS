"""Finite exact kernel and adversarial controls; not a numerical proof of an L2 or quantum gap."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product


def act(a, v):
    p, q, r, s = a
    x, y = v
    return p*x + q*y, r*x + s*y


def quarter(v):
    return -v[1], v[0]


def inverse_quarter(v):
    return v[1], -v[0]


def transpose(a):
    p, q, r, s = a
    return p, r, q, s


def cofactor(a):
    p, q, r, s = a
    return s, -r, -q, p


def norm2(v):
    return sum(x*x for x in v)


def cotangent_kernel():
    seen = 0
    for a in product(range(-3, 4), repeat=4):
        p, q, r, s = a
        if p*s-q*r != 1:
            continue
        for v in product(range(-2, 3), repeat=2):
            if v == (0, 0):
                continue
            w = act(cofactor(a), v)
            assert w == quarter(act(a, inverse_quarter(v)))
            assert act(transpose(a), w) == v
            # At the moved normalized direction the inverse cancels log stretch exactly.
            assert Q(norm2(w), norm2(v))*Q(norm2(act(transpose(a), w)), norm2(w)) == 1
            seen += 1
    # A matrix with determinant -1 does not meet the inverse identity.
    assert act(transpose((1, 0, 0, -1)), act(cofactor((1, 0, 0, -1)), (1, 2))) != (1, 2)
    return seen


def two_shore_kernel():
    checks = strict = 0
    slopes = (Q(1, 3), Q(2, 3), Q(1), Q(4, 3), Q(3))
    for m, n in product(range(5), repeat=2):
        if m+n == 0:
            continue
        for a, b in product(slopes, repeat=2):
            # Exponentiate twice the logarithmic inequality and clear rational weights.
            lhs = ((m*a+n*b)/(m+n))**(m+n)
            rhs = a**m*b**n
            assert lhs >= rhs
            assert (lhs == rhs) == (not m or not n or a == b)
            strict += lhs > rhs
            checks += 1
    return checks, strict


def cyclic_projection_kernel():
    # Order-three nontrivial affine twists, in Q[w]/(w^2+w+1) and not in floating point.
    omega = ((1, 0), (0, 1), (-1, -1))
    v = ((Q(2), Q(-1)), (Q(1, 2), Q(4)), (Q(1), Q(3, 2)))
    def mult(x, y):
        a,b = x
        c,d = y
        return a*c-b*d, a*d+b*c-b*d
    def add(x, y):
        return x[0]+y[0], x[1]+y[1]
    def scale(u, z):
        return tuple(mult(u, x) for x in z)
    def sub(u, z):
        return tuple((a-c,b-d) for (a,b),(c,d) in zip(u,z))
    def nrm(z):
        return sum(a*a-a*b+b*b for a,b in z)
    def shift(z, m):
        return tuple(z[(k+m) % 3] for k in range(3))
    def proj(z, c):
        out = ((0, 0),)*3
        for m in range(3):
            q = scale(omega[(-c*m) % 3], shift(z,m))
            out = tuple(add(x,y) for x,y in zip(out,q))
        return scale((Q(1,3),0),out)
    checks = 0
    for c in range(3):
        av = proj(v,c)
        assert proj(av,c) == av
        assert nrm(v) == nrm(av) + nrm(sub(v,av))
        for m in range(3):
            z = scale(omega[(-c*m) % 3],shift(v,m))
            assert scale(omega[(-c*m) % 3],shift(av,m)) == av
            assert nrm(sub(v,z)) <= 4*nrm(sub(v,av))
            checks += 1
    return checks


def torus_alias_adversary():
    # Three finite rational translations: u=(K,K) is a centered exact resonant
    # character common to all. Their continuous coordinate flows are jointly ergodic.
    # This defeats a gap proof based only on strong convergence of discrete averages.
    # The missing assumption in this model is stretch (all derivatives are identity).
    checks = 0
    for K in (3,5,11,41,101):
        u=(K,K)
        for v in ((1,0),(0,1),(1,1)):
            for m in range(K):
                assert m*(u[0]*v[0]+u[1]*v[1]) % K == 0
                checks += 1
        assert u != (0,0)
    return checks


def drift_adversary():
    # h = additive coboundary on a 3-cycle. Inverse values at moved base
    # give pointwise exact cancellation. Same-base cancellation need not hold;
    # if one drops invariance, the average signed drift can be strictly positive.
    base=(0, 1, 4)
    h=[base[(j+1)%3]-base[j] for j in range(3)]
    rev=[base[(j-1)%3]-base[j] for j in range(3)]
    assert all(h[j]+rev[(j+1)%3] == 0 for j in range(3))
    assert sum(h)+sum(rev) == 0 and h[0]+rev[0] > 0
    return len(base)


def main():
    cs=cotangent_kernel()
    n,strict=two_shore_kernel()
    pr=cyclic_projection_kernel()
    aliases=torus_alias_adversary()
    inv=drift_adversary()
    print(f"PASS exact cotangent ratio/inverse: {cs} SL(2,Z)-vector pairs")
    print(f"PASS two-shore weighted logarithmic inequality: {n} exact rational cases ({strict} strict)")
    print(f"PASS exact three affine projectors/all-power bounds: {pr} tests over Q(zeta_3)")
    print(f"PASS adversarial aliased finite translations: {aliases} distinct (K,v,m) tests")
    print(f"PASS inverse signed-drift controls: {inv} toy orbit points, non-invariant-law negative control")
    print("SCOPE: algebraic kernels only; no spectral gap constant, microlocal proof or quantum theorem computed.")


if __name__ == "__main__":
    main()
