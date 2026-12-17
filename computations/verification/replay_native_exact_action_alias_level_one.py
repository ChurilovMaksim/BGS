#!/usr/bin/env python3
"""Deterministic finite guards for the exact native action-alias proofs.

All decisions use integers or fractions, including trigonometric intervals.
These checks do not replace the analytic transfer or pressure proofs.
"""
import json
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


S = 10**36
ONE = (S, S)
ZERO = (0, 0)


def ceil(a, b):
    return -((-a) // b)


def iv(a, b=1):
    return a*S//b, ceil(a*S, b)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def neg(x):
    return -x[1], -x[0]


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    v = [a*b for a in x for b in y]
    return min(v)//S, ceil(max(v), S)


def inv(x):
    require(x[0] > 0, "positive reciprocal")
    return S*S//x[1], ceil(S*S, x[0])


def power(x, n):
    z = ONE
    for _ in range(n):
        z = mul(z, x)
    return z


def atan_inv(p, n):
    value = ZERO
    for j in range(n):
        v = iv(1, p**(2*j+1)*(2*j+1))
        value = add(value, neg(v) if j % 2 else v)
    err = iv(1, p**(2*n+1)*(2*n+1))[1]
    return value[0]-err, value[1]+err


def interval_guard():
    pi = sub(mul(iv(16), atan_inv(5, 28)), mul(iv(4), atan_inv(239, 13)))
    den = 10**35
    root = 141421356237309504880168872420969807
    require(root*root < 2*den*den < (root+1)**2, "sqrt 2 interval")
    pi_over_sqrt = mul(pi, inv((iv(root, den)[0], iv(root+1, den)[1])))

    def trig(x, offset):
        value = ZERO
        for j in range(20):
            k = 2*j+offset
            t = mul(power(x, k), iv(1, factorial(k)))
            value = add(value, neg(t) if j % 2 else t)
        k = 40+offset
        err = iv(4**k, factorial(k))[1]
        return value[0]-err, value[1]+err

    def R(k, p):
        a = mul(pi_over_sqrt, iv(2*k*k-p*p, 2))
        turns = (a[0]+pi[0])//(2*pi[0])
        x = sub(a, mul(pi, iv(2*turns)))
        require(-4*S < x[0] <= x[1] < 4*S, "reduced angle")
        return sub(trig(x, 1), mul(a, trig(x, 0)))

    out = ZERO
    for k, a, b in ((1,1,10),(6,-1,20),(7,9,10),(8,-1,20)):
        out = add(out, mul(iv(a,b), R(k,0)))
    for k, a, b in ((0,1,1),(1,1,1),(6,-1,2),(7,-1,1),(8,-1,2)):
        out = add(out, mul(iv(-3*a,500*b), R(k,1)))
    require(39*S < out[0] <= out[1] < 41*S, "positive slope")
    return [str(x) for x in out]


def monic_div(a, b):
    require(b[-1] == 1, "monic divisor")
    a = a[:]
    q = [0]*max(0, len(a)-len(b)+1)
    for j in reversed(range(len(q))):
        q[j] = a[j+len(b)-1]
        for i, z in enumerate(b):
            a[i+j] -= q[j]*z
    return q, a[:len(b)-1]


@lru_cache(maxsize=None)
def phi(n):
    p = [-1]+[0]*(n-1)+[1]
    for j in range(1, n):
        if n % j == 0:
            p, r = monic_div(p, phi(j))
            require(not any(r), "cyclotomic division")
    return p


def small_gauss_guard():
    L = ((3,-4),(-2,3))
    M = ((1,0),(0,1))
    out = []
    for m in (1,2,3):
        M = tuple(tuple(sum(M[i][k]*L[k][j] for k in (0,1))
                        for j in (0,1)) for i in (0,1))
        a,b = M[0][0]-1,M[0][1]
        c,d = M[1][0],M[1][1]-1
        det = a*d-b*c
        D,K = abs(det),2*abs(det)
        points = []
        G = [0]*K
        for i in range(D):
            for j in range(D):
                u,v = a*i+b*j,c*i+d*j
                if u%D == 0 and v%D == 0:
                    U,V = u//D,v//D
                    e = (-i*V+j*U+D*U*V)%K
                    points.append((i,j,e))
                    G[e] += 1
        require(len(points) == D, "fixed roots")
        expected = [0]*K
        if m == 1:
            expected[K//4] = -2
        if m == 2:
            expected[K//8] = expected[7*K//8] = -4
        if m == 3:
            expected[K//4] = 14
        require(not any(monic_div([x-y for x,y in zip(G,expected)],phi(K))[1]),
                "bare Gauss scalar")
        checks = 0
        for q in range(-9,10):
            for p in range(-1,2):
                I,J = (d*p+b*q)*D,(-c*p-a*q)*D
                require(I%det == 0 and J%det == 0, "exact translated root")
                I,J = I//det,J//det
                phase = (I*q+J*p-D*p*q)%K
                H = [0]*K
                for i,j,e in points:
                    H[(e+2*(q*i+p*j))%K] += 1
                require(all(x == G[(j+phase)%K] for j,x in enumerate(H)),
                        "finite Gauss shift sign")
                checks += 1
        out.append([m,D,checks])
    return out


def endpoint_alias_guard():
    edge_trials = 0
    for n in (41,43,41**2,41**3,3*41**2):
        top = Q(7*n,4)
        endpoint = top.numerator//top.denominator
        a = Q(3,4) if n%4 == 1 else Q(1,4)
        require(top-endpoint == a, "canonical endpoint residue")
        J = min(16, n//4-1)
        for j in range(J):
            m = endpoint-j
            w = (4-16*abs(Q(m,n)-Q(3,2)))**2
            require(Q(w,n*n) == 256*(j+a)**2/n**4, "squared-tent edge")
            require(Q(w,n**3) == 256*(j+a)**2/n**5, "single-alias edge")
            edge_trials += 1
        for z in (Q(1,3),Q(4,5),Q(17,19)):
            def g(alpha):
                return (alpha**2/(1-z)+2*alpha*z/(1-z)**2
                        +z*(1+z)/(1-z)**3)
            require(sum((j+a)**2*z**j for j in range(J))
                    + z**J*g(a+J) == g(a), "endpoint infinite tail")
    for n in (3,7,41,41**2):
        ks = [k for k in range(-2*n+1,2*n) if k % n == 1]
        require(ks == [1-2*n,1-n,1,1+n], "Fejer residue one")
        require(0 not in [n+k for k in ks], "no zero in residue one")
        require([k for k in range(-2*n+1,2*n) if k % n == 0]
                == [-n,0,n], "Fejer zero residue")
    tiling_checks = 0
    for n in (3,7,41):
        for c in (Q(0),Q(2,7),Q(111,113)):
            origin = c-Q(1,4*n)
            for i in range(8*n):
                t = origin+Q(i,8*n)
                count = sum(0 <= (t-(origin+Q(j,2*n)))%1 < Q(1,2*n)
                            for j in range(2*n))
                require(count == 1, "half-open opposite layer tiling")
                tiling_checks += 1
    return edge_trials,tiling_checks


if __name__ == "__main__":
    print(json.dumps({"gauss_m_roots_charges":small_gauss_guard(),
                      "level_one_slope_bracket_scale_1e36":interval_guard(),
                      "squared_tent_arms_and_tiling":endpoint_alias_guard()},
                     sort_keys=True))
