"""Finite λ arithmetic for the 11-power tower. No analytic or limit claims."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product

p = 11


def mul(x, y, n):
    return ((x[0]*y[0]+2*x[1]*y[1]) % n,
            (x[0]*y[1]+x[1]*y[0]) % n)


def power(x, j, n):
    v = (1, 0)
    while j:
        if j & 1:
            v = mul(v, x, n)
        x = mul(x, x, n)
        j >>= 1
    return v


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def run():
    terms = fourier = 0
    for k in (4, 5, 6):
        N = p**k
        R = 12*p**(k-1)
        assert power((3, 2), R, N) == (1, 0)
        assert power((3, 2), R//11, N) != (1, 0)
        assert all(power((3, 2), R//d, N) != (1, 0) for d in (2, 3))
        b = k//2
        q = p**b
        h = R//q
        off = N//q
        v = power((3, 2), h, N)
        assert (v[0]-1) % N == 0 and v[1] % off == 0
        c = v[1]//off
        assert c % p
        for m in (1, 2, 5, 6, 9, h-1):
            u, v = power((3, 2), m, N)
            tr_minus_two = (2*u-2) % q
            deriv = c * pow(2*tr_minus_two, -1, q) % q
            cayley = lambda z: z[1]*pow(4*(1-z[0]), -1, N) % N
            X = cayley((u, v))
            for s in (0, 1, 2, 11, q-1):
                assert (cayley(power((3, 2), m+s*h, N))-X) % N == off*(s*deriv % q)
                fourier += 1
        for j in range(1, b+1):
            q = p**j
            H = R//q
            S0 = N//q
            unit = power((3, 2), H, N)
            c = unit[1]//S0
            assert unit[0] == 1 and c % p
            for ell, s, a in product(range(1, 2*q), range(-3, 4), ((0, 8), (1, 0), (1, 3))):
                if ell % p == 0:
                    continue
                x = tuple(s*pow(ell, -1, q)*a0 % q for a0 in a)
                z1 = power((3, 2), (H*s) % R, N)
                z2 = power((3, 2), H*ell, N)
                e = (-det(a,mul(z1,a,N))+det(x,mul(z2,x,N)))*pow(2,-1,N)
                e1 = S0*(c*det(a,(2*a[1],a[0]))*pow(2,-1,q)
                        *(s*s*pow(ell,-1,q)-s))
                assert (e-e1) % N == 0
                terms += 1
    print(f"PASS: {fourier} exact Cayley increments; {terms} quadratic-phase checks")


if __name__ == "__main__":
    run()
